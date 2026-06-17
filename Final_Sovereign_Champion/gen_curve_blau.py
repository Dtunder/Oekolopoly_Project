# -*- coding: utf-8 -*-
import io, os, zipfile, csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

DL = r'G:\Meine Ablage\Downloads_Edge'
SRC = {
    31: ('ergebnisse_marathon_seed_31.zip', 'training_log_marathon_seed31'),
    32: ('ergebnisse_marathon_seed_32.zip', 'training_log_marathon_seed32'),
    33: ('ergebnisse_marathon_seed_33.zip', 'training_log_marathon_seed33'),
    34: ('ergebnisse_marathon_seed_34.zip', 'training_log_marathon_seed34'),
    42: ('ergebnisse_marathon_seeds_41_42.zip', 'training_log_marathon_seed42'),
}

def read_zip(zpath, stem):
    with zipfile.ZipFile(zpath) as z:
        name = next(n for n in z.namelist()
                    if os.path.basename(n).startswith(stem) and n.endswith('.csv'))
        with z.open(name) as f:
            rows = list(csv.DictReader(io.TextIOWrapper(f, 'utf-8')))
    ts = np.array([float(r['timestep']) for r in rows])
    b  = np.array([float(r['balance_B']) for r in rows])
    r  = np.array([float(r['rounds_r'])  for r in rows])
    return ts, b, r

def smooth(y, k=15):
    if len(y) < k:
        return y
    return np.convolve(y, np.ones(k) / k, mode='same')

BLUES = ['#00549F', '#407FB7', '#8EBAE5', '#0E3A5F', '#5D8FC9']

plt.rcParams.update({
    'font.family': 'sans-serif',
    'axes.edgecolor': '#7F7F7F',
    'axes.linewidth': 1.2,
    'axes.titlepad': 15,
    'axes.labelpad': 12,
    'mathtext.fontset': 'cm'
})

fig, (axB, axR) = plt.subplots(2, 1, figsize=(8.0, 6.5), dpi=300, sharex=True)
fig.patch.set_facecolor('white')

data = {seed: read_zip(os.path.join(DL, zf), stem) for seed, (zf, stem) in SRC.items()}

for i, (seed, (ts, b, r)) in enumerate(data.items()):
    c = BLUES[i % len(BLUES)]
    axB.plot(ts / 1e6, smooth(b), color=c, lw=2.5, alpha=0.9, label=f'Seed {seed}')
    axR.plot(ts / 1e6, smooth(r), color=c, lw=2.5, alpha=0.9)

# Panel 1
axB.axhline(15.76, ls='--', lw=1.8, color='#7F7F7F')
axB.text(0.015, 0.94, 'Optimum 15,76', transform=axB.transAxes,
         fontsize=12, color='#555555', ha='left', va='top')
axB.set_ylabel('Balance-Score B', fontsize=15, color='#1A1A1A', fontweight='bold')
axB.set_ylim(0, 18.5)
axB.set_title('Balance konvergiert ans Optimum', fontsize=16,
              color='#00549F', fontweight='bold', loc='left')

# Panel 2
axR.axhline(30, ls='--', lw=1.8, color='#7F7F7F')
axR.text(0.015, 0.94, 'Ziel: Runde 30', transform=axR.transAxes,
         fontsize=12, color='#555555', ha='left', va='top')
axR.set_ylabel('Runden r', fontsize=15, color='#1A1A1A', fontweight='bold')
axR.set_xlabel('Trainings-Schritte (Mio.)', fontsize=15, color='#1A1A1A', fontweight='bold')
axR.set_ylim(0, 35)
axR.set_title('Alle Seeds überleben bis Runde 30', fontsize=16,
              color='#00549F', fontweight='bold', loc='left')

for ax in (axB, axR):
    ax.tick_params(colors='#1A1A1A', labelsize=13)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(True, axis='y', color='#E8E8E8', lw=1.0)
    ax.margins(x=0.03)

axB.legend(frameon=True, framealpha=0.95, edgecolor='#E8E8E8', fontsize=12, 
           loc='lower right', ncol=3, handlelength=1.5, columnspacing=1.2)

fig.tight_layout(pad=1.5, h_pad=2.5)
out = r'G:\Meine Ablage\Antigravity\Oekolopoly_Project\Final_Sovereign_Champion\evo13_balance_curves.png'
fig.savefig(out, facecolor='white', bbox_inches='tight', pad_inches=0.25)
print('Saved:', out)

eqf = plt.figure(figsize=(7.0, 2.0), dpi=300)
eqf.text(0.5, 0.5,
         r' \;=\; \frac{10\,\left[\,p + 3\,D(q)\,\right]}{r + 3}$',
         fontsize=40, ha='center', va='center', color='#00549F')
eq_out = r'G:\Meine Ablage\Antigravity\Oekolopoly_Project\Final_Sovereign_Champion\eq_balance.png'
eqf.savefig(eq_out, transparent=True, bbox_inches='tight', pad_inches=0.25)
print('Saved:', eq_out)
