# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part7.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–6: skany 1–150 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–7: skany 1–175 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "pobitego obuchem przez <strong>B. Szafankowica</strong> (#150)."
new_tail = "pobitego obuchem przez <strong>B. Szafankowica</strong> (#150).<br>\n              • Lata 1674–1679 (skany 151–175): sprzedaż słodowni Żydowi <strong>M. Koplikowi</strong> za <code>200 złp</code> (#155), tumult antyżydowski 1675 r. (#162–#163), proces <strong>P. Ogonka</strong> z Żydem <strong>M. Chają</strong> o banię i słodownię (#169–#170), wielki pożar Kraśnika 1678 r. (#171–#172) oraz elekcja władz i pięciu cechmistrzów z 1679 r. i roty przysiąg (#174–#175)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>150</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>175</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>561</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 175/606 skanow, {profile_count} profili.")
