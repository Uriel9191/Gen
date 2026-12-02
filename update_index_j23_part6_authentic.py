import json

with open("gen_data_j23_part6.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–5: skany 1–125 z 360):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–6: skany 1–150 z 360):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–5 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "(<strong>Chobelewski</strong>, <strong>Rosyński</strong>, <strong>Gundek</strong>)."
addition = (
    anchor
    + "\n                • <em>Akta sądowe i kryminalne z 1680–1682 r. (fol. 61v–73v, #126–#150):</em> wyrok o 80-łokciowy wygon na Górach (#126), kwitacja opiekunów <strong>Rogalewskich</strong> i kuśnierza <strong>Józefa Grotha</strong> (#134–#135, #138), protestacja <strong>cechu szewskiego</strong> przeciwko mularzowi z Opola (#137), skazanie organisty <strong>Grzegorza Zagórskiego</strong> (#140), tumulty <strong>Stanisława Różyckiego</strong> (#145–#147) oraz proces o włamanie do klasztoru i kradzież alembika przez <strong>Stanisława Kowalczyka</strong> (#149–#150)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 5 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>125</strong> / 360 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>150</strong> / 360 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 125 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>422</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 422 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 150 skanów, {len(gen_data)} unikalnych profili.")
