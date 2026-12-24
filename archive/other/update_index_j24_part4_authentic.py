import json

with open("gen_data_j24_part4.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–3: skany 1–75 z 339):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–4: skany 1–100 z 339):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–3 J24 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz manifestacja wójta przeciw burmistrzowi o „częstowanie diabłami” (#75)."
addition = (
    anchor
    + "\n              • <em>Akta sądowe z II–XII 1757 (oraz 1756, 1758, fol. 35v–47v, #76–#100):</em> interwencja Berka Starszego Kahalnego (#76), sprawa fuzji <strong>Antoniego Wierzbickiego</strong> (#79–#80), wizja na Wardężyńskiej (#82–#83), areszt <strong>Herszka Dawidowicza</strong> (#87), środowisko malarzy <strong>Józefa Dereżowskiego</strong> (#89–#90, #98), najście poddanego <strong>Łopaty</strong> (#91–#92), spór o zepsute mięso (#94), ugoda <strong>Antoniego Ogonkowicza</strong> (#96) oraz zawieszenie rady miejskiej z odwołaniem do Ordynacji Zamoyskiej (#99)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 3 J24 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>75</strong> / 339 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>100</strong> / 339 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 75 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>203</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 203 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J24: 100 skanów, {len(gen_data)} unikalnych profili.")
