import json

with open("gen_data_j23_part9.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–8: skany 1–200 z 360):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–9: skany 1–225 z 360):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–8 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz przyjęcia prawa miejskiego (<em>Jus Civile</em>) przez <strong>Wojciecha Piaseckiego</strong> i <strong>Wojciecha Kudrelika</strong> (#200)."
addition = (
    anchor
    + "\n                • <em>Akta radzieckie 1680–1681 i wójtowskie 1679 (fol. 100r–112v, #201–#225):</em> <em>Laudum Publicum</em> o pogłównem w domu burmistrza <strong>Jana Barankiewicza</strong> (#202), przyjęcia <em>Jus Civile</em> (#201, #204, #216), protestacja cechu kuśnierskiego przeciwko <strong>Pasternakowi</strong> (#216), inkwizycja pobicia <strong>Chaima Rzeźnika</strong> (#220–#221) oraz wielki proces kryminalny <strong>Macieja Kępki</strong> o grabież w czasie pożaru Kraśnika (#222–#225)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 8 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>200</strong> / 360 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>225</strong> / 360 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 200 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>591</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 591 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 225 skanów, {len(gen_data)} unikalnych profili.")
