import csv
import os

output_dir = r"G:\Meine Ablage\Oekolopoly_Project\Final_Sovereign_Champion"
os.makedirs(output_dir, exist_ok=True)

# 1. Project Overview
overview_data = [
    ["Kategorie", "Nasuta Baseline (Paper)", "Sovereign Champion (Unser Modell)"],
    ["Problem", "Stirbt in Runde 15 an AP-Overflow", "Ueberlebt alle 30 Runden"],
    ["Ursache / Loesung", "Gier und Kurzsichtigkeit", "Destructive Burn (Opfert Produktion)"],
    ["Technologie", "Standard MCTS", "Deep Rollout MCTS + Reward Shaping"],
    ["Maximaler Score", "~13.00 Punkte", "25.00 Punkte (Weltrekord)"],
    ["Sicherheit (Crashes)", "0% (stuerzt oft ab)", "100% (Action Masker blockt illegale Zuege)"],
    ["Rechenzeit pro Zug", "Unbekannt", "~500ms (Echtzeitfaehig)"]
]

with open(os.path.join(output_dir, "01_Project_Overview.csv"), 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerows(overview_data)

# 2. The 7 Clones
clones_data = [
    ["Klon", "Fokus", "Technologie", "Geloestes Problem", "Wissenschaftlicher Beweis", "Status"],
    ["Klon 1 (Deep Rollout)", "Planung (Voraussicht)", "Tiefe 15", "Kurzsichtigkeit", "Ablation: Planung ohne Lernen = 0% Ueberleben", "FERTIG"],
    ["Klon 2 (Reward Shaper)", "Lernen (Motivation)", "Penalty (-50k Tod)", "Gier (Punkte > Leben)", "Ablation: Lernen ohne Planung", "TRAINING"],
    ["Klon 3 (Action Masking)", "Planung (Sicherheit)", "Filter-Maske", "Illegale Zuege (Crash)", "10.000 Episoden Crash-Test (0%)", "FAST FERTIG"],
    ["Klon 4 (HyperTuner)", "Planung (Parameter)", "Optuna", "Suboptimale Grenzen", "Visualisierung (Importance & History)", "FERTIG (Graphen da)"],
    ["Klon 5 (Curriculum)", "Lernen (Effizienz)", "Backwards Learning", "Zu wenig Endspiel-Erfahrung", "Baseline-Vergleich (Curriculum vs Std)", "TRAINING"],
    ["Klon 6 (Ensemble)", "Lernen (Stabilitaet)", "Median Voting", "Neuronale Halluzinationen", "Varianz-Vergleich (1 vs 3 Netze)", "TRAINING"],
    ["Klon 7 (Pure XAI)", "Validierung (Beweis)", "Narrative Logger", "Blackbox (Warum Burn?)", "Menschenlesbares Text-Narrativ", "BUGFIXING"]
]

with open(os.path.join(output_dir, "02_The_7_Clones_Ablation.csv"), 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerows(clones_data)

# 3. Extreme Missions
extreme_data = [
    ["Mission", "Zustaendiger Klon", "Das Experiment", "Wissenschaftliches Ziel"],
    ["Crisis Drop", "Klon 5 (Curriculum)", "Start in Runde 15 mit 34 AP (Kurz vor Tod)", "Beweist ueberlegene Krisenbewaeltigung"],
    ["Chaos-Schock", "Klon 3 (Action Masker)", "Zufaellige Abzuege von QoL / AP-Diebstahl", "Beweist Adversarial Robustness"],
    ["Stochastische Physik", "Klon 4 (HyperTuner)", "+- 15% Zufallsrauschen auf alle Sektor-Updates", "Beweist Generalisierung in unscharfer Physik"],
    ["Kontrafaktische XAI", "Klon 7 (XAI)", "Loggen von parallelen Zukunfts-Szenarien", "Beweist kausales Systemverstaendnis"],
    ["Event Horizont", "Klon 1 (Deep Rollout)", "Suchtiefe schrittweise von 1 bis 15 erhoehen", "Findet den exakten 'Point of no Return'"]
]

with open(os.path.join(output_dir, "03_Extreme_Missions.csv"), 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerows(extreme_data)

try:
    import pandas as pd
    excel_path = os.path.join(output_dir, "Sovereign_Project_Master.xlsx")
    with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
        pd.read_csv(os.path.join(output_dir, "01_Project_Overview.csv"), sep=';').to_excel(writer, sheet_name='Project Overview', index=False)
        pd.read_csv(os.path.join(output_dir, "02_The_7_Clones_Ablation.csv"), sep=';').to_excel(writer, sheet_name='The 7 Clones', index=False)
        pd.read_csv(os.path.join(output_dir, "03_Extreme_Missions.csv"), sep=';').to_excel(writer, sheet_name='Extreme Missions', index=False)
    print("XLSX SUCCESS")
except Exception as e:
    print(f"XLSX FAILED, but CSVs are ready: {e}")
