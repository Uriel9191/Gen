# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part24.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–23: skany 1–575 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (100% ukończenia: 606 / 606 skanów):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz protestacja burmistrza <strong>M. Pilaszkowica</strong> przeciw <strong>Sitarskim</strong> (#574–#575)."
new_tail = "oraz protestacja burmistrza <strong>M. Pilaszkowica</strong> przeciw <strong>Sitarskim</strong> (#574–#575).<br>\n              • Epilog 1683–1685 i finalizacja księgi (skany 576–606): egzekucje wyderkafów Konwentu i Bractwa Różańca Św. (#577–#584), ugoda <strong>M. Kościerzanki</strong> z <strong>M. Sitarskim</strong> (#584–#590), skazanie <strong>S. Cestkowica</strong> za napaść na <strong>M. Chaję</strong> i gwałt w domu wójta (#593–#595), proces i wyrok śmierci przez ścięcie na <strong>Jakubie Łysie</strong> za zabicie 15-letniego czeladnika <strong>Jakuba Gruszki</strong> (#598–#601) oraz finał procesu <strong>S. Nawrockiego</strong> z <strong>J. Wardęgą</strong> z 12 V 1685 r. (#602–#606)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>575</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>606</strong> / 606 skanów archiwalnych (100%)</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>1483</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 606/606 skanow (100%), {profile_count} profili.")
