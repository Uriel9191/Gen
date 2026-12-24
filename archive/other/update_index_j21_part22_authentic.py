# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part22.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–21: skany 1–525 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–22: skany 1–550 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz wyrok w sprawie pobicia woźnego <strong>J. Dębnickiego</strong> (#523–#524)."
new_tail = "oraz wyrok w sprawie pobicia woźnego <strong>J. Dębnickiego</strong> (#523–#524).<br>\n              • Akta 1684 / składka 1662 / powrót do 1683 r. (skany 526–550): dyspozycja spadkowa <strong>K. Zdebikowej</strong> (#529–#530), elekcja władz miejskich i pięciu cechów Kraśnika z 10 I 1662 r. (#531), pobicie sług miejskich przy egzekucji podatków (#534–#535), sprawa zaginionej 5-letniej <strong>Maryny Szynglówny</strong> (#545–#546) oraz powrót do roku 1683 (#550)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>525</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>550</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>1369</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 550/606 skanow, {profile_count} profili.")