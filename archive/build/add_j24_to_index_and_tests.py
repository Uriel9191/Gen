import json

with open("gen_data_j24_part1.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

j24_card = f"""      <!-- JEDNOSTKA 24 -->
      <div class="card featured" data-century="17" data-search="jednostka 24 j24 1682 1760 ksiega wojtowsko lawnicza sadu laczonego 35/40/0/1/24 nr 11 110403">
        <div class="card-header">
          <div class="card-top">
            <span class="unit-tag">Jednostka 24</span>
            <span class="year-tag">1682–1760</span>
          </div>
          <h2 class="card-title">Księga Wójtowsko-Ławnicza i Sądu Łączonego</h2>
          <span class="card-signature">Sygn. 35/40/0/1/24 (dawna sygn. 11 / mikr. 110403)</span>
        </div>
        <div class="card-body">
          <p class="card-desc">Księga różnych czynności cywilnych miasta Kraśnika z lat 1682–1760 (339 skanów): protokoły sądu wójtowsko-ławniczego i sądu łączonego, wyderkafy Konwentu, spory spadkowe i transakcje na Podlesiu.</p>
          <details class="card-details">
            <summary>
              <span>🔍 Pokaż szczegółowy zakres spraw</span>
              <span class="details-chevron">▾</span>
            </summary>
            <div class="card-details-body">
              <strong>Kluczowe akta i tematyka badawcza (Partia 1: skany 1–25 z 339):</strong><br>
              • Metryki mikrofilmu nr <code>110403</code> z 30 X 1959 r., metryczka akt (<em>Kraśnik 11</em>, 33,5×21,5 cm), okładka z wykazem roczników 1682–1776 i wyklejka XIX-wieczna (skany 1–5).<br>
              • Sprawy wójtowsko-ławnicze z 1682 r. i 1683 r. (fol. 1r–10r, #6–#25): protestacja spadkowa <strong>Katarzyny Parsiny</strong> przeciw rajcy <strong>Marcinowi Sitarskiemu</strong> (#7–#8), proces Żyda <strong>Feliksa</strong> z <strong>Jakubem Lisem</strong> o ćwierć roli po <strong>Kieliance</strong> (#9–#10, #15, #20, #22–#23), wyderkaf <strong>Konwentu Kraśnickiego</strong> (50 złp) przeciw braciom <strong>Wardęgom</strong> (#17–#20), zeznanie 60-letniego <strong>Kaspra Świstka</strong> o Podlesiu (#24) oraz sprzedaż chałupki na Podlesiu za 66 złp (#25).
            </div>
          </details>
          <ul class="meta-list">
            <li><span>📄</span> <strong>25</strong> / 339 skanów archiwalnych</li>
            <li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>
            <li><span>⚖️</span> Księga Wójtowsko-Ławnicza (1682–1760)</li>
          </ul>
        </div>
        <div class="card-footer">
          <a href="krasnik_j24_kompendium_calosc.html" class="btn-launch featured">
            Otwórz Kompendium J24 ➔
          </a>
        </div>
      </div>

"""

anchor = "      <!-- JEDNOSTKA 40 -->"
assert anchor in html, "Nie znaleziono kotwicy JEDNOSTKA 40 w index.html"
html = html.replace(anchor, j24_card + anchor, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

with open("test_ui_dom_j40_conformance.py", "r", encoding="utf-8") as f:
    tsrc = f.read()

t_anchor = "        ('j23', '/home/ubuntu/workspace/Gen/krasnik_j23_kompendium_calosc.html', '/home/ubuntu/workspace/Gen/krasnik_j23_slownik_genealogiczny.csv'),"
t_add = t_anchor + "\n        ('j24', '/home/ubuntu/workspace/Gen/krasnik_j24_kompendium_calosc.html', '/home/ubuntu/workspace/Gen/krasnik_j24_slownik_genealogiczny.csv'),"
assert t_anchor in tsrc, "Nie znaleziono wpisu j23 w test_ui_dom_j40_conformance.py"
tsrc = tsrc.replace(t_anchor, t_add, 1)

with open("test_ui_dom_j40_conformance.py", "w", encoding="utf-8") as f:
    f.write(tsrc)

print(f"Zaktualizowano index.html i test_ui_dom_j40_conformance.py dla J24 (25 skanów, {len(gen_data)} profili).")
