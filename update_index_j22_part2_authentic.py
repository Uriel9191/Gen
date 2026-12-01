# -*- coding: utf-8 -*-
import json

with open("gen_data_j22_part2.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partia 1: skany 1–25 z 143):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–2: skany 1–50 z 143):</strong><br>"
assert old_header in html, "Brak naglowka J22 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz skazanie <strong>M. Komięgi [Komisy?]</strong> (#24)."
new_tail = "oraz skazanie <strong>M. Komięgi [Komisy?]</strong> (#24).<br>\n              • Przesilenie w magistracie i procesy lata 1667 r. (skany 26–50): przekazanie prokonsulatu <strong>S. Nawrockiemu</strong> i protest wójta <strong>U. Janaszkowica</strong> (#26–#28), uwięzienie egzaktora <strong>M. Dubika</strong> (#32–#36), bójka wójta z rodziną <strong>Sitarskich</strong> (#39–#42), sprawa cechmistrza <strong>G. Strzyżewskiego</strong> (#44–#45), zastawy ks. <strong>F. A. Grota</strong> (#47–#48) oraz wizja pustek po zm. <strong>W. Paczku</strong> zniszczonych przez Szwedów (#49–#50)."
assert old_tail in html, "Brak koncowki J22 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>25</strong> / 143 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>50</strong> / 143 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J22 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>44</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J22 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 50/143 skanow, {profile_count} profili.")
