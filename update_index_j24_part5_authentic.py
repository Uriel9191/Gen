import json

with open("gen_data_j24_part5.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–4: skany 1–100 z 339):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–5: skany 1–125 z 339):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–4 J24 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz zawieszenie rady miejskiej z odwołaniem do Ordynacji Zamoyskiej (#99)."
addition = (
    anchor
    + "\n              • <em>Akta majątkowe, miejskie i kryminalne z 1689 i 1755–1759 (fol. 48v–60r, #101–#125):</em> zastaw <strong>Adama Posuniaka</strong> i donacja <strong>Sebastyana Zdybła</strong> na Podlesiu (#101–#104), asekuracja <strong>Józefa Suchodolskiego</strong> (#105–#106), kara sprawienia żupana (#109–#110), XVII-wieczny <em>Dekret o Spalenie</em> i tortury <strong>Maryny Mazurowej</strong> o podpalenie Budzynia z 1689 r. (#113–#116), spory w winiarni (#117–#119), sukcesja <strong>Marianny Chmarowiczowej</strong> (#121–#122, #125) oraz sprawa karczmarza <strong>Dawida Majerowicza</strong> (#123–#124)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 4 J24 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>100</strong> / 339 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>125</strong> / 339 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 100 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>282</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 282 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J24: 125 skanów, {len(gen_data)} unikalnych profili.")
