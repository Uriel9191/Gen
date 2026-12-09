#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aktualizuje statystyki i opis Jednostki 27 w index.html po Partii 5 (skany 1-125)."""
import json

with open("gen_data_j27_part5.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–4: skany 1–100 z 157):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–5: skany 1–125 z 157):</strong><br>"
assert old_header in html, "Nie znaleziono nagłówka J27 w index.html"
html = html.replace(old_header, new_header, 1)

old_desc = "a także majowe bójki i inkwizycje z Wyżnicy i Suchyni (#94–#100)."
new_desc = (
    "majowe bójki i inkwizycje z Wyżnicy i Suchyni (#94–#100), kwitacja na 2230 zł z arendarzem Herszkiem (#101), "
    "obdukcje z jarmarków i sprawa pobicia Agnieszki Zdebowej w izbie szpitalnej (#106–#117), sprzedaż roli Kłopotowskiej (#118–#119) "
    "oraz uroczysta przysięga Pinchasa Dawidowicza na Rodał w Bożnicy Kraśnickiej (#122–#125)."
)
assert old_desc in html, "Nie znaleziono opisu Partii 4 w index.html"
html = html.replace(old_desc, new_desc, 1)

old_scans = "<li><span>📄</span> <strong>100</strong> / 157 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>125</strong> / 157 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika skanów J27 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>357</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika profili J27 w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"OK: Zaktualizowano index.html (125/157 skanów, {len(gen_data)} profili)")
