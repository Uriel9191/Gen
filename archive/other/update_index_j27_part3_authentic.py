#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aktualizuje statystyki i opis Jednostki 27 w index.html po Partii 3 (skany 1-75)."""
import json

with open("gen_data_j27_part3.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–2: skany 1–50 z 157):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–3: skany 1–75 z 157):</strong><br>"
assert old_header in html, "Nie znaleziono nagłówka J27 w index.html"
html = html.replace(old_header, new_header, 1)

old_desc = "oraz komplanacja o grunta Widorowska na Górach (#50)."
new_desc = (
    "komplanacja o grunta Widorowska na Górach (#50), rozrachunki Grzymałowskich i Katarzyny Nowackiej (#51–#57), "
    "testament i inwentarz chałupy Zofii z Wolaków Cnociny (#59–#65), spory rodzinne Jagiełków i Kurdupów (#66–#72), "
    "ordynacja Pawła Madeja oraz obdukcja ran Katarzyny Furkliny przeciw Tomaszowi Kępce (#73–#75)."
)
assert old_desc in html, "Nie znaleziono opisu Partii 2 w index.html"
html = html.replace(old_desc, new_desc, 1)

old_scans = "<li><span>📄</span> <strong>50</strong> / 157 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>75</strong> / 157 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika skanów J27 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>184</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika profili J27 w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"OK: Zaktualizowano index.html (75/157 skanów, {len(gen_data)} profili)")
