import json

with open('gen_data_j22_part5.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

old_hdr = '<strong>Kluczowe akta i tematyka badawcza (Partie 1–4: skany 1–100 z 143):</strong><br>'
new_hdr = '<strong>Kluczowe akta i tematyka badawcza (Partie 1–5: skany 1–125 z 143):</strong><br>'
assert old_hdr in html, "Brak starego nagłówka J22 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = 'proces <strong>Maryanny z Bańków Szubartowskiej</strong> z 1792 r. (#100).'
bullet_p5 = (
    'proces <strong>Maryanny z Bańków Szubartowskiej</strong> z 1792 r. (#100).<br>\n'
    '              • Taksy, inwentarze i dekret sądowy z lat 1792–1793 w sprawie <strong>Sebastiana Szubartowskiego</strong> i <strong>Frankiewiczów</strong> (skany 101–125): taksacje przez 8 przysięgłych rzemieślników (#107, #117), taksa fantów żydowskich (#104), klauzula delegata <strong>J. Przyłuskiego</strong> o <strong>Barbarze z Busiów</strong> (#114), dekret wierzytelności i kompensaty licytacyjne (#115–#116, #123–#124) oraz podział 7 sched spadkowych (#125).'
)
assert anchor in html, "Brak kotwicy Partii 4 w index.html"
html = html.replace(anchor, bullet_p5, 1)

old_scans = '<li><span>📄</span> <strong>100</strong> / 143 skanów archiwalnych</li>'
new_scans = '<li><span>📄</span> <strong>125</strong> / 143 skanów archiwalnych</li>'
assert old_scans in html, "Brak licznika skanów J22 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = '<li><span>👥</span> <strong>229</strong> unikalnych profili</li>'
new_prof = f'<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>'
assert old_prof in html, "Brak licznika profili J22 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Zaktualizowano index.html: 125 / 143 skanów, {len(gen_data)} unikalnych profili.")
