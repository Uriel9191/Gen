import json

with open("gen_data_j23_part11.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–10: skany 1–250 z 360):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–11: skany 1–275 z 360):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–10 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz sprawa spadkowa rodziny <strong>Chudzików</strong> z udziałem siostry z Krakowa (#242–#247)."
addition = (
    anchor
    + "\n                • <em>Akta wójtowsko-ławnicze z lat 1678, 1676 i 1674 (fol. 125v–137v, #251–#275):</em> konflikt wójta <strong>Ubalda Janaszkowicza</strong> ze <strong>Szmerem Krawcem</strong> i Starszymi Synagogi o apelację do Turobina (#254–#261), wyderkaf Bractwa Różańcowego (#263–#264), inwentarz pośmiertny burmistrza <strong>Michała Dubielewicza</strong> (#267), masowe procesy wyderkafowe Konwentu Kraśnickiego (#271–#273) oraz awantura z dobyciem szabli u <strong>Żyda Moszka</strong> (#274–#275)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 10 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>250</strong> / 360 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>275</strong> / 360 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 250 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>744</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 744 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 275 skanów, {len(gen_data)} unikalnych profili.")
