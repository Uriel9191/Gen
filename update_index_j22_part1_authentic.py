# -*- coding: utf-8 -*-
import json

with open("gen_data_j22_part1.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

j22_card = f"""      <!-- JEDNOSTKA 22 -->
      <div class="card featured" data-century="17" data-search="jednostka 22 j22 1664 1667 1779 1807 rozne transakcye kwitacje skrypty dluzne rachunki 35/40/0/1/22 nr 43 110392">
        <div class="card-header">
          <div class="card-top">
            <span class="unit-tag">Jednostka 22</span>
            <span class="year-tag">1664–1807</span>
          </div>
          <h2 class="card-title">Różne Transakcye, Kwitacje i Rachunki</h2>
          <span class="card-signature">Sygn. 35/40/0/1/22 (dawna sygn. 43 / mikr. 110392)</span>
        </div>
        <div class="card-body">
          <p class="card-desc">Księga klockowa miasta Kraśnika zszyta ze składek z lat 1664, 1667 oraz 1795, 1799–1807: akta wójtowsko-ławnicze, burmistrzowsko-radzieckie, kwitacje, taksacje i rachunki miejskie.</p>
          <details class="card-details">
            <summary>
              <span>🔍 Pokaż szczegółowy zakres spraw</span>
              <span class="details-chevron">▾</span>
            </summary>
            <div class="card-details-body">
              <strong>Kluczowe akta i tematyka badawcza (Partia 1: skany 1–25 z 143):</strong><br>
              • Metryki mikrofilmu nr <code>110392</code> z 11 X 1959 r., formularz Wzór Nr 1, karta informacyjna (<em>Kraśnik 43</em>, 37×24 cm, wykaz stron pustych) oraz okładka tytułowa (skany 1–5).<br>
              • Składka ze stycznia 1664 r. (skany 6–8): śledztwo w sprawie kradzieży <code>140 złp</code> kupca zamojskiego <strong>Luvensa Ledela</strong> u karczmarza Żyda <strong>Rubina</strong> z udziałem furmanów <strong>J. Sidora</strong> i <strong>M. Białaszy [Białachy?]</strong> oraz zeznaniem Żyda <strong>Izaaka Łobodki</strong> (28 I 1664).<br>
              • Składka burmistrzowsko-radziecka z kwietnia–maja 1667 r. (skany 9–25): egzekucje składek publicznych przez <strong>S. Postrzygacza</strong>, <strong>T. Paszkowica</strong>, <strong>M. Dubika</strong> i <strong>M. Zytomila</strong>, taksacje bydła i zboża (<strong>A. Pieniążek</strong>, <strong>W. Sadzik</strong>, <strong>Ł. Paczanowski</strong>, <strong>M. Rożyński</strong>), areszt drzewa przez cech kowalski w Budzyniu (#18) oraz skazanie <strong>M. Komięgi [Komisy?]</strong> (#24).
            </div>
          </details>
          <ul class="meta-list">
            <li><span>📄</span> <strong>25</strong> / 143 skanów archiwalnych</li>
            <li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>
            <li><span>⚖️</span> Różne Transakcye (1664–1807)</li>
          </ul>
        </div>
        <div class="card-footer">
          <a href="krasnik_j22_kompendium_calosc.html" class="btn-launch featured">
            Otwórz Kompendium J22 ➔
          </a>
        </div>
      </div>

      <!-- JEDNOSTKA 40 -->"""

assert "      <!-- JEDNOSTKA 40 -->" in html, "Brak kotwicy JEDNOSTKA 40 w index.html"
assert "Jednostka 22" not in html, "Jednostka 22 już istnieje w index.html!"
html = html.replace("      <!-- JEDNOSTKA 40 -->", j22_card, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Dodano Jednostkę 22 do index.html: 25/143 skanow, {profile_count} profili.")
