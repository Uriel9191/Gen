import json

with open("gen_data_j24_part7.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–6: skany 1–150 z 339):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–7: skany 1–175 z 339):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–6 J24 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz odesłanie sprawy przez starszego kahalnego <strong>Leyzorowicza</strong> (#149)."
addition = (
    anchor
    + "\n              • <em>Akta z 1756–1760 (fol. 72v–85r, #151–#175):</em> bójka <strong>Nowaka</strong> i <strong>Ćwieka</strong> z braćmi <strong>Pełkami</strong> (#151–#153, #157), proces <strong>Majera Lewkowicza</strong> (#152–#153), napaść <strong>Posuniaków</strong> na cechmistrza <strong>Młynarskiego</strong> (#159, #161), donacja rodziny <strong>Ćwików</strong> dla <strong>Marcina Jajczyka</strong> (#162–#163), interrogatoria kustosza ks. <strong>Smirza Wirnera</strong> (#167) i tenutariusza OO. Franciszkanów (#170) oraz proces o testament <strong>Łucji Sobeckiej</strong> z powołaniem dekretu Trybunału Koronnego (#173–#175)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 6 J24 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>150</strong> / 339 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>175</strong> / 339 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 150 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>410</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 410 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J24: 175 skanów, {len(gen_data)} unikalnych profili.")
