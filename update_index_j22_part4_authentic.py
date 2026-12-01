import json

with open('gen_data_j22_part4.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

old_hdr = '<strong>Kluczowe akta i tematyka badawcza (Partie 1–3: skany 1–75 z 143):</strong><br>'
new_hdr = '<strong>Kluczowe akta i tematyka badawcza (Partie 1–4: skany 1–100 z 143):</strong><br>'
assert old_hdr in html, "Brak starego nagłówka J22 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = 'o straty po wojskach węgierskich z 1795 r. (#74–#75).'
bullet_p4 = (
    'o straty po wojskach węgierskich z 1795 r. (#74–#75).<br>\n'
    '              • Wielkie obrachunki mas spadkowych <strong>Sebastiana Szubartowskiego</strong> i <strong>Jana Frankiewicza</strong> z lat 1792–1807 (skany 76–100): rozliczenia wójta <strong>Błażeja Chruścielewskiego</strong> i opiekunów <strong>Franciszka Franowskiego</strong> oraz <strong>Franciszka Szwedzkiego</strong> (#76–#93, #96–#99), suplika <strong>Tomasza Szubartowskiego</strong> (#86–#87), suplika pospólstwa o palet furażowy (#94), rejestr dwujęzyczny polsko-hebrajski (#95) oraz proces <strong>Maryanny z Bańków Szubartowskiej</strong> z 1792 r. (#100).'
)
assert anchor in html, "Brak kotwicy Partii 3 w index.html"
html = html.replace(anchor, bullet_p4, 1)

old_scans = '<li><span>📄</span> <strong>75</strong> / 143 skanów archiwalnych</li>'
new_scans = '<li><span>📄</span> <strong>100</strong> / 143 skanów archiwalnych</li>'
assert old_scans in html, "Brak licznika skanów J22 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = '<li><span>👥</span> <strong>152</strong> unikalnych profili</li>'
new_prof = f'<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>'
assert old_prof in html, "Brak licznika profili J22 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Zaktualizowano index.html: 100 / 143 skanów, {len(gen_data)} unikalnych profili.")
