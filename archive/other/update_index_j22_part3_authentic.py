# -*- coding: utf-8 -*-
import json

with open("gen_data_j22_part3.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–2: skany 1–50 z 143):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–3: skany 1–75 z 143):</strong><br>"
assert old_header in html, "Brak naglowka J22 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz wizja pustek po zm. <strong>W. Paczku</strong> zniszczonych przez Szwedów (#49–#50)."
new_tail = "oraz wizja pustek po zm. <strong>W. Paczku</strong> zniszczonych przez Szwedów (#49–#50).<br>\n              • Finał 1667 r. oraz akta okresu austriackiego 1795–1806 (skany 51–75): przekazanie prokonsulatu <strong>G. Foxowi</strong> (#58), kwitacja na dom pisarza <strong>J. Świerczyńskiego</strong> (#59), pomiary dzielnicy żydowskiej (#61, #72), ewikcje sieroce i taksacje z lat 1798–1806 (#63–#71) oraz suplika <strong>Petrykowskich</strong> o straty po wojskach węgierskich z 1795 r. (#74–#75)."
assert old_tail in html, "Brak koncowki J22 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>50</strong> / 143 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>75</strong> / 143 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J22 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>69</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J22 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 75/143 skanow, {profile_count} profili.")
