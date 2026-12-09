#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Finalizuje statystyki i opis Jednostki 27 w index.html (157/157 skanów = 100%)."""
import json

with open("gen_data_j27_part6.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–5: skany 1–125 z 157):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Całość jednostki: 157 / 157 skanów — 100%):</strong><br>"
assert old_header in html, "Nie znaleziono nagłówka J27 w index.html"
html = html.replace(old_header, new_header, 1)

old_desc = "oraz uroczysta przysięga Pinchasa Dawidowicza na Rodał w Bożnicy Kraśnickiej (#122–#125)."
new_desc = (
    "uroczysta przysięga Pinchasa Dawidowicza na Rodał w Bożnicy Kraśnickiej (#122–#125), "
    "inkwizycja z pamięcią 70-letnią (#128), rewizja domu z browarem (#130–#131), zeznania nocnej straży ogniowej (#134–#135), "
    "obdukcja zwłok Mikołaja Pełki (#142–#143), apelacja rzeźnika Macały (#151) oraz poświadczenie Sądu Pokoju z 1827 r. (#156–#157)."
)
assert old_desc in html, "Nie znaleziono opisu Partii 5 w index.html"
html = html.replace(old_desc, new_desc, 1)

old_scans = "<li><span>📄</span> <strong>125</strong> / 157 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>157</strong> / 157 skanów archiwalnych (100%)</li>"
assert old_scans in html, "Nie znaleziono licznika skanów J27 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>443</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika profili J27 w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"OK: Zaktualizowano index.html (157/157 skanów = 100%, {len(gen_data)} profili)")
