import json

with open("gen_data_j23_part5.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–4: skany 1–100 z 360):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–5: skany 1–125 z 360):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–4 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "przeciwko <strong>Pawłowi Chmarowicowi</strong> (#95–#96)."
addition = (
    anchor
    + "\n                • <em>Akta sądowe z V–VII 1682 r. (fol. 49r–61r, #101–#125):</em> liczne litkupy i zamiany ról na Podlesiu, Piaskach i przy Bramie Lubelskiej (<strong>Pająk</strong>, <strong>Bartoszek</strong>, <strong>Ragan</strong>, <strong>Prokopek</strong>, <strong>Butka</strong>, <strong>Boczkowic</strong>, #101, #108, #111, #113, #118), spory spadkowe po <strong>Wincentym Koszelu</strong> (#115–#117, #123) i braciach <strong>Wardeszkach</strong> (#121–#122), proces o wygon na Górach prowadzony przez dziesiętnika <strong>Jakuba Liska</strong> (#117, #119–#121, #124–#125) oraz sprawy obyczajowe i rzemieślnicze (<strong>Chobelewski</strong>, <strong>Rosyński</strong>, <strong>Gundek</strong>)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 4 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>100</strong> / 360 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>125</strong> / 360 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 100 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>347</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 347 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 125 skanów, {len(gen_data)} unikalnych profili.")
