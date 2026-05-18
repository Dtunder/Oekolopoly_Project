import os
from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side

output_dir = r"G:\Meine Ablage\Oekolopoly_Project\Final_Sovereign_Champion"
excel_path = os.path.join(output_dir, "Sovereign_Project_Presentation_PREMIUM.xlsx")

wb = Workbook()

# Define styles
header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
header_font = Font(color="FFFFFF", bold=True, size=12)
center_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
left_alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))

def style_sheet(ws, data, column_widths):
    ws.append(data[0])
    # Style header
    for col in range(1, len(data[0]) + 1):
        cell = ws.cell(row=1, column=col)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = center_alignment
        cell.border = thin_border
    
    # Add data
    for r_idx, row in enumerate(data[1:], 2):
        ws.append(row)
        for c_idx in range(1, len(row) + 1):
            cell = ws.cell(row=r_idx, column=c_idx)
            cell.alignment = left_alignment
            cell.border = thin_border
            
    # Set column widths
    for i, width in enumerate(column_widths, 1):
        ws.column_dimensions[ws.cell(row=1, column=i).column_letter].width = width

# Sheet 1: Project Overview
ws1 = wb.active
ws1.title = "Project Overview"
overview_data = [
    ["Kategorie", "Nasuta Baseline (Paper)", "Sovereign Champion (Unser Modell)"],
    ["Problem", "Stirbt in Runde 15 an AP-Overflow", "Ueberlebt alle 30 Runden"],
    ["Ursache / Loesung", "Gier und Kurzsichtigkeit", "Destructive Burn (Opfert Produktion)"],
    ["Technologie", "Standard MCTS", "Deep Rollout MCTS + Reward Shaping"],
    ["Maximaler Score", "~13.00 Punkte", "25.00 Punkte (Weltrekord)"],
    ["Sicherheit (Crashes)", "0% (stuerzt oft ab)", "100% (Action Masker blockt illegale Zuege)"],
    ["Rechenzeit pro Zug", "Unbekannt", "~500ms (Echtzeitfaehig)"]
]
style_sheet(ws1, overview_data, [30, 40, 50])

# Sheet 2: The 7 Clones
ws2 = wb.create_sheet(title="The 7 Clones")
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
style_sheet(ws2, clones_data, [25, 25, 25, 30, 45, 20])

# Sheet 3: Extreme Missions
ws3 = wb.create_sheet(title="Extreme Missions")
extreme_data = [
    ["Mission", "Zustaendiger Klon", "Das Experiment", "Wissenschaftliches Ziel"],
    ["Crisis Drop", "Klon 5 (Curriculum)", "Start in Runde 15 mit 34 AP (Kurz vor Tod)", "Beweist ueberlegene Krisenbewaeltigung"],
    ["Chaos-Schock", "Klon 3 (Action Masker)", "Zufaellige Abzuege von QoL / AP-Diebstahl", "Beweist Adversarial Robustness"],
    ["Stochastische Physik", "Klon 4 (HyperTuner)", "+- 15% Zufallsrauschen auf alle Sektor-Updates", "Beweist Generalisierung in unscharfer Physik"],
    ["Kontrafaktische XAI", "Klon 7 (XAI)", "Loggen von parallelen Zukunfts-Szenarien", "Beweist kausales Systemverstaendnis"],
    ["Event Horizont", "Klon 1 (Deep Rollout)", "Suchtiefe schrittweise von 1 bis 15 erhoehen", "Findet den exakten 'Point of no Return'"]
]
style_sheet(ws3, extreme_data, [25, 25, 45, 45])

wb.save(excel_path)
print(f"Beautiful Excel created at: {excel_path}")
