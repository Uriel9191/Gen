import json

with open("gen_data_j23_part14.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–13: skany 1–325 z 360):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–14: skany 1–350 z 360):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–13 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz frymark konia Żyda <strong>Lewka Barana</strong> (#325)."
addition = (
    anchor
    + "\n                • <em>Składki chronologiczne 1675, 1681, 1672, 1670 i 1669 (fol. 163v–176r, #326–#350):</em> pożyczka pogrzebowa <strong>Wojciecha Dzierżanowskiego</strong> na 40 złp (#326), pustka z powietrza sprzed 20 lat (#328), szkody Żyda <strong>Smula</strong> (#329–#330), obdukcja <strong>Doroty Jajczykowej</strong> (#335) i bójka w karczmie <strong>Lendry</strong> (#337–#338), proces o świętokradztwo na torturach (#341–#342), konfiskata i taksa dóbr <strong>Jana Bałaji</strong> na Zarzeczu na 484 złp (#344–#347) oraz akta z września 1669 r. z Blichowem (#348–#350)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 13 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>325</strong> / 360 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>350</strong> / 360 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 325 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>986</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 986 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 350 skanów, {len(gen_data)} unikalnych profili.")
