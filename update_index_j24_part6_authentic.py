import json

with open("gen_data_j24_part6.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–5: skany 1–125 z 339):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–6: skany 1–150 z 339):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–5 J24 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz sprawa karczmarza <strong>Dawida Majerowicza</strong> (#123–#124)."
addition = (
    anchor
    + "\n              • <em>Akta testamentowe, obyczajowe i kahalne z 1756–1759 (fol. 60v–72r, #126–#150):</em> spór o testament <strong>Pawła Słomkowskiego</strong> (#127–#130), sprawa szlachcica <strong>Samuela Kosteckiego</strong> w domu <strong>Macieja Frugi</strong> (#135–#137), dług u <strong>Wechny Aronowiczowej</strong> (#138), proces o worek dokumentów ze stodoły (#143–#144), kupno ćwierci <em>Luszkowskiej</em> przez <strong>Wawrzyńca Starobrata</strong> (#146), kramnica <strong>Herszka</strong> za 16 dukatów (#148–#149) oraz odesłanie sprawy przez starszego kahalnego <strong>Leyzorowicza</strong> (#149)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 5 J24 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>125</strong> / 339 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>150</strong> / 339 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 125 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>337</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 337 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J24: 150 skanów, {len(gen_data)} unikalnych profili.")
