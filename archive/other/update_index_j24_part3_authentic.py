import json

with open("gen_data_j24_part3.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–2: skany 1–50 z 339):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–3: skany 1–75 z 339):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–2 J24 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz proces sitarza z Józefowa przeciw ławnikowi <strong>Franciszkowi Barankiewiczowi</strong> z apelacją do Trybunału Zamojskiego (#46–#50)."
addition = (
    anchor
    + "\n              • <em>Akta sądowe z IX–X 1757 r. (fol. 24r–35r, #51–#75):</em> konflikt cechu bednarskiego z prezydentem <strong>Łukaszem Kruszowskim</strong> (#51–#52), chłosta <strong>Wawrzyńca Posuniaka</strong> (#55), ugoda mularzy <strong>Pastuszków</strong> (#56), spór <strong>Pawłowskich</strong> o marchew (#61–#63), sąd kahalny w sprawie 16 dukatów Żydów z Włostowic (#64–#65), proces o roje pszczół (#66–#70), wizje przeciwpożarowe (#74) oraz manifestacja wójta przeciw burmistrzowi o „częstowanie diabłami” (#75)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 2 J24 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>50</strong> / 339 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>75</strong> / 339 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 50 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>151</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 151 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J24: 75 skanów, {len(gen_data)} unikalnych profili.")
