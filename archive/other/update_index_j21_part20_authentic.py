# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part20.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–19: skany 1–475 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–20: skany 1–500 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz spór burmistrza ze <strong>St. Nawrockim</strong> (#474–#475)."
new_tail = "oraz spór burmistrza ze <strong>St. Nawrockim</strong> (#474–#475).<br>\n              • Akta marca–sierpnia 1684 r. (skany 476–500): wyznaczenie 9 miedzów wodnych na Piasku (#482–#483), świadkowie żydowscy i szewcy w sporze <strong>Pilaszkowica</strong> z <strong>Nawrockim</strong> (#478–#487, #491–#500), sprawa <strong>Ablika Żyda</strong> z <strong>M. Sitarskim</strong> (#489–#490) oraz dział łąki <strong>Sadzików</strong> (#492–#494)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>475</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>500</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>1301</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 500/606 skanow, {profile_count} profili.")