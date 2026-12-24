import json

with open("gen_data_j23_part10.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–9: skany 1–225 z 360):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–10: skany 1–250 z 360):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–9 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz wielki proces kryminalny <strong>Macieja Kępki</strong> o grabież w czasie pożaru Kraśnika (#222–#225)."
addition = (
    anchor
    + "\n                • <em>Akta wójtowskie z 1679 i 1678 r. (fol. 113r–125r, #226–#250):</em> dział spadkowy i najście braci <strong>Wardeszków</strong> na Zarzeczu (#226–#229), sprzedaż domów na ul. Lubelskiej Żydom <strong>Herszkowi Wigdorowiczowi</strong> i <strong>Majerowi Józefowiczowi</strong> (#232–#233) oraz <strong>Janowi Rzepce</strong> (#235), zapis 50 złp na Konwent Kraśnicki (#240), proces o garniec gorzałczany i słodownię (#244–#245) oraz sprawa spadkowa rodziny <strong>Chudzików</strong> z udziałem siostry z Krakowa (#242–#247)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 9 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>225</strong> / 360 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>250</strong> / 360 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 225 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>654</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 654 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 250 skanów, {len(gen_data)} unikalnych profili.")
