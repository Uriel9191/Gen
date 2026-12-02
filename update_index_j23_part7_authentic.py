import json

with open("gen_data_j23_part7.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–6: skany 1–150 z 360):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–7: skany 1–175 z 360):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–6 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "i kradzież alembika przez <strong>Stanisława Kowalczyka</strong> (#149–#150)."
addition = (
    anchor
    + "\n                • <em>Akta sądowe z III–VI 1680 r. (fol. 74r–87r, #151–#175):</em> skazanie <strong>Stanisława Różyckiego</strong> na więzienie na Bramie Kraśnickiej (#152), seria litkupów z udziałem podwojskiego <strong>Jana Chobelewskiego</strong> (<strong>Krubewic</strong>, <strong>Parsina</strong>, <strong>Blechowa</strong>, <strong>Fox</strong>, #157–#167), wzmianka o inkursji tatarskiej (#171), komplanacja <strong>Rosyńskiego</strong> ze <strong>Skrzypkiem</strong> (#172) oraz zeznanie o testamencie <strong>Andrzeja Wardeszki</strong> (#174–#175)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 6 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>150</strong> / 360 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>175</strong> / 360 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 150 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>482</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 482 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 175 skanów, {len(gen_data)} unikalnych profili.")
