import json

with open("gen_data_j23_part15.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–14: skany 1–350 z 360):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (100% — skany 1–360 z 360):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–14 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz akta z września 1669 r. z Blichowem (#348–#350)."
addition = (
    anchor
    + "\n                • <em>Elekcja 1669, wilkierz żniwny i zamknięcie księgi (fol. 176v–180v + metryka, #351–#360):</em> elekcja magistratu i cechmistrzów z 1 II 1669 r. (#352), spór o targowe garncarzy (#354), wilkierz o maksymalnej płacy 10 gr/dzień żniwa (#355), proces szajki <strong>Grzegorza Bałajczyka</strong> i <strong>Michała Kozaka</strong> z przesłuchaniem na torturach (#356–#359) oraz metryka końcowa mikrofilmu (#360)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 14 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>350</strong> / 360 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>360</strong> / 360 skanów archiwalnych (100%)</li>"
assert old_scans in html, "Nie znaleziono licznika 350 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>1081</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 1081 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 360 skanów (100%), {len(gen_data)} unikalnych profili.")
