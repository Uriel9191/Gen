# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part23.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–22: skany 1–550 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–23: skany 1–575 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz powrót do roku 1683 (#550)."
new_tail = "oraz powrót do roku 1683 (#550).<br>\n              • Akta 1683 r. oraz oblaty 1675 i 1681 r. (skany 551–575): proces <strong>S. Nawrockiego</strong> z <strong>J. Wardęgą</strong> przed sądem złożonym i apelacja do <strong>D. Zamoyskiej</strong> (#552–#563), protestacja młodszych braci cechu kuśnierskiego (#556), zeznanie o zarazie „po Kozakach” (#565–#567), oblata trzech dokumentów <strong>M. Rymarczyka</strong> spalonych w pożarze miasta (#569–#573) oraz protestacja burmistrza <strong>M. Pilaszkowica</strong> przeciw <strong>Sitarskim</strong> (#574–#575)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>550</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>575</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>1448</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 575/606 skanow, {profile_count} profili.")
