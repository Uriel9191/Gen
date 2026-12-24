# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part5.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–4: skany 1–100 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–5: skany 1–125 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz manifestacja Żyda <strong>Lejzora</strong> (#100)."
new_tail = "oraz manifestacja Żyda <strong>Lejzora</strong> (#100).<br>\n              • Luty 1672 – sierpień 1673 r. (skany 101–125): najazd chorągwi starosty wolbromskiego na Kraśnik i rany mieszczan oraz Żydów (#108–#109), <em>Laudum Commune</em> o pożyczce <code>600 złp</code> na wyprawę wojenną (#110), procesy kryminalne i ułaskawienia <strong>J. Grudzieńka</strong>, <strong>P. Muszki</strong> i <strong>W. Głuszka</strong> (#111–#118, #125), bunt chłopów przeciw akcyzie i Żydowi <strong>Sz. Joskowi</strong> (#119–#121) oraz taksa płac żniwnych (#124)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>100</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>125</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>367</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 125/606 skanow, {profile_count} profili.")
