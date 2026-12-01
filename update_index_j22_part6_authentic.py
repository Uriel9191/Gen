import json

with open('gen_data_j22_part6.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

old_hdr = '<strong>Kluczowe akta i tematyka badawcza (Partie 1–5: skany 1–125 z 143):</strong><br>'
new_hdr = '<strong>Kluczowe akta i tematyka badawcza (Partie 1–6 — 100% woluminu, skany 1–143):</strong><br>'
assert old_hdr in html, "Brak starego nagłówka J22 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = 'oraz podział 7 sched spadkowych (#125).'
bullet_p6 = (
    'oraz podział 7 sched spadkowych (#125).<br>\n'
    '              • Finał woluminu (skany 126–143): ekstrakt z 1771 r. o chałupie <strong>Franciszki Zającowej</strong> (#127–#129), sprzedaż na Podlesiu z 1790 r. (#130), bilans końcowy sukcesorów <strong>Szubartowskich</strong> i <strong>Frankiewiczów</strong> z lat 1793–1806 (#131–#139), ważenie kotła z 1793 r. (#140–#141) oraz klauzula Sądu Pokoju z 1827 r. (#142).'
)
assert anchor in html, "Brak kotwicy Partii 5 w index.html"
html = html.replace(anchor, bullet_p6, 1)

old_scans = '<li><span>📄</span> <strong>125</strong> / 143 skanów archiwalnych</li>'
new_scans = '<li><span>📄</span> <strong>143</strong> / 143 skanów archiwalnych (100% woluminu)</li>'
assert old_scans in html, "Brak licznika skanów J22 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = '<li><span>👥</span> <strong>266</strong> unikalnych profili</li>'
new_prof = f'<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>'
assert old_prof in html, "Brak licznika profili J22 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Zaktualizowano index.html: 143 / 143 skanów (100%), {len(gen_data)} unikalnych profili.")
