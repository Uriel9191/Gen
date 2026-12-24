import json

with open("gen_data_j23_part13.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–12: skany 1–300 z 360):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–13: skany 1–325 z 360):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–12 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "z torturami („na Questyach”) i siecią paserów w Kraśniku i Sułowie (#294–#300)."
addition = (
    anchor
    + "\n                • <em>Acta Fundorum (1675), akta 1678 oraz protokoły 1673 (fol. 151v–163r, #301–#325):</em> karta tytułowa <em>ACTA Fundorum Anni Dni 1675ti</em> (#304) i transakcje gruntowe na Zarzeczu i Piaskach (#305–#307), edykt <strong>Stefana Zamoyskiego</strong> o pożarze (#309), asekuracja 100 złp na winnicy (#312–#313), identyfikacja dubletu mikrofilmu (#316–#317), kwitacja Konwentu na 20 złp (#323) oraz frymark konia Żyda <strong>Lewka Barana</strong> (#325)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 12 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>300</strong> / 360 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>325</strong> / 360 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 300 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>912</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 912 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 325 skanów, {len(gen_data)} unikalnych profili.")
