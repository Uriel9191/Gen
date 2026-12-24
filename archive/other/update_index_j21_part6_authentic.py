# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part6.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–5: skany 1–125 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–6: skany 1–150 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz taksa płac żniwnych (#124)."
new_tail = "oraz taksa płac żniwnych (#124).<br>\n              • Kontrakty, śledztwa i spory 1670–1673 (skany 126–150): sprzedaż domu w Budzyniu przez <strong>Pyszczyków</strong> <strong>S. Mazurowi</strong> (#127–#128), śledztwo ze Stróży o śmierć dziecka na ospę (#129–#130), działy gruntowe <strong>Pyzików</strong> i <strong>Kępków</strong> (#134–#135, #140), echa trwogi tatarskiej (#138–#139), kradzież włoka klasztornego (#145–#146) oraz obdukcja ran <strong>S. Pietraka</strong> pobitego obuchem przez <strong>B. Szafankowica</strong> (#150)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>125</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>150</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>489</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 150/606 skanow, {profile_count} profili.")
