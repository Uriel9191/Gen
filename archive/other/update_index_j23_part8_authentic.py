import json

with open("gen_data_j23_part8.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–7: skany 1–175 z 360):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–8: skany 1–200 z 360):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–7 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz zeznanie o testamencie <strong>Andrzeja Wardeszki</strong> (#174–#175)."
addition = (
    anchor
    + "\n                • <em>Akta wójtowskie i radzieckie z 1680 r. (fol. 87v–99v, #176–#200):</em> limitacja żniwna (#180), sprzedaż placu w Rynku przez <strong>Ewę Starzyńską</strong> (#182–#183), proces o czary <strong>Maryny Salabudziny</strong> (#185–#186), proces o dzieciobójstwo służącej <strong>Zofii</strong> z odesłaniem do Sądów Zamkowych (#189–#190), inkwizycja o bójkę u <strong>Mośka Żyda</strong> (#197–#198) oraz przyjęcia prawa miejskiego (<em>Jus Civile</em>) przez <strong>Wojciecha Piaseckiego</strong> i <strong>Wojciecha Kudrelika</strong> (#200)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 7 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>175</strong> / 360 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>200</strong> / 360 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 175 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>533</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 533 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 200 skanów, {len(gen_data)} unikalnych profili.")
