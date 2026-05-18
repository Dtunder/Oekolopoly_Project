import os
import sys
import pickle
import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, Dataset
import torch.optim as optim

# Use relative paths for "World Class" portability
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
# Mock pygame
from unittest.mock import MagicMock
sys.modules["pygame"] = MagicMock()

# Model Hyperparameters
CONTEXT_LEN = 10
EMBED_DIM = 128
NUM_LAYERS = 3
NUM_HEADS = 4
BATCH_SIZE = 64
EPOCHS = 10
LEARNING_RATE = 1e-4


class DecisionTransformer(nn.Module):
    def __init__(self, state_dim, act_dim, hidden_size, max_ep_len=30):
        super().__init__()
        self.state_dim = state_dim
        self.act_dim = act_dim
        self.hidden_size = hidden_size

        # Embeddings
        self.embed_state = nn.Linear(state_dim, hidden_size)
        self.embed_action = nn.Linear(act_dim, hidden_size)
        self.embed_return = nn.Linear(1, hidden_size)

        # Timestep embeddings (max 30 rounds per game, index 0-30)
        self.embed_timestep = nn.Embedding(max_ep_len + 1, hidden_size)

        # BUG FIX: Do NOT pass is_causal=True to TransformerEncoder — it is not
        # supported in PyTorch < 2.0. Instead, we build the causal mask manually
        # and pass it as the src_mask argument (which works in all versions).
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=hidden_size,
            nhead=NUM_HEADS,
            dim_feedforward=4 * hidden_size,
            dropout=0.1,
            batch_first=True
        )
        self.transformer = nn.TransformerEncoder(encoder_layer, num_layers=NUM_LAYERS)

        # Action predictor
        self.predict_action = nn.Sequential(
            nn.Linear(hidden_size, hidden_size),
            nn.GELU(),
            nn.Linear(hidden_size, act_dim),
            nn.Sigmoid()  # Clamp output to [0, 1] — matches our action space
        )

    def forward(self, states, actions, returns_to_go, timesteps):
        # states: (batch, seq_len, state_dim)
        batch_size, seq_len = states.shape[0], states.shape[1]

        # Clip timesteps to valid embedding range
        timesteps = timesteps.clamp(0, 30)

        # Create embeddings
        state_emb = self.embed_state(states) + self.embed_timestep(timesteps)
        action_emb = self.embed_action(actions) + self.embed_timestep(timesteps)
        return_emb = self.embed_return(returns_to_go) + self.embed_timestep(timesteps)

        # Interleave: R_1, s_1, a_1, R_2, s_2, a_2 ...
        stacked = torch.stack(
            (return_emb, state_emb, action_emb), dim=2
        ).reshape(batch_size, 3 * seq_len, self.hidden_size)

        # Build causal (upper triangular) mask — works in all PyTorch versions
        seq_full = 3 * seq_len
        causal_mask = torch.triu(
            torch.ones(seq_full, seq_full, dtype=torch.bool, device=states.device),
            diagonal=1
        )

        out = self.transformer(stacked, mask=causal_mask)

        # State positions are at indices 1, 4, 7 ... (3*i + 1)
        state_out = out[:, 1::3, :]

        return self.predict_action(state_out)


class OekoDataset(Dataset):
    def __init__(self, data_path, context_len):
        print(f"Loading dataset from {data_path}...")
        with open(data_path, "rb") as f:
            trajectories = pickle.load(f)

        self.context_len = context_len
        self.samples = []

        for traj in trajectories:
            obs = traj["observations"]           # (T, 10)
            acts = traj["actions"]               # (T, 6)
            rtg = traj["returns_to_go"].reshape(-1, 1)  # (T, 1)
            traj_len = len(obs)

            # Create sliding windows of length context_len
            for end_idx in range(1, traj_len + 1):
                start_window = max(0, end_idx - context_len)
                w_len = end_idx - start_window

                w_obs = obs[start_window:end_idx]
                w_acts = acts[start_window:end_idx]
                w_rtg = rtg[start_window:end_idx]
                w_ts = np.arange(start_window, end_idx, dtype=np.int64)

                # Pad left to context_len
                pad_len = context_len - w_len
                if pad_len > 0:
                    w_obs = np.concatenate([np.zeros((pad_len, obs.shape[1])), w_obs])
                    w_acts = np.concatenate([np.zeros((pad_len, acts.shape[1])), w_acts])
                    w_rtg = np.concatenate([np.zeros((pad_len, 1)), w_rtg])
                    w_ts = np.concatenate([np.zeros(pad_len, dtype=np.int64), w_ts])

                # Target: the real action at the last timestep
                target_action = acts[end_idx - 1].copy()

                # Mask the current action in the input sequence (don't leak the answer)
                seq_acts = w_acts.copy()
                seq_acts[-1] = 0.0

                self.samples.append({
                    "states": torch.FloatTensor(w_obs),
                    "actions": torch.FloatTensor(seq_acts),
                    "rtg": torch.FloatTensor(w_rtg),
                    "timesteps": torch.LongTensor(w_ts),
                    "target_action": torch.FloatTensor(target_action)
                })

        print(f"Created {len(self.samples)} training samples from {len(trajectories)} games.")

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        return self.samples[idx]


def train_transformer():
    print("--- PHASE 3B: TRAINING THE DECISION TRANSFORMER ---")
    data_path = os.path.join(PROJECT_ROOT, "results", "expert_trajectories.pkl")

    # BUG FIX: Raise an exception so the Orchestrator catches the error code
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"FATAL: Dataset not found at {data_path}. Run Phase 3A first.")

    dataset = OekoDataset(data_path, context_len=CONTEXT_LEN)
    dataloader = DataLoader(dataset, batch_size=BATCH_SIZE, shuffle=True, drop_last=True)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Training on device: {device}")

    model = DecisionTransformer(state_dim=10, act_dim=6, hidden_size=EMBED_DIM).to(device)
    optimizer = optim.AdamW(model.parameters(), lr=LEARNING_RATE, weight_decay=1e-4)
    criterion = nn.MSELoss()

    # Ensure save directory exists before training starts
    save_dir = os.path.join(PROJECT_ROOT, "oekolopoly_v2", "trained_agents")
    os.makedirs(save_dir, exist_ok=True)

    model.train()
    for epoch in range(EPOCHS):
        total_loss = 0.0
        for batch in dataloader:
            states = batch["states"].to(device)
            actions = batch["actions"].to(device)
            rtgs = batch["rtg"].to(device)
            timesteps = batch["timesteps"].to(device)
            target = batch["target_action"].to(device)
            # BUG FIX: mask is computed but was unused in forward; removed to avoid confusion.
            # The causal mask inside the model handles this correctly already.

            optimizer.zero_grad()
            action_preds = model(states, actions, rtgs, timesteps)

            # Loss only on the last predicted action (the current timestep)
            current_action_pred = action_preds[:, -1, :]
            loss = criterion(current_action_pred, target)
            loss.backward()

            # Gradient clipping for stable training
            torch.nn.utils.clip_grad_norm_(model.parameters(), 0.25)

            optimizer.step()
            total_loss += loss.item()

        avg_loss = total_loss / len(dataloader)
        print(f"Epoch {epoch + 1}/{EPOCHS} | Avg Loss: {avg_loss:.6f}")

    save_path = os.path.join(save_dir, "oekolopoly_transformer.pth")
    torch.save(model.state_dict(), save_path)
    print(f"Phase 3B Complete. Transformer brain saved to {save_path}")


if __name__ == "__main__":
    train_transformer()
