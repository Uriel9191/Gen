import json

with open("gen_data_j23_part3.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–2: skany 1–50 z 360):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–3: skany 1–75 z 360):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–2 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz rozliczenie opieki <strong>Pawła Chmarowica</strong> z 1683 r. (#49–#50)."
addition = (
    anchor
    + "\n                • <em>Akta sądowe i kryminalne 1683–1684 oraz 1674 (fol. 24r–37r, #51–#75):</em> poręczenie 5 mieszczan za zbiegłego <strong>Jana Grudniewicza</strong> na 40 złp (#53, #55, #64), proces o kradzież <strong>Szymona Rygata</strong> (#65–#69), spór o zastaw <strong>Sebastiana Studzika</strong> (#60–#63, #67), obdukcie śmiertelnie pobitych <strong>Wawrzyńca Maja z Rzeczycy</strong> (#70–#71) i czeladnika <strong>Jakuba</strong> zabitego przez <strong>Jakuba Łysa</strong> (#72–#74) oraz wpisy ze stycznia 1674 r. (#75)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 2 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>50</strong> / 360 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>75</strong> / 360 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 50 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>188</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 188 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 75 skanów, {len(gen_data)} unikalnych profili.")
