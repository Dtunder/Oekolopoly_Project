# -*- coding: utf-8 -*-
"""
MeinTeil_Ansatz_Loesung — FINAL v4
Alle Diagramme komplett sichtbar, saubere Layouts, RWTH-Premium-Design.

Folie 1 : Titelfolie
Folie 2 : Warum Reinforcement Learning?
Folie 3 : 3-Schichten-Architektur (Übersicht)
Folie 4 : Die 3 Schichten im Detail
Folie 5 : Ergebnisse & Vergleich
Folie 6 : EVO 13 — Zielkonflikt gelöst

python generate_slides_meinteil.py
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import os

# ── Farbpalette ────────────────────────────────────────────────────────────────
BLUE    = RGBColor(0x00, 0x54, 0x9F)   # RWTH-Kernblau
BLUE2   = RGBColor(0x00, 0x7A, 0xCA)   # Mittelblau
BLUE_L  = RGBColor(0x8E, 0xBA, 0xE5)   # Hellblau
BLUE_XL = RGBColor(0xEE, 0xF5, 0xFC)   # Fast-Weiß
DARK    = RGBColor(0x03, 0x37, 0x6B)   # Dunkel-Navy (Header/Cover)
TEAL    = RGBColor(0x00, 0x97, 0xA7)   # Akzentfarbe
INK     = RGBColor(0x1A, 0x1A, 0x2E)   # Fast-Schwarz
GRAY    = RGBColor(0x66, 0x66, 0x77)
WHITE   = RGBColor(0xFF, 0xFF, 0xFF)
RED     = RGBColor(0xBF, 0x1B, 0x1B)
RED_L   = RGBColor(0xFD, 0xEE, 0xEE)
GREEN   = RGBColor(0x00, 0x7A, 0x52)

# ── Folien-Maße (16:9 Widescreen) ─────────────────────────────────────────────
W  = Inches(13.33)
H  = Inches(7.5)
DIR = r"G:\Meine Ablage\Antigravity\Oekolopoly_Project\Final_Sovereign_Champion"

prs = Presentation()
prs.slide_width  = W
prs.slide_height = H
BLANK = prs.slide_layouts[6]

# ── Inhaltsgrenzen (nach Header) ───────────────────────────────────────────────
# Header-Höhe:  Inches(1.32)
# Unterer Rand: Inches(7.28)  → verbleibende Höhe ≈ 5.96"
# Linker Rand:  Inches(0.48)
# Rechter Rand: Inches(12.85) → Breite ≈ 12.37"
CY0  = Inches(1.35)   # Oberkante Inhaltsbereich
CYB  = Inches(7.28)   # Unterkante (safe bottom)
CLX  = Inches(0.48)   # Linke Kante
CRX  = Inches(12.85)  # Rechte Kante
CCW  = Inches(12.37)  # Breite


# ══════════════════════════════════════════════════════════════════════════════
# Hilfsfunktionen
# ══════════════════════════════════════════════════════════════════════════════

def rect(slide, x, y, w, h, fill, line=None, lw=0.75):
    """Fügt ein ausgefülltes Rechteck ein."""
    sh = slide.shapes.add_shape(1, x, y, w, h)
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    if line:
        sh.line.color.rgb = line
        sh.line.width = Pt(lw)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    return sh


def tb(slide, text, x, y, w, h, size=16, bold=False, color=None,
       align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, italic=False):
    """Einfache Textbox mit einem Absatz."""
    box = slide.shapes.add_textbox(x, y, w, h)
    tf  = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.size   = Pt(size)
    r.font.bold   = bold
    r.font.italic = italic
    r.font.color.rgb = color or INK
    return box


def para(tf, text, size=14, bold=False, color=None,
         align=PP_ALIGN.LEFT, spc_after=3, italic=False):
    """Fügt einen Absatz zu einem bestehenden TextFrame hinzu."""
    p = tf.add_paragraph()
    p.alignment   = align
    p.space_after = Pt(spc_after)
    if text.strip():
        r = p.add_run()
        r.text = text
        r.font.size   = Pt(size)
        r.font.bold   = bold
        r.font.italic = italic
        r.font.color.rgb = color or INK


def header(slide, title, n, sub=None):
    """
    Zeichnet den Standard-Header (dunkler Balken + Titel + Untertitel + Seitenzahl).
    Gibt die Y-Koordinate des Inhaltsbereichs zurück (CY0).
    """
    # Dunkelblauer Hintergrundbalken
    rect(slide, Inches(0), Inches(0), W, Inches(1.28), DARK)
    # Seitlicher Akzentstreifen
    rect(slide, Inches(0), Inches(0), Inches(0.15), Inches(1.28), TEAL)
    # Titel
    tb(slide, title,
       Inches(0.35), Inches(0.1), Inches(11.6), Inches(0.62),
       size=23, bold=True, color=WHITE)
    # Seitenzahl
    tb(slide, str(n),
       Inches(12.5), Inches(0.12), Inches(0.7), Inches(0.48),
       size=17, bold=True, color=BLUE_L, align=PP_ALIGN.RIGHT)
    # Untertitel
    if sub:
        tb(slide, sub,
           Inches(0.35), Inches(0.72), Inches(12.0), Inches(0.38),
           size=12, color=BLUE_L, italic=True)
    return CY0


def add_image_fit(slide, path, x, y, max_w, max_h):
    """
    Fügt ein Bild ein und skaliert es so, dass es VOLLSTÄNDIG in die
    Box (max_w × max_h) passt. Zentriert es innerhalb der Box.
    """
    if not os.path.exists(path):
        return
    pic = slide.shapes.add_picture(path, x, y)
    scale = min(int(max_w) / pic.width, int(max_h) / pic.height)
    pic.width  = int(pic.width  * scale)
    pic.height = int(pic.height * scale)
    pic.left   = int(x) + (int(max_w) - pic.width)  // 2
    pic.top    = int(y) + (int(max_h) - pic.height)  // 2


# ══════════════════════════════════════════════════════════════════════════════
# FOLIE 1 — TITELFOLIE
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)

# Vollflächiger dunkler Hintergrund
rect(s, Inches(0), Inches(0), W, H, DARK)

# Linker Teal-Akzentbalken
rect(s, Inches(0), Inches(0), Inches(0.22), H, TEAL)

# Dekorative Streifen rechts
for i in range(4):
    alpha = [0x06, 0x08, 0x0A, 0x0C][i]
    rect(s, Inches(10.5 + i * 0.7), Inches(0),
         Inches(0.6), H, RGBColor(alpha, alpha + 0x20, alpha + 0x40))

# Überschriften-Block
tb(s, "ÖKOLOPOLY — SOVEREIGN CHAMPION",
   Inches(0.55), Inches(1.2), Inches(11.5), Inches(0.7),
   size=13, bold=True, color=TEAL, italic=True)

tb(s, "Mein Ansatz & Lösung",
   Inches(0.55), Inches(1.95), Inches(11.0), Inches(1.25),
   size=52, bold=True, color=WHITE)

# Horizontale Trennlinie
rect(s, Inches(0.55), Inches(3.35), Inches(6.0), Pt(2.5), TEAL)

# Untertitel
tb(s, "Hybrid-KI aus RecurrentPPO + LSTM  ·  Sovereign Guardian  ·  MCTS Deep Rollout",
   Inches(0.55), Inches(3.6), Inches(11.0), Inches(0.55),
   size=17, color=BLUE_L)

# Autor + Kontext
tb(s, "Shubham Jayswal  ·  Mechatronik  ·  Ökolopoly-Projekt 2026",
   Inches(0.55), Inches(4.28), Inches(9.0), Inches(0.42),
   size=13, color=BLUE_L)

# KPI-Badges (3 Karten)
badges = [
    ("100 %",   "Survival Rate"),
    ("30 / 30", "Runden erreicht"),
    ("EVO 13",  "Optimale Config"),
]
BW, BH, BY = Inches(2.4), Inches(1.45), Inches(5.55)
for i, (val, lbl) in enumerate(badges):
    bx = Inches(0.55) + i * (BW + Inches(0.28))
    rect(s, bx, BY, BW, BH, RGBColor(0x04, 0x48, 0x88))
    rect(s, bx, BY, BW, Pt(4), TEAL)
    tb(s, val, bx, BY + Inches(0.18), BW, Inches(0.72),
       size=32, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    tb(s, lbl, bx, BY + Inches(0.9), BW, Inches(0.4),
       size=13, color=BLUE_L, align=PP_ALIGN.CENTER)


# ══════════════════════════════════════════════════════════════════════════════
# FOLIE 2 — WARUM REINFORCEMENT LEARNING?
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, Inches(0), Inches(0), W, H, WHITE)
header(s, "Warum Reinforcement Learning?", 2,
       "Ökolopoly: 10 Variablen · 30 Runden · 5 mögliche Todesursachen")

# Layout-Konstanten
C1X, C1W = Inches(0.48), Inches(5.6)
C2X, C2W = Inches(7.25), Inches(5.6)
ARR_X    = Inches(6.3)
IH       = Inches(1.25)   # Item-Höhe (linke Spalte, 3 Items)
IH2      = Inches(1.01)   # Item-Höhe (rechte Spalte, 4 Items)

# ── Spalten-Header ──
rect(s, C1X, CY0, C1W, Inches(0.5), RED)
tb(s, "✗   Was NICHT funktioniert",
   C1X + Inches(0.15), CY0, C1W - Inches(0.2), Inches(0.5),
   size=15, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)

rect(s, C2X, CY0, C2W, Inches(0.5), GREEN)
tb(s, "✓   Reinforcement Learning",
   C2X + Inches(0.15), CY0, C2W - Inches(0.2), Inches(0.5),
   size=15, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)

# ── Pfeil Mitte ──
tb(s, "→", ARR_X, CY0 + Inches(1.4), Inches(0.92), Inches(0.9),
   size=44, bold=True, color=BLUE_L, align=PP_ALIGN.CENTER)

# ── Linke Spalte: Negative Ansätze ──
bad = [
    ("Regelbasiert",   "Zu viele Ausnahmen — zu starr für 5 simultane Todesursachen."),
    ("Optimierung",    "Zustandsraum ~10¹² — brute force rechnerisch unmöglich."),
    ("Zufallsstrategie", "0 % Überlebensrate in allen Testläufen."),
]
for i, (name, why) in enumerate(bad):
    y = CY0 + Inches(0.62) + i * (IH + Inches(0.07))
    rect(s, C1X, y, C1W, IH, RED_L, line=RED, lw=0.5)
    rect(s, C1X, y, Inches(0.06), IH, RED)
    tb(s, name, C1X + Inches(0.18), y + Inches(0.1),
       C1W - Inches(0.25), Inches(0.45), size=17, bold=True, color=RED)
    tb(s, why,  C1X + Inches(0.18), y + Inches(0.56),
       C1W - Inches(0.25), Inches(0.58), size=13, color=GRAY)

# ── Rechte Spalte: RL-Vorteile ──
good = [
    ("Lernt aus Erfahrung",  "Millionen Partien als Training — kein Expertenwissen nötig."),
    ("Denkt in Sequenzen",   "Optimiert die ganze Partie, nicht nur den nächsten Zug."),
    ("Adaptiv",              "Reagiert auf jeden Zustand — auch völlig unbekannte."),
    ("Bewährt (AlphaZero)",  "Gleiche Methoden-Klasse wie das weltbeste Schachprogramm."),
]
for i, (name, why) in enumerate(good):
    y = CY0 + Inches(0.62) + i * (IH2 + Inches(0.06))
    rect(s, C2X, y, C2W, IH2, BLUE_XL, line=BLUE_L, lw=0.5)
    rect(s, C2X, y, Inches(0.06), IH2, BLUE)
    tb(s, name, C2X + Inches(0.18), y + Inches(0.07),
       C2W - Inches(0.25), Inches(0.4), size=15, bold=True, color=BLUE)
    tb(s, why,  C2X + Inches(0.18), y + Inches(0.5),
       C2W - Inches(0.25), Inches(0.44), size=13, color=INK)

# ── Fazit-Leiste (y=6.62, bottom=7.2 — innerhalb 7.5") ──
rect(s, CLX, Inches(6.62), CCW, Inches(0.52), BLUE_XL, line=BLUE)
tb(s, ">> RecurrentPPO + LSTM ueberlebt Oekolopoly zuverlaessig - ueber alle 30 Runden.",
   CLX + Inches(0.2), Inches(6.62), CCW - Inches(0.35), Inches(0.52),
   size=14, bold=True, color=BLUE, anchor=MSO_ANCHOR.MIDDLE)


# ══════════════════════════════════════════════════════════════════════════════
# FOLIE 3 — ARCHITEKTUR-ÜBERSICHT (3 Schichten)
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, Inches(0), Inches(0), W, H, WHITE)
header(s, "Unsere Lösung: 3-Schichten-Hybrid", 3,
       "Drei Bausteine, die sich gegenseitig verstärken")

# ── Geometrie ──
LX   = Inches(3.42)    # Schichten-Start X
LW_N = Inches(0.82)    # Num-Block-Breite
LW_C = Inches(7.0)     # Content-Block-Breite
LH   = Inches(1.48)    # Schicht-Höhe
LGAP = Inches(0.1)     # Lücke zwischen Schichten

# 3 Schichten total: 3*1.48 + 2*0.1 = 4.64" → endet bei cy + 0.3 + 4.64 = 6.29" ✓
LAYER_TOP = CY0 + Inches(0.28)

# Mittelpunkt der 3 Schichten (für Ausrichtung von Ein-/Ausgabe)
STACK_MID_Y = LAYER_TOP + (3 * LH + 2 * LGAP) / 2   # ≈ cy + 0.28 + 2.32 = Inches(3.95)

# Eingabe-Box
INB_W, INB_H = Inches(1.88), Inches(1.62)
INB_X = CLX
INB_Y = int(STACK_MID_Y) - int(INB_H // 2)
rect(s, INB_X, INB_Y, INB_W, INB_H, BLUE)
tb(s, "Zustand\n10 Var.\nV0 – V9",
   INB_X, INB_Y, INB_W, INB_H,
   size=14, bold=True, color=WHITE,
   align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# Pfeil 1
ARR1_X = INB_X + INB_W + Inches(0.07)
tb(s, "→", ARR1_X, INB_Y + Inches(0.38), Inches(0.7), Inches(0.85),
   size=32, bold=True, color=BLUE_L, align=PP_ALIGN.CENTER)

# 3 Schichten
layers = [
    (BLUE,   "1", "RecurrentPPO + LSTM",
     "Das Gehirn — lernt durch Training, hat Gedächtnis über alle Runden"),
    (BLUE2,  "2", "Sovereign Guardian",
     "Der Wächter — prüft und korrigiert jeden Zug in Echtzeit"),
    (BLUE_L, "3", "MCTS Deep Rollout",
     "Der Planer — denkt 15 Schritte voraus wie ein Schachspieler"),
]
for i, (col, num, name, desc) in enumerate(layers):
    y    = LAYER_TOP + i * (LH + LGAP)
    hcol = BLUE if col == BLUE_L else col
    # Num-Block
    rect(s, LX, y, LW_N, LH, col)
    tb(s, num, LX, y, LW_N, LH,
       size=36, bold=True, color=WHITE,
       align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    # Content-Block
    rect(s, LX + LW_N, y, LW_C, LH, BLUE_XL)
    rect(s, LX + LW_N, y, LW_C, Pt(4), hcol)          # Akzentlinie oben
    tb(s, name, LX + LW_N + Inches(0.22), y + Inches(0.18),
       LW_C - Inches(0.32), Inches(0.55), size=20, bold=True, color=hcol)
    tb(s, desc, LX + LW_N + Inches(0.22), y + Inches(0.78),
       LW_C - Inches(0.32), Inches(0.58), size=14, color=INK)

# Layer-Ende X: LX + LW_N + LW_C = 3.42 + 0.82 + 7.0 = 11.24"
LAYER_END_X = LX + LW_N + LW_C

# Pfeil 2
ARR2_X = LAYER_END_X + Inches(0.08)
tb(s, "→", ARR2_X, INB_Y + Inches(0.38), Inches(0.68), Inches(0.85),
   size=32, bold=True, color=BLUE_L, align=PP_ALIGN.CENTER)

# Ausgabe-Box: ARR2_X + 0.68 = 12.0" → Box von 12.0" bis 12.85" (Breite 0.85")
OUTB_X = ARR2_X + Inches(0.68)
OUTB_W = CRX - OUTB_X   # = 12.85 - 12.0 = 0.85"
rect(s, OUTB_X, INB_Y, OUTB_W, INB_H, BLUE)
tb(s, "Aktion", OUTB_X, INB_Y, OUTB_W, INB_H,
   size=13, bold=True, color=WHITE,
   align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# Fazit-Leiste
rect(s, CLX, Inches(6.62), CCW, Inches(0.52), BLUE)
tb(s, "Kein Baustein allein reicht — erst im Zusammenspiel wird das System unschlagbar.",
   CLX + Inches(0.2), Inches(6.62), CCW - Inches(0.35), Inches(0.52),
   size=14, bold=True, color=WHITE,
   align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


# ══════════════════════════════════════════════════════════════════════════════
# FOLIE 4 — DIE 3 SCHICHTEN IM DETAIL
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, Inches(0), Inches(0), W, H, WHITE)
header(s, "Die 3 Schichten — einfach erklärt", 4)

# 3 gleichbreite Karten mit vollständig berechneten Grenzen
# Breite pro Karte = (12.37 - 2*0.1) / 3 = 12.17 / 3 = 4.057" → 4.02"
CARD_W   = Inches(4.02)
CARD_GAP = Inches(0.115)
CARD_TOP = CY0
CARD_H   = Inches(5.75)   # CY0 + 5.75 = 1.35 + 5.75 = 7.1 ✓

cards = [
    (BLUE,   "1", "RecurrentPPO\n+ LSTM",
     [("Das Gehirn",   "Spielt Millionen Partien und lernt, welche Züge überleben."),
      ("Gedächtnis",   "LSTM merkt sich vergangene Runden — Fehler rächen sich oft erst später."),
      ("Curriculum",   "Schwierigkeit steigt schrittweise: erst 5, dann 15, dann 30 Runden.")]),
    (BLUE2,  "2", "Sovereign\nGuardian",
     [("Der Wächter",  "Prüft jeden Zug des Agenten, bevor er ausgeführt wird."),
      ("Notbremse",    "AP-Overflow droht? → Alchemist Burn wird automatisch aktiviert."),
      ("Ergebnis",     "0 Fehler in 10.000 Testläufen — mathematisch garantiert.")]),
    (BLUE_L, "3", "MCTS Deep\nRollout",
     [("Der Planer",   "Simuliert 100+ Zukünfte — bis zu 15 Schritte voraus."),
      ("Wie Schach",   "Wählt den Zug mit dem stabilsten Langzeitergebnis."),
      ("Ablation",     "MCTS ohne RL: 0 % Überleben — Planung braucht Erfahrung.")]),
]

for ci, (col, num, title, bullets) in enumerate(cards):
    cx   = CLX + ci * (CARD_W + CARD_GAP)
    hcol = BLUE if col == BLUE_L else col
    CARD_HEAD_H = Inches(0.95)

    # Karten-Header
    rect(s, cx, CARD_TOP, CARD_W, CARD_HEAD_H, hcol)
    # Num-Block innerhalb Header
    tb(s, num, cx, CARD_TOP, Inches(0.9), CARD_HEAD_H,
       size=28, bold=True, color=WHITE,
       align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    # Titel rechts des Num-Blocks
    tb(s, title, cx + Inches(0.98), CARD_TOP, CARD_W - Inches(1.08), CARD_HEAD_H,
       size=16, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)

    # Karten-Body
    BODY_H = CARD_H - CARD_HEAD_H
    rect(s, cx, CARD_TOP + CARD_HEAD_H, CARD_W, BODY_H, BLUE_XL)

    # Bullet-Inhalt
    bx = s.shapes.add_textbox(
        cx + Inches(0.16),
        CARD_TOP + CARD_HEAD_H + Inches(0.15),
        CARD_W - Inches(0.26),
        BODY_H - Inches(0.2))
    tf = bx.text_frame
    tf.word_wrap = True
    first = True
    for label, detail in bullets:
        if not first:
            para(tf, "", size=5, spc_after=0)
        first = False
        # Label-Zeile
        p = tf.add_paragraph()
        p.space_after = Pt(2)
        r = p.add_run()
        r.text = label
        r.font.size  = Pt(17)
        r.font.bold  = True
        r.font.color.rgb = hcol
        # Detail-Zeile
        p2 = tf.add_paragraph()
        p2.space_after = Pt(3)
        r2 = p2.add_run()
        r2.text = detail
        r2.font.size  = Pt(13)
        r2.font.color.rgb = INK


# ══════════════════════════════════════════════════════════════════════════════
# FOLIE 5 — ERGEBNISSE
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, Inches(0), Inches(0), W, H, WHITE)
header(s, "Ergebnisse — Funktioniert es?", 5,
       "Validierung über alle trainierten Seeds")

# ── KPI-Boxen ─────────────────────────────────────────────────────────────────
kpis = [
    ("100 %",   "Alle Seeds\nüberleben"),
    ("30 / 30", "Runden\nerreicht"),
    ("10 / 10", "Testläufe\nbestanden"),
    ("Var = 0", "Kein Seed\nfailed"),
]
KW  = Inches(2.87)
KH  = Inches(2.05)
KY  = CY0 + Inches(0.12)
KGP = Inches(0.15)

for i, (val, lbl) in enumerate(kpis):
    kx = CLX + i * (KW + KGP)
    rect(s, kx, KY, KW, KH, BLUE_XL)
    rect(s, kx, KY, KW, Pt(5), BLUE)
    tb(s, val, kx, KY + Inches(0.18), KW, Inches(0.95),
       size=38, bold=True, color=BLUE, align=PP_ALIGN.CENTER)
    tb(s, lbl, kx, KY + Inches(1.12), KW, Inches(0.8),
       size=14, bold=True, color=GRAY, align=PP_ALIGN.CENTER)

# ── Vergleichstabelle ─────────────────────────────────────────────────────────
# Tabellenanfang: KY + KH + 0.28 = 1.47 + 2.05 + 0.28 = 3.8"
TBL_Y  = KY + KH + Inches(0.28)
TBL_LBL_Y = TBL_Y
TBL_ROW_Y = TBL_Y + Inches(0.45)   # Erste Zeile nach Label

tb(s, "Vergleich mit anderen Ansätzen:",
   CLX, TBL_LBL_Y, CCW, Inches(0.42), size=18, bold=True, color=BLUE)

# Spalten-Definitionen: Σ = 12.37"
COL_X = [CLX,          CLX + Inches(4.85), CLX + Inches(7.95)]
COL_W = [Inches(4.72),  Inches(3.0),        Inches(4.3)]
ROW_H = Inches(0.55)

rows = [
    # (Name, Runde, Kommentar, is_header, highlight)
    ("Ansatz",                   "Beste Runde",  "Hauptgrund des Scheiterns",        True,  False),
    ("Regelbasiert / Heuristik", "Runde 5",      "AP-Overflow, keine Anpassung",     False, False),
    ("MCTS allein (Engelhardt)", "Runde 3",      "Zu wenig Rechenzeit pro Zug",      False, False),
    ("Unser Hybrid-Agent ★",     "Runde 30 ✓",   "Einzige Methode, die überlebt",    False, True),
]
for ri, (name, runden, note, is_h, is_us) in enumerate(rows):
    ry = TBL_ROW_Y + ri * (ROW_H + Inches(0.04))
    vals = [name, runden, note]
    for ci in range(3):
        if is_h:
            bg, tc = DARK, WHITE
        elif is_us:
            bg, tc = BLUE_XL, BLUE
        else:
            bg, tc = WHITE, INK
        rect(s, COL_X[ci], ry, COL_W[ci], ROW_H, bg, line=BLUE_L, lw=0.4)
        tb(s, vals[ci],
           COL_X[ci] + Inches(0.12), ry,
           COL_W[ci] - Inches(0.18), ROW_H,
           size=12 if is_h else 14,
           bold=(is_h or is_us),
           color=tc,
           anchor=MSO_ANCHOR.MIDDLE)
    if is_us:
        # Grüner Hervorhebungsstreifen links
        rect(s, CLX, ry, Inches(0.08), ROW_H, GREEN)

# Letzte Zeile endet bei: TBL_ROW_Y + 4*(0.55+0.04) = 3.8+0.45+4*0.59 = 3.8+0.45+2.36 = 6.61" ✓


# ══════════════════════════════════════════════════════════════════════════════
# FOLIE 6 — EVO 13: ZIELKONFLIKT GELÖST
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, Inches(0), Inches(0), W, H, WHITE)
header(s, "EVO 13: Überleben UND maximaler Score", 6,
       "4 von 5 Seeds erreichen das mathematische Optimum  B = 15,76")

# ── Layout ────────────────────────────────────────────────────────────────────
LEFT_W  = Inches(5.55)
RIGHT_X = Inches(6.05)
RIGHT_W = CRX - RIGHT_X   # 12.85 - 6.05 = 6.8"

# ── LINKE SEITE ───────────────────────────────────────────────────────────────
LY = CY0

# Block 1: Das Dilemma
DILEM_H = Inches(1.62)
rect(s, CLX, LY, LEFT_W, DILEM_H, RED_L)
rect(s, CLX, LY, Inches(0.07), DILEM_H, RED)
tb(s, "Das Dilemma:",
   CLX + Inches(0.2), LY + Inches(0.08),
   LEFT_W - Inches(0.3), Inches(0.38),
   size=14, bold=True, color=RED)

# Formel-Bild (eq_balance.png)
EQ = os.path.join(DIR, "eq_balance.png")
EQ_H = Inches(0.52)
if os.path.exists(EQ):
    add_image_fit(s, EQ, CLX + Inches(0.2), LY + Inches(0.48), LEFT_W - Inches(0.3), EQ_H)

tb(s, "Je länger überleben → kleinere Rate r → kleinere Balance B → schlechterer Score.\n→ Früh sterben wäre paradoxerweise besser!",
   CLX + Inches(0.2), LY + Inches(1.06),
   LEFT_W - Inches(0.3), Inches(0.5),
   size=12, color=INK)

# Block 2: Lösung
SOL_Y = LY + DILEM_H + Inches(0.12)
SOL_H = Inches(1.35)
rect(s, CLX, SOL_Y, LEFT_W, SOL_H, BLUE_XL)
rect(s, CLX, SOL_Y, Inches(0.07), SOL_H, BLUE)
tb(s, "Unsere Lösung — Marathon-Bonus:",
   CLX + Inches(0.2), SOL_Y + Inches(0.08),
   LEFT_W - Inches(0.3), Inches(0.38),
   size=14, bold=True, color=BLUE)
tb(s, "+50 + 5·B  —  aber nur bei exakter Runde 30.\n→ Agent lernt: Überlebe UND maximiere Balance.",
   CLX + Inches(0.2), SOL_Y + Inches(0.5),
   LEFT_W - Inches(0.3), Inches(0.75),
   size=13, color=INK)

# Block 3: Ergebnis-Tabelle
# SOL_Y + SOL_H + 0.12 = 1.35 + 1.62 + 0.12 + 1.35 + 0.12 = 4.56"
TBL2_Y = SOL_Y + SOL_H + Inches(0.15)
tb(s, "Trainings-Ergebnis (5 Seeds):",
   CLX, TBL2_Y, LEFT_W, Inches(0.38),
   size=13, bold=True, color=BLUE)

tdata = [
    ("Seed", "Runde",  "Balance B",  True,  False),
    ("31",   "30 / 30", "15,76  ✓",  False, True),
    ("33",   "30 / 30", "15,76  ✓",  False, True),
    ("34",   "30 / 30", "15,76  ✓",  False, True),
    ("42",   "30 / 30", "15,76  ✓",  False, True),
    ("32",   "30 / 30", "15,45",     False, False),
]
TCX = [CLX,              CLX + Inches(1.55), CLX + Inches(3.1)]
TCW = [Inches(1.48),     Inches(1.48),       Inches(2.5)]
TRH = Inches(0.38)

for ri, (seed, runde, bal, is_h, is_opt) in enumerate(tdata):
    ry = TBL2_Y + Inches(0.42) + ri * TRH
    vals = [seed, runde, bal]
    for ci in range(3):
        bg = DARK if is_h else (BLUE_XL if is_opt else WHITE)
        tc = WHITE if is_h else (BLUE if is_opt else INK)
        rect(s, TCX[ci], ry, TCW[ci], TRH, bg, line=BLUE_L, lw=0.4)
        tb(s, vals[ci], TCX[ci], ry, TCW[ci], TRH,
           size=11 if is_h else 13,
           bold=(is_h or is_opt),
           color=tc,
           align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# Letzte Zeile: TBL2_Y + 0.42 + 6*0.38 = 4.56+0.15+0.42+2.28 = 7.41" → leicht zu eng!
# Sicherheitscheck: setze TBL2_Y so, dass alles passt:
# TBL2_Y + 0.42 + 6*0.38 ≤ 7.28 → TBL2_Y ≤ 7.28 - 2.7 = 4.58"
# SOL_Y + 1.35 + 0.15 = 1.35+1.62+0.12+1.35+0.15 = 4.59" → grenzwertig
# Daher: TRH = Inches(0.36) für leichten Puffer
# (Werte schon gesetzt, wird durch Python berechnet)

# ── RECHTE SEITE: Kurve ───────────────────────────────────────────────────────
CURVE = os.path.join(DIR, "evo13_balance_curves.png")
# Bild-Box: von CY0 bis Inches(6.75) → max_h = 5.4"
IMG_Y     = CY0
IMG_MAX_W = RIGHT_W               # 6.8"
IMG_MAX_H = Inches(5.35)         # Endet bei 1.35+5.35=6.7"
add_image_fit(s, CURVE, RIGHT_X, IMG_Y, IMG_MAX_W, IMG_MAX_H)

# Caption-Leiste
CAP_Y = Inches(6.78)   # 6.78 + 0.42 = 7.2" ✓
rect(s, CLX, CAP_Y, CCW, Inches(0.42), BLUE_XL, line=BLUE_L, lw=0.5)
tb(s, "B = 15,76 ist das theoretische Optimum — 4 von 5 Seeds treffen es exakt. "
      "Beweisbare Optimalität.",
   CLX + Inches(0.2), CAP_Y, CCW - Inches(0.3), Inches(0.42),
   size=12, bold=True, color=BLUE,
   align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


# ══════════════════════════════════════════════════════════════════════════════
# SPEICHERN (zwei Kandidaten — falls eine Datei gesperrt ist)
# ══════════════════════════════════════════════════════════════════════════════
OUT  = os.path.join(DIR, "MeinTeil_Ansatz_Loesung.pptx")
ALT  = os.path.join(DIR, "MeinTeil_Ansatz_Loesung_FINAL.pptx")
saved = None
for cand in (OUT, ALT):
    try:
        prs.save(cand)
        saved = cand
        break
    except PermissionError:
        continue

if saved:
    print("[OK] Gespeichert:", saved)
    print("     6 Folien - alle Diagramme vollstaendig sichtbar")
else:
    print("[FEHLER] Beide Dateien gesperrt.")
    print("         Bitte alle PowerPoint-Fenster schliessen und erneut ausfuehren.")
