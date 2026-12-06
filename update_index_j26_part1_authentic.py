# -*- coding: utf-8 -*-
import json

with open('gen_data_j26_part1.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

anchor = "      <!-- JEDNOSTKA 40 -->"
assert anchor in html, "Nie znaleziono kotwicy <!-- JEDNOSTKA 40 --> w index.html"

j26_card = f"""      <!-- JEDNOSTKA 26 -->
      <div class="card featured" data-century="18" data-search="jednostka 26 j26 1698 1737 ksiega roznych czynnosci cywilnych rejestry podatkowe 35/40/0/1/26 nr 13 110405">
        <div class="card-header">
          <div class="card-top">
            <span class="unit-tag">Jednostka 26</span>
            <span class="year-tag">1698–1737</span>
          </div>
          <h2 class="card-title">Księga Różnych Czynności Cywilnych i Rejestry Podatkowe</h2>
          <span class="card-signature">Sygn. 35/40/0/1/26 (dawna sygn. 13 / mikr. 110405)</span>
        </div>
        <div class="card-body">
          <p class="card-desc">Księga wójtowsko-ławnicza, radziecka i sądu łączonego oraz rejestry podatkowe miasta Kraśnika z lat 1698–1737 (835 skanów): protokoły czynności gruntowych, taksy zbożowe, mandaty ordynackie i składki miejskie.</p>
          <details class="card-details">
            <summary>
              <span>🔍 Pokaż szczegółowy zakres spraw</span>
              <span class="details-chevron">▾</span>
            </summary>
            <div class="card-details-body">
              <strong>Kluczowe akta i tematyka badawcza (Partia 1: skany 1–25 z 835):</strong><br>
              • Metryki mikrofilmu nr <code>110405</code> z 1 XI 1959 r. (#1–#2 dublet), metryczka akt (<em>Kraśnik 13</em>, 22,5×20 cm, wykaz stron pustych niefilmowanych: 2v, 31v, 118v, 385v, 408v, 409v, 411) oraz okładka z XIX-wieczną adnotacją <em>По описи № 465</em> (#3–#5).<br>
              • <em>Styczeń 1701, kwiecień 1703 i marzec–maj 1719 (Partia 1, fol. 1r–11r, skany 6–25)</em>: protestacja <strong>Jakuba Golca</strong> z Zakrzowa o skradzionego konia (#6), skarga <strong>Arona Mojżeszowicza</strong> (#8), sprzedaż roli na Piaskach przez <strong>Kosteckich</strong> z 1703 r. za <code>237 zł</code> (#13), taksa zbożowa z 19 III <strong>1719 r.</strong> (#15), proces <strong>Icka Jarosławskiego</strong> o pasamany za <code>142 zł</code> i mandat ordynata <strong>Tomasza Józefa Zamoyskiego</strong> (#17–#19), sesje <strong>Trybunału Zamoyskiego</strong> (#22), spór o dom za <code>1700 zł</code> (#23–#24) oraz składka podatkowa <code>300 zł</code> na rezydencję <strong>Michała Żmigrodzkiego</strong> (#24).
            </div>
          </details>
          <ul class="meta-list">
            <li><span>📄</span> <strong>25</strong> / 835 skanów archiwalnych</li>
            <li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>
            <li><span>⚖️</span> Księga Czynności Cywilnych (1698–1737)</li>
          </ul>
        </div>
        <div class="card-footer">
          <a href="krasnik_j26_kompendium_calosc.html" class="btn-launch featured">
            Otwórz Kompendium J26 ➔
          </a>
        </div>
      </div>

"""

html = html.replace(anchor, j26_card + anchor, 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Dodano kartę J26 do index.html (25/835 skanów, {profile_count} profili).")
