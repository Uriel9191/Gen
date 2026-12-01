# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part9.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–8: skany 1–200 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–9: skany 1–225 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz spór o <code>45</code> snopów żyta (#196–#200)."
new_tail = "oraz spór o <code>45</code> snopów żyta (#196–#200).<br>\n              • Protokoły wójtowsko-ławnicze 1678–1679 (skany 201–225): pożar kramnicy u Żyda <strong>Mośka</strong> (#204–#205), obdukcja <strong>Doroty Pąskowskiej</strong> w szpitalu farnym (#208–#209), zbezczeszczenie cmentarza przez <strong>W. Kudrelika</strong> (#214–#217), suplika rodzinna (#210–#211), sprzedaż gruntu na Podlesiu za <code>600 złp</code> (#220–#221) oraz kradzież śledzi na jarmark w Turobinie (#224)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>200</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>225</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>679</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 225/606 skanow, {profile_count} profili.")
