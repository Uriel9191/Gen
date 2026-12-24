# -*- coding: utf-8 -*-
import json

with open('/home/ubuntu/workspace/Gen/main_data_j21_part24.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j21_part24.json', encoding='utf-8') as f:
    gen_data = json.load(f)

head_part = '<!DOCTYPE html>\n<html lang="pl">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">\n  <meta http-equiv="Pragma" content="no-cache">\n  <meta http-equiv="Expires" content="0">\n  <title>Jednostka 21 – Akta Miasta Kraśnika (1662–1685) | Cyfrowe Kompendium Źródłowe</title>\n  <link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">\n<style>\n    :root {\n      --bg-primary: #0f172a;\n      --bg-secondary: #1e293b;\n      --bg-tertiary: #334155;\n      --text-main: #f8fafc;\n      --text-muted: #94a3b8;\n      --gold-primary: #f59e0b;\n      --gold-glow: rgba(245, 158, 11, 0.25);\n      --purple-accent: #8b5cf6;\n      --accent-cyan: #06b6d4;\n      --border: #334155;\n      --card-bg: rgba(30, 41, 59, 0.85);\n      --success: #10b981;\n    }\n\n    * { box-sizing: border-box; margin: 0; padding: 0; }\n\n    body {\n      font-family: \'Inter\', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;\n      background-color: var(--bg-primary);\n      color: var(--text-main);\n      line-height: 1.6;\n      padding-bottom: 60px;\n    }\n\n    .top-nav {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.75rem 1.5rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      flex-wrap: wrap;\n      gap: 0.5rem;\n    }\n\n    .portal-back-link {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      color: var(--gold-primary);\n      text-decoration: none;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.35rem 0.85rem;\n      border-radius: 6px;\n      background: rgba(245, 158, 11, 0.1);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      transition: all 0.2s;\n    }\n    .portal-back-link:hover {\n      background: rgba(245, 158, 11, 0.2);\n      transform: translateY(-1px);\n    }\n\n    header.hero {\n      background: linear-gradient(180deg, rgba(30, 41, 59, 0.95) 0%, rgba(15, 23, 42, 0.95) 100%);\n      border-bottom: 1px solid var(--border);\n      padding: 2.5rem 1.5rem 2rem;\n      text-align: center;\n      position: relative;\n    }\n\n    h1 {\n      font-family: \'Cinzel\', serif;\n      font-size: 2.2rem;\n      font-weight: 700;\n      letter-spacing: -0.02em;\n      margin-bottom: 0.5rem;\n      color: #fff;\n    }\n\n    .subtitle {\n      color: var(--text-muted);\n      font-size: 1rem;\n      max-width: 850px;\n      margin: 0 auto;\n    }\n\n    /* NAV TABS */\n    .tabs-nav {\n      display: flex;\n      justify-content: center;\n      gap: 0.5rem;\n      padding: 1rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      position: sticky;\n      top: 0;\n      z-index: 40;\n      flex-wrap: wrap;\n    }\n\n    .tab-btn {\n      background: transparent;\n      border: 1px solid transparent;\n      color: var(--text-muted);\n      font-family: \'Inter\', sans-serif;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.6rem 1.2rem;\n      border-radius: 8px;\n      cursor: pointer;\n      display: flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s ease;\n    }\n\n    .tab-btn:hover {\n      color: #fff;\n      background: rgba(255, 255, 255, 0.05);\n    }\n\n    .tab-btn.active {\n      color: #fff;\n      background: var(--bg-tertiary);\n      border-color: var(--border);\n    }\n\n    .tab-btn.gold-tab.active {\n      border-color: rgba(245, 158, 11, 0.5);\n      background: rgba(245, 158, 11, 0.15);\n      color: var(--gold-primary);\n    }\n\n    .tab-badge {\n      background: rgba(255, 255, 255, 0.1);\n      padding: 0.15rem 0.45rem;\n      border-radius: 9999px;\n      font-size: 0.75rem;\n      font-family: \'JetBrains Mono\', monospace;\n    }\n\n    /* KONTENER GŁÓWNY I ZAKŁADKI */\n    .container {\n      max-width: 1500px;\n      margin: 0 auto;\n      padding: 1.5rem;\n    }\n\n    .tab-content { display: none; }\n    .tab-content.active { display: block; }\n\n    /* KARTY KPI */\n    .stats-grid {\n      display: grid;\n      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));\n      gap: 1rem;\n      margin-bottom: 1.5rem;\n    }\n\n    .stat-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1.25rem;\n      position: relative;\n      overflow: hidden;\n    }\n    .stat-card.gold { border-top: 3px solid var(--gold-primary); }\n    .stat-card.purple { border-top: 3px solid var(--purple-accent); }\n    .stat-card.cyan { border-top: 3px solid var(--accent-cyan); }\n    .stat-card.success { border-top: 3px solid var(--success); }\n\n    .stat-title {\n      font-size: 0.85rem;\n      color: var(--text-muted);\n      margin-bottom: 0.35rem;\n      font-weight: 500;\n    }\n    .stat-value {\n      font-size: 1.8rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 700;\n      color: #fff;\n      margin-bottom: 0.25rem;\n    }\n    .stat-desc {\n      font-size: 0.8rem;\n      color: var(--text-muted);\n    }\n\n    .info-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      font-size: 0.9rem;\n      line-height: 1.5;\n    }\n\n    /* KONTROLKI, WYSZUKIWARKA, PRZYCISKI */\n    .controls-panel {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      display: flex;\n      flex-wrap: wrap;\n      gap: 1rem;\n      align-items: flex-end;\n    }\n\n    .control-group {\n      display: flex;\n      flex-direction: column;\n      gap: 0.35rem;\n      flex: 1;\n      min-width: 200px;\n    }\n    .control-group.wide {\n      flex: 2;\n      min-width: 300px;\n    }\n\n    label {\n      font-size: 0.8rem;\n      font-weight: 600;\n      color: var(--text-muted);\n    }\n\n    input[type="text"], input[type="number"], select {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      color: #fff;\n      padding: 0.6rem 0.85rem;\n      border-radius: 6px;\n      font-family: inherit;\n      font-size: 0.9rem;\n      outline: none;\n      transition: border 0.2s;\n    }\n    input[type="text"]:focus, input[type="number"]:focus, select:focus {\n      border-color: var(--gold-primary);\n    }\n\n    /* UNIFIED PAGINATION BAR STYLES */\n    .pagination-bar {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.85rem 1rem;\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      margin-bottom: 1rem;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n    }\n    .pagination-info { font-size: 0.85rem; color: var(--text-muted); font-weight: 500; }\n    .pagination-controls { display: flex; align-items: center; gap: 0.4rem; }\n    .page-indicator { font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; font-weight: 600; padding: 0 0.5rem; color: #fff; }\n    .page-jump { display: flex; align-items: center; gap: 0.35rem; font-size: 0.85rem; color: var(--text-muted); margin-left: 0.5rem; }\n    .page-jump input { width: 65px; padding: 0.35rem 0.5rem; background: var(--bg-primary); border: 1px solid var(--border); color: #fff; border-radius: 4px; text-align: center; font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; }\n    .page-btn { background: var(--bg-tertiary); border: 1px solid var(--border); color: #fff; padding: 0.35rem 0.75rem; border-radius: 4px; cursor: pointer; font-size: 0.85rem; font-weight: 600; transition: all 0.15s ease; }\n    .page-btn:hover:not(:disabled) { background: #475569; border-color: var(--gold-primary); color: var(--gold-primary); }\n    .page-btn:disabled { opacity: 0.4; cursor: not-allowed; }\n\n    /* TABELA I KONTENER TABLE-WRAPPER */\n    .table-wrapper {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      overflow-x: auto;\n      margin-bottom: 1rem;\n      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);\n    }\n\n    table {\n      width: 100%;\n      border-collapse: collapse;\n      text-align: left;\n      font-size: 0.9rem;\n    }\n\n    thead th {\n      background: rgba(15, 23, 42, 0.75);\n      color: var(--text-muted);\n      font-weight: 600;\n      padding: 0.85rem 1rem;\n      border-bottom: 1px solid var(--border);\n      cursor: pointer;\n      user-select: none;\n      white-space: nowrap;\n    }\n    thead th:hover { color: #fff; }\n\n    tbody tr {\n      border-bottom: 1px solid rgba(51, 65, 85, 0.5);\n      transition: background 0.15s;\n      cursor: pointer;\n    }\n    tbody tr:hover {\n      background: rgba(255, 255, 255, 0.03);\n    }\n\n    tbody td {\n      padding: 0.85rem 1rem;\n      vertical-align: middle;\n    }\n\n    .badge-scan {\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 600;\n      color: var(--gold-primary);\n      background: rgba(245, 158, 11, 0.1);\n      padding: 0.2rem 0.5rem;\n      border-radius: 4px;\n      border: 1px solid rgba(245, 158, 11, 0.2);\n      display: inline-block;\n    }\n\n    .badge-district {\n      display: inline-block;\n      font-size: 0.75rem;\n      background: rgba(139, 92, 246, 0.15);\n      color: #c4b5fd;\n      border: 1px solid rgba(139, 92, 246, 0.3);\n      padding: 0.1rem 0.4rem;\n      border-radius: 4px;\n      margin: 0.1rem;\n    }\n\n    .badge-variant {\n      font-size: 0.75rem;\n      color: #94a3b8;\n      margin-top: 2px;\n      display: inline-block;\n      padding: 1px 5px;\n      background: rgba(255, 255, 255, 0.05);\n      border-radius: 3px;\n      border: 1px solid #334155;\n    }\n\n    /* MODAL */\n    .modal {\n      display: none;\n      position: fixed;\n      z-index: 100;\n      left: 0;\n      top: 0;\n      width: 100%;\n      height: 100%;\n      background: rgba(0, 0, 0, 0.75);\n      backdrop-filter: blur(4px);\n    }\n\n    .modal-content {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 12px;\n      max-width: 900px;\n      width: 90%;\n      max-height: 85vh;\n      margin: 5vh auto;\n      display: flex;\n      flex-direction: column;\n      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);\n      overflow: hidden;\n    }\n\n    .modal-header {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 1.25rem 1.5rem;\n      border-bottom: 1px solid var(--border);\n      background: rgba(15, 23, 42, 0.5);\n    }\n\n    .modal-header h3 {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.25rem;\n      color: #fff;\n    }\n\n    .modal-close {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      font-size: 1.5rem;\n      cursor: pointer;\n      line-height: 1;\n    }\n    .modal-close:hover { color: #fff; }\n\n    .modal-tabs-bar {\n      display: flex;\n      background: rgba(15, 23, 42, 0.75);\n      border-bottom: 1px solid var(--border);\n      padding: 0 1rem;\n    }\n\n    .modal-tab-btn {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      padding: 0.75rem 1rem;\n      font-weight: 600;\n      font-size: 0.85rem;\n      cursor: pointer;\n      border-bottom: 2px solid transparent;\n      transition: all 0.2s;\n    }\n    .modal-tab-btn:hover { color: #fff; }\n    .modal-tab-btn.active {\n      color: var(--gold-primary);\n      border-bottom-color: var(--gold-primary);\n    }\n\n    .modal-body {\n      padding: 1.5rem;\n      overflow-y: auto;\n      flex: 1;\n    }\n\n    .transcription-box {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      padding: 1.25rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-size: 0.88rem;\n      line-height: 1.7;\n      white-space: pre-wrap;\n      color: #e2e8f0;\n    }\n\n    .swa-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 8px;\n      padding: 1.25rem;\n      margin-bottom: 1rem;\n    }\n\n    .swa-btn {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      background: var(--gold-primary);\n      color: #000;\n      font-weight: 700;\n      padding: 0.65rem 1.25rem;\n      border-radius: 6px;\n      text-decoration: none;\n      margin-top: 0.75rem;\n      transition: all 0.2s;\n    }\n    .swa-btn:hover {\n      background: #d97706;\n      transform: translateY(-1px);\n    }\n\n    .occs-table {\n      width: 100%;\n      border-collapse: collapse;\n      margin-top: 1rem;\n    }\n    .occs-table th, .occs-table td {\n      padding: 0.6rem 0.75rem;\n      border-bottom: 1px solid var(--border);\n      font-size: 0.85rem;\n    }\n    .occs-table th {\n      background: rgba(15, 23, 42, 0.5);\n      color: var(--text-muted);\n      text-align: left;\n    }\n\n    /* MONOGRAFIA I KARTY */\n    .monograph-content, .analytics-content {\n      max-width: 1000px;\n      margin: 0 auto;\n    }\n\n    .monograph-chapter, .analytic-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 2rem;\n      margin-bottom: 2rem;\n    }\n\n    .analytic-card {\n      border-left: 4px solid var(--gold-primary);\n    }\n\n    .chapter-title, .card-title {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.35rem;\n      color: var(--gold-primary);\n      margin-bottom: 1rem;\n      border-bottom: 1px solid rgba(245, 158, 11, 0.25);\n      padding-bottom: 0.5rem;\n    }\n\n    .chapter-subtitle {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.1rem;\n      color: #e2e8f0;\n      margin: 1.5rem 0 0.75rem;\n    }\n\n    .monograph-content p, .analytics-content p {\n      color: #cbd5e1;\n      line-height: 1.8;\n      margin-bottom: 1rem;\n    }\n\n    @media (max-width: 768px) {\n      h1 { font-size: 1.6rem; }\n      .container { padding: 0.75rem; }\n      .tabs-nav { padding: 0.5rem; }\n      .tab-btn { font-size: 0.8rem; padding: 0.4rem 0.75rem; }\n      .controls-panel { flex-direction: column; }\n      .control-group { width: 100%; }\n      .pagination-bar { flex-direction: column; align-items: stretch; }\n    }\n  \n    /* UNIFIED MODAL SECTION & BUTTON STYLES */\n    .modal-section {\n      margin-bottom: 1.25rem;\n    }\n    .modal-section-title {\n      font-size: 0.75rem;\n      font-weight: 700;\n      text-transform: uppercase;\n      letter-spacing: 0.05em;\n      color: var(--gold-primary);\n      margin-bottom: 0.4rem;\n    }\n    .btn-copy-trans {\n      background: rgba(212, 175, 55, 0.1);\n      border: 1px solid rgba(212, 175, 55, 0.3);\n      color: var(--gold-primary);\n      padding: 0.35rem 0.75rem;\n      border-radius: 4px;\n      font-size: 0.8rem;\n      font-weight: 600;\n      cursor: pointer;\n      transition: all 0.2s;\n    }\n    .btn-copy-trans:hover {\n      background: var(--gold-primary);\n      color: #0f172a;\n    }\n\n\n    .btn {\n      background: var(--bg-tertiary);\n      color: #fff;\n      border: 1px solid var(--border);\n      padding: 0.6rem 1rem;\n      border-radius: 6px;\n      cursor: pointer;\n      font-weight: 600;\n      font-size: 0.85rem;\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s;\n    }\n    .btn:hover { background: #475569; }\n    .btn-gold {\n      background: rgba(245, 158, 11, 0.15);\n      border-color: rgba(245, 158, 11, 0.4);\n      color: var(--gold-primary);\n    }\n    .btn-gold:hover { background: rgba(245, 158, 11, 0.25); }\n    .filter-group {\n      display: flex;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n      align-items: center;\n      width: 100%;\n    }\n\n  </style>\n'

monograph_html = '''        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział I: Kodykologia i Metryka Księgi Nr 10 (skany 1–4)</h2>
          <div class="chapter-content">
            <p>Jednostka archiwalna o sygnaturze <strong>35/40/0/1/21</strong> (dawna sygnatura <strong>Nr 10</strong>, mikrofilm nr <code>110402</code> z <code>3 XI 1959 r.</code>, przygotowana do mikrofilmowania <code>10 IV 1959 r.</code>, format <code>34 × 23 cm</code>, łącznie <code>606</code> skanów) nosi w katalogu tytuł <em>[Księga wójtowsko-ławnicza i burmistrzowsko-radziecka]</em> (w metryce archiwalnej: <em>Księga m. Kraśnika różnych czynności cywiln.</em>). Karta informacyjna (<code>#3</code>) wymienia 14 stron pustych niefilmowanych (m.in. <code>67v, 85, 100</code>), a oryginalny szyld okładkowy (<code>#4</code>) podaje zakres lat <code>1671–1685</code> oraz objętość <code>391</code> kart (katalog SwA: <code>1662–1684</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział II: Odkrycie Brulionu i Czystopisu Protokołów z 1671 r. (skany 5–10, 21–25)</h2>
          <div class="chapter-content">
            <p>Analiza porównawcza pierwszych 25 skanów ujawniła unikalną strukturę kancelaryjną: karty <code>fol. 1r–8v</code> (<code>#5–#20</code>) tworzą pierwotny brulion protokołów Sądu Wójtowskiego i Ławniczego z września i października <strong>1671 r.</strong>, natomiast od karty <code>fol. 9r</code> (<code>#21</code>, noszącej równoległą numerację <code>1</code>) pisarz rozpoczął systematyczny czystopis tych samych akt. W czystopisie poprawiono m.in. błędną datę roczną <code>1670</code> na <code>1671</code> w sprawie <strong>Kazimierza Szklarza</strong> przeciw <strong>Janowi Kowalikowi</strong> (<code>#5</code> vs <code>#21</code>) oraz podwyższono i sprecyzowano dług <strong>Grzegorza Foxa</strong> dla Bractwa Różańcowego z <code>30 złp</code> (<code>#9</code>) na <code>60 złp / 65 złp</code> (<code>#24</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział III: Spory Szewskie na Jarmarku w Urzędowie i Relacje Sąsiedzkie (skany 6–14, 22–25)</h2>
          <div class="chapter-content">
            <p>Centralnym procesem rzemieślniczym września 1671 r. jest spór szewców <strong>Stanisława Partyki</strong> i <strong>Wojciecha Nogaja</strong> o pomieszanie skór na jarmarku w Urzędowie obok szewca z Opola (<code>#6–#8, #10–#12, #22–#23, #25</code>), rozstrzygnięty na podstawie zeznań <strong>Reginy Grymuzyny</strong>, <strong>Wojciecha Potockiego</strong> i <strong>Stanisława Magierowskiego</strong> nakazem przeprosin przy 6 świadkach w Zarzeczu lub przed zamkiem. Równolegle toczył się wielowątkowy konflikt byłego rajcy <strong>Stanisława Nawrockiego</strong> z <strong>Adamem Łeżykiem</strong> i <strong>Piotrem Kępką</strong> o szkody w zbożu na niwie krakowskiej i odbicie zajętych wołów (<code>#9–#11, #14, #23–#25</code>), a także przysięga poddanych z Budzyna <strong>Szymona Łatki</strong> i <strong>Jana Wronki</strong> w dzierżawie <strong>Jana Zana</strong> (<code>#10, #13, #25</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IV: Obdukcje Ran, Kredyt Zastawny i Handel Nieruchomościami (skany 8, 14–20)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 5v–8v</code> dokumentują liczne obdukcje ran dokonywane przez ławników <strong>Pawła Smarowica</strong>, <strong>Sebastiana Balusika</strong>, <strong>Błażeja Kołodziejczyka</strong>, <strong>Wojciecha Kurewica [?]</strong>, <strong>Tomasza Pałęgę</strong> i <strong>Macieja Bielaszkowica</strong>: pobicia brzemiennej <strong>Marianny Nawrockiej</strong> (<code>#16</code>), <strong>Zofii Maraszkowej</strong> (<code>#12</code>), ławnika <strong>Wojciecha Kurewica [?]</strong> z żoną i furmanem (<code>#15</code>), <strong>Jakuba Tatara</strong> ze wsi Kiełczowice (<code>#15</code>), <strong>Krzysztofa Trojczaka</strong> z ramienia wójta <strong>Ubalda Janaszkowicza</strong> (<code>#18</code>) oraz sługi rajcy <strong>Grzegorza Foxa</strong> (<code>#19</code>). W dziedzinie obrotu kredytowego odnotowano zastawy u Żyda <strong>Wygdora</strong> przez ślusarza <strong>Andrzeja Pieniążka</strong> (<code>14 złp</code>, <code>#8, #23</code>), wycenę srebra guzikowego próby <code>9</code> (<code>#14</code>), sprawę <strong>Józefa Grota</strong> z Żydem <strong>Zeldą</strong> (<code>#20</code>) oraz zeznanie burmistrza <strong>Michała Dubielowica</strong> o sprzedaży domu za <code>160 złp</code> (<code>#16</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział V: Finał Czystopisu z Października 1671 r. i Kontrakt M. Dubielowica (skany 26–38)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 11v–17v</code> domykają czystopis protokołów z września i października <strong>1671 r.</strong>, przynosząc m.in. wyrok w sprawie <strong>Stanisława Partyki</strong> przeciw <strong>Wojciechowi Nogajowi</strong> (kara <code>6 niedziel</code> w klatce lub <code>10 grzywien</code>, <code>#26</code>), szczegółową obdukcję ran podwojciego <strong>Wojciecha Kurewica</strong>, jego żony <strong>Elżbiety</strong> i woźnicy po nocnej napaści <strong>Walentego Przepęckiego [Prepackiego?]</strong> (<code>#30</code>) oraz poręczenie czterech mieszczan za uwięzionego kuśnierza <strong>Szymona Jędrzejczyka</strong> z Modliborzyc (<code>#31</code>). Pod dniem 9 X 1671 r. wpisano kontrakt kupna-sprzedaży domu przy ul. Kościelnej między burmistrzem <strong>Michałem Dubielowicem</strong> a rajcą <strong>Szymonem Wiązkowicem</strong> za <code>160 złp</code> (<code>#32</code>), a także ustalono tożsamość ławnika <strong>Macieja/Matyasza Bielaszkowica alias Ratusznego</strong> (<code>#32–#33, #35</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VI: Wieża „Baba”, Testament W. Młynarczyka i Procesy Różańcowe (skany 38–44)</h2>
          <div class="chapter-content">
            <p>Od końca października 1671 r. (<code>fol. 17v–20v</code>) dominują egzekucje długów Bractwa Różańcowego — w tym osadzenie kuśnierza <strong>Tomasza Łążkowica</strong> w miejskiej wieży zwanej <em>Baba</em> (<code>#38</code>) oraz kontumacje <strong>Maryny Balasiony</strong> i <strong>Grzegorza Szadzika</strong> (<code>#40</code>). Pod datą 6 XI 1671 r. (<code>#39</code>) zachował się pełny testament przedmieszczanina <strong>Wawrzyńca Młynarczyka</strong> (długi na rzecz brata <strong>Jakuba Młynarczyka</strong> i siostry <strong>Anny Skoraczowej</strong>), a wyrokiem z 4 XI 1671 r. (<code>#43</code>) <strong>Matyjasz Bielaszkowic alias Ratuszny</strong> został skazany na <code>2 niedziele</code> wieży zamkowej i przeprosiny za pobicie brzemiennej <strong>Marianny Nawrockiej</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VII: Zeznania Kantora F. Morowieckiego, Dział Kowalików i Spór Kępków (skany 45–48)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 21r–22v</code> z 9–18 XI 1671 r. dokumentują apelację i kontrzeznania w sprawie <strong>Bielaszkowica-Ratusznego</strong> z udziałem kantora kościoła parafialnego <strong>Floriana Morowieckiego</strong> (<code>#46</code>), wyrok nakazujący wdowie <strong>Agnieszce Jasiewiczowej</strong> spłatę długów testamentowych po <strong>Wawrzyńcu Młynarczyku</strong> (<code>44 złp</code> i <code>20 złp</code>, <code>#46</code>), spór majątkowy <strong>Matyasza Kępki</strong> ze szwagrem <strong>Adamem Łeżykiem</strong> o spadek po starej <strong>Kępinie</strong> i zaginiony kożuch (<code>#42, #45, #47</code>) oraz zeznania <strong>Wojciecha Tokarza</strong> i <strong>Pawła Madeja</strong> w sprawie działu spadkowego po <strong>Bartoszu Kowaliku</strong> na Podlesiu (<code>#48</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VIII: Handel Skórami Kuśnierzy, Żyd Andrzej Abel i Protestacja Ławników (skany 47–50)</h2>
          <div class="chapter-content">
            <p>Ostatnie karty Partii 2 (<code>fol. 22r–23v</code>) odsłaniają rozliczenia kredytowe kuśnierza <strong>Tomasza Łążkowica</strong> z Żydem <strong>Andrzejem Ablem [Ablikiem]</strong> na sumę <code>136 złp</code> (<code>#47–#50</code>) z zeznaniami kuśnierzy <strong>Stanisława Żurkowca</strong> ze wsi Biała [?] i <strong>Jana Barankowica</strong> o zakupie <code>32/50</code> skór na jarmarku przed św. Franciszkiem. Na karcie <code>fol. 23v</code> (<code>#50</code>) ławnicy <strong>Paweł Smarowic</strong> i <strong>Sebastian Balusik</strong> wnieśli protestację przeciw <strong>Sebastianowi Jasiewiczowi</strong> o podważanie testamentu Młynarczyka (kara <code>3 grzywien</code>), a 19–20 XI 1671 r. przeprowadzono obdukcje ran <strong>Marcina Copałki</strong> oraz młynarza z Budzyna <strong>Andrzeja Giela</strong> i jego żony <strong>Maryny</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IX: Wyrok 100 Grzywien Vadium i Spory Listopadowo-Grudniowe 1671 r. (skany 51–58)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 24r–27v</code> zamykają rok <strong>1671</strong> kilkoma przełomowymi orzeczeniami. W przewlekłym konflikcie między byłym rajcą <strong>Stanisławem Nawrockim</strong> a ławnikiem <strong>Matyjaszem Bielaszkowicem alias Ratusznym</strong> zapadł surowy wyrok skazujący Nawrockiego na <code>30 grzywien</code> (po połowie na kościół parafialny i szpital św. Ducha), 4 tygodnie aresztu domowego oraz założenie bezprecedensowego <em>vadium</em> w wysokości <code>100 grzywien</code> (<code>#53</code>). Z kolei sługa rajcy <strong>Szymona Wiązkowica</strong>, <strong>Stanisław Berecki</strong>, oskarżony przez Nawrockiego o kradzież <code>20 złp</code> i żelaz płużnych w drodze sokalskiej, oczyścił się uroczystą przysięgą przy gospodarzu (<code>#53–#58</code>). Pod datą 14 XII 1671 r. zapisano również nakaz osadzenia w wieży <em>Baba</em> kuśnierza <strong>Tomasza Łążkowica</strong> za dług <code>40 złp</code> wobec Żyda <strong>Andrzeja Ablika</strong> (<code>#56</code>) oraz zeznania starszych zboru kraśnickiego <strong>Kopla</strong> i <strong>Heliasza Korzennika</strong> o zakupie pasa srebrnego dla organisty <strong>Jana Grzebuskiego</strong> (<code>#57</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział X: Otwarcie Roku 1672 — Kontrakt przy ul. Lubelskiej i Pożar u Kuśmierza (skany 59–64)</h2>
          <div class="chapter-content">
            <p>Karta <code>fol. 28r</code> (<code>#59</code>) otwiera nowy rok uroczyście nagłówkiem <em>NOVUS ANNUS Dni 1672</em> oraz kontraktem z 12 I 1672 r., w którym szlachetny <strong>Stanisław Sebastian Skarbek</strong> jako opiekun małoletnich siostrzeńców sprzedał podwojciemu <strong>Wojciechowi Kurewicowi</strong> dom przy ul. Lubelskiej za <code>70 złp</code>. Zima i wiosna 1672 r. przyniosły sprawę o <code>7</code> korali powierzonych w trakcie pożaru (<code>#60</code>), zeznania świadków o pożarze wybuchłym z komina <strong>Bartosza Kuśmierza</strong> (<code>#60</code>), spór młynarza <strong>Wojciecha Łazińskiego</strong> z krawcem <strong>Wawrzyńcem Żydkiem</strong> (<code>#61–#62</code>), a także wyrok o pobicie kuśnierza <strong>Bartłomieja Grudnia</strong> w domu <strong>Baltazara Szafra [Szafrankowica]</strong> (<code>#63–#64</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XI: Proces o Czary Przeciw Balasionie i Egzekucja Długów Rajcy Foxa (skany 65–70, 73)</h2>
          <div class="chapter-content">
            <p>Jednym z najciekawszych wątków obyczajowo-prawnych Partii 3 jest proces wytoczony w lipcu 1672 r. przez przedmieszczanina <strong>Bartosza Kłopota</strong> z żoną przeciw wdowie <strong>Marynie Balasionie [Balaowej]</strong> o publiczne posądzenie żony powoda o czary i odbieranie krowom mleka (<code>#66–#67, #73</code>). Sąd po przesłuchaniu świadków oddalił podejrzenie czarów, dopuścił Kłopotów do przysięgi oczyszczającej, a oszczerczynię skazał na <code>6 niedziel</code> posługi w Szpitalu św. Ducha, <code>4 niedziele</code> w klatce (ostatecznie zamienione na <code>3 dni</code> wieży i <code>2 grzywny</code>) oraz publiczne przeprosiny. W tym samym czasie Bractwo Różańcowe uzyskało dekret intromisji w dobra rajcy <strong>Grzegorza Foxa</strong>, który z zaciągniętego długu wpłacił zaledwie <code>2 złp</code> (<code>#68, #70</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XII: Spory Piwowarskie z Żydem Dawidem Muszą i Rozbój na Poddanych z Krężnicy (skany 71–75)</h2>
          <div class="chapter-content">
            <p>Końcowe karty Partii 3 (<code>fol. 34r–36r</code>) dokumentują wielki spór piwowarski z 5 IX 1672 r. między mieszczaninem <strong>Walentym Sitarskim</strong> a Żydem <strong>Dawidem Muszą</strong> o <code>24</code> beczki piwa po <code>4 złp</code>, w którym zeznawali piwowarzy <strong>Wawrzyniec Zając</strong>, <strong>Jędrzej Piwowar</strong> i <strong>Wojciech Lisowski</strong>, ujawniając produkcję słodu i handel piwem także ze Stróżą (<code>#71–#72</code>). Pod dniem 18 VII 1672 r. (<code>#74</code>) odnotowano brutalny napad sług szlacheckich (od P. <strong>Żabickiego</strong> i <strong>Łojowskiego [?]</strong>) na trzech poddanych ze wsi Krężnica (<strong>Jakuba Kutkę</strong>, <strong>Błażeja Wierzbickiego</strong> i <strong>Stefana Latoszka</strong>), a 29 VII 1672 r. sędzia kraśnicki <strong>Piotr Dzierżek</strong> złożył zaprzysiężone zeznania w sprawach kredytowych Żyda <strong>Mośka</strong> przeciw winiarzowi <strong>Wawrzyńcowi Fajglowi</strong> (<code>80 złp</code>) i <strong>Matyjaszowi Kowalikowi</strong> (<code>60 złp</code> za parę koni, <code>#75</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIII: Zawieszenie Sądów przez Żołnierzy i Kradzież Butów na Jarmarku w Bychawie (skany 76–80)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 36v–38v</code> otwierają serię spraw z początku i końca 1672 r.: urzędową wizję szkody <strong>Jana Sascewicza</strong> przeciw <strong>Kazimierzowi Baszkowskiemu</strong> o bezprawne zajęcie koni (<code>#76</code>) oraz dalsze rozliczenie kompromisarzów w sporze <strong>Stanisława Nawrockiego</strong> z <strong>Matyjaszem Bielaszkowicem</strong> (<code>#76–#77</code>). Na skanie <code>#78</code> cechmistrz <strong>Sebastian Karczczyk [Kaszczyk?]</strong> oraz przedmieszczanin <strong>Kasper Saczek</strong> złożyli zeznania obciążające <strong>Marcina Sopelkę</strong> o kradzież <code>3 par butów</code> z wozu <strong>Łukasza Błażeja Kołodziejczyka</strong> na jarmarku w Bychawie oraz kradzież u Żyda w kościele, z rąk którego odbiła go Żydówka. Wyjątkową wagę historyczną ma nota na <code>fol. 38r</code> (<code>#79</code>): <em>Causae et Actiones Vacabantur ob quotidianas incommodas a militibus</em> — dokumentująca zawieszenie sesji sądowych z powodu codziennych uciążliwości i stacjonowania żołnierzy w Kraśniku.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIV: Proces Gardłowy o Podpalenie i Egzekucja Agnieszki Łazenkowskiej na Koronie (skany 81–83)</h2>
          <div class="chapter-content">
            <p>Jednym z najbardziej dramatycznych epizodów całej księgi są karty <code>fol. 39r–40r</code> (<code>#81–#83</code>), zawierające pełny przewód kryminalny w sprawie umyślnego podpalenia domu mieszczanina <strong>Chryzostoma [Krzysztofa] Sado</strong> przez <strong>Agnieszkę Łazenkowską</strong> (z Wiśniówki / na Koronie). Sąd wójtowsko-ławniczy skazał oskarżoną na karę śmierci (<code>#81</code>), a Sąd Komisarski Najjaśniejszego Księcia zatwierdził wyrok, z łaski ze względu na słabość płci zamieniając palenie żywcem na <strong>ścięcie mieczem i spalenie ciała na stosie</strong> (<em>capite plectatur, et post in rogo igne concremetur</em>, <code>#82</code>). Przed egzekucją zbadano ją na miejscu kaźni (<em>confessata</em>) co do udziału wskazanego przez nią wspólnika <strong>Jana Balaja</strong>, po czym ławnicy zrelacjonowali realne wykonanie wyroku (<code>#83</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XV: Wielka Bójka Szablą i Obuchem u Pani Wójtowej oraz Wpis z Adwentu 1671 r. (skany 84–92)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 40v–44v</code> dokumentują wielowątkową sprawę krwawej bójki w izbie pani wójtowej z udziałem <strong>Baltazara i Wojciecha Szafankowiców</strong>, organisty <strong>Jana Strzelewskiego</strong> oraz <strong>Bartłomieja i Jana Grudniów</strong> (<code>#83–#88, #92</code>). Dziesięciu świadków (m.in. rajca <strong>Mikołaj Dubiński</strong>, <strong>Tomasz Szklarz</strong>, służebnice <strong>Katarzyna Wieliczka</strong> i wdowa <strong>Zofia Piotruszyna</strong>) odtworzyło drobiazgowo dobycie szabli przez Wojciecha Szafankowica, wybicie zębów, przewrócenie stołu przez organistę ciągnącego syna Bartoszowego za czuprynę oraz użycie obucha. W obrębie tej sekcji znajduje się też wpięta karta z grudnia 1671 r. (<code>#89</code>) z limitacją sądów na 1672 r. oraz kontrakt kupna domu przez <strong>Wojciecha Kurowica</strong> od szl. <strong>Stanisława Sebastiana Skarbka</strong> z małżonką <strong>Zuzanną z Łaszczów</strong> za <code>70 złp</code> (<code>#90</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVI: Pożar z Komina u Bartosza, Świadkowie Żydowscy i Obrona Błażeja Kołodziejczyka (skany 93–100)</h2>
          <div class="chapter-content">
            <p>Ostatnia grupa skanów Partii 4 (<code>fol. 45r–48v</code>) ukazuje gęstą sieć procesów sąsiedzkich ze stycznia i lutego 1672 r.: bójkę w karczmie przeciw <strong>Łukaszowi Pacanowskiemu</strong> z wybiciem zębów (<code>#93–#94</code>), spory <strong>Macieja Cukielki</strong> i <strong>Bartłomieja Rodzonka</strong> z <strong>Stanisławem i Zuzanną Majerowskimi</strong> (<code>#95, #97–#100</code>) oraz głośny proces ławnika <strong>Błażeja Kołodziejczyka</strong> przeciw <strong>Balajowej</strong> o oszczercze pomówienie o podpalenie (<code>#91, #96, #98–#100</code>). Przesłuchano kilkunastu świadków — w tym cieślę <strong>Ignacego Ładnorka</strong>, Żyda <strong>Marka Chaję</strong> oraz Żyda <strong>Moszka Skolnika</strong> (<em>sub lege Mosaica</em>, <code>#99</code>) — którzy potwierdzili, że ogień wyszedł z komina Bartosza, a Błażej z Żydami i chrześcijanami gasił pożar. Na <code>fol. 48v</code> (<code>#100</code>) odnotowano ponadto proces o zbieranie zboża i podatków poza rejestrem radzieckim (<strong>T. Taiczyk vs S. Kilianek</strong>) oraz manifestację Żyda <strong>Lejzora</strong> przeciw mieszczaninowi janowskiemu o <code>90 złp</code>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVII: Procesy z Początku 1672 r. i Drugie Podpalenie (Krzysztof Troicki vs Balaj, skany 101–104)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 49r–50v</code> domykają serię spraw z zimy 1672 r. (luty): proces <strong>Adama Zdeba</strong> z rajcą <strong>Michałem Dubielowicem</strong> o wieprza zakończony uwolnieniem pozwanego (<code>#101–#102</code>), wielki wyrok w sporze <strong>Bartłomieja Rodzonka</strong> z <strong>Stanisławem i Zuzanną Majerowskimi</strong> (<code>#101</code>) oraz wyrok z <code>#104</code> skazujący <strong>Marynę Balajową</strong> na <code>2 tygodnie</code> więzienia i grzywnę za oszczerstwa wobec ławnika <strong>Błażeja Kołodziejczyka</strong>. Szczególną wartość ma manifestacja <strong>Krzysztofa Troickiego</strong> oraz braci <strong>Sebastiana Pacanowskiego i Pawła Tonkowskiego</strong> z 10 II 1672 r. (<code>#102–#103</code>), ujawniająca kolejne podpalenie domu w Kraśniku dokonane z namowy <strong>Jana Balaja</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVIII: Najazd Chorągwi Starosty Wolbromskiego i Uchwała o Pożyczce 600 złp (skany 105–110)</h2>
          <div class="chapter-content">
            <p>Od skanu <code>#105</code> (<code>fol. 51r</code>) księga przechodzi do akt z lata <strong>1673 r.</strong>, otwierając się dekretem spadkowym <strong>Katarzyny Kiliankowej</strong> (<code>100 złp</code> długu u Żydów i <code>15 kóp</code> żyta) oraz kontraktem sprzedaży ćwierci roli <em>Grzebieniowskiej</em> za <code>60 złp</code> przez <strong>Reginę Olechową</strong> <strong>Jakubowi Wardęszce</strong> (<code>#106–#107</code>). Kulminacją tej części jest dramatyczny protokół z <strong>25 VI 1673 r.</strong> (<code>#108–#109</code>): zbrojny najazd chorągwi starosty wolbromskiego <strong>Psarskiego</strong> pod dowództwem namiestnika <strong>Dobroskiego</strong>, który cisnął o ziemię uniwersał hetmana polnego koronnego, kazał wybić kłódkę w bramie miejskiej i porąbał mieszczan (m.in. burmistrza <strong>Wawrzyńca Zydkowicza</strong>, <strong>Tomasza Kochańskiego</strong>, kowala <strong>Jana Kamieńskiego</strong>) oraz Żydów (<strong>Jakuba Horowicza</strong> i <strong>Abrahama Nechę</strong>). W odpowiedzi na ciężary wojenne pospólstwo uchwaliło w domu burmistrza <strong>Wojciecha Kurewica</strong> <em>Laudum Commune</em> o zaciągnięciu <code>600 złp</code> pożyczki u proboszcza kraśnickiego na podymne i wyprawę wojenną (<code>#110</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIX: Procesy Kryminalne i Ułaskawienia — Grudzieńek, Muszka i Głuszek z Rzeczycy (skany 111–118, 125)</h2>
          <div class="chapter-content">
            <p>Czerwiec i lipiec 1673 r. przyniosły trzy głośne procesy o kradzież z udziałem egzekutora i pręgierza miejskiego. <strong>Jan Grudzieńek</strong> (syn kuśnierza Bartosza), oskarżony przez wdowę <strong>Zofię Kołodziejczykową</strong> i wdowę <strong>Pańkową</strong> o okradzenie skrzyń ze złota, srebra i <code>20 złp</code>, po wyroku na tortury został ułaskawiony od gardła na <code>30 plag</code> pod pręgierzem i <code>12 niedziel</code> więzienia w Bramie Krakowskiej, podczas gdy paserkę <strong>Zofię Janową</strong> wywołano z miasta (<code>#111–#113, #125</code>). Złodziej <strong>Piotr Muszka</strong> otrzymał <code>50 plag</code> pod pręgierzem za kradzież u <strong>Moniki Oraśkowicowej</strong> (<code>#113–#114</code>), a poddany z Rzeczycy <strong>Wawrzyniec Głuszek</strong>, skazany pierwotnie na śmierć na szubienicy za wspólnictwo z Balajem i kradzieże u <strong>Macieja Cukielki</strong> oraz <strong>Wojciecha Szumny</strong> z Pasieki (<code>#115–#116</code>), uzyskał ułaskawienie (<em>Relaxatio Decreti</em>) na <code>60 plag</code>, leżenie krzyżem w kościele i porękę kilkunastu gospodarzy z Rzeczycy i Pasieki (<code>#118</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XX: Bunt Chłopski Przeciw Akcyzie i Taksa Robotników Żniwnych 1673 r. (skany 119–124)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 58r–60v</code> dokumentują napięcia społeczno-podatkowe lata 1673 r.: wybuch buntu chłopów na targu w Kraśniku przeciw poborcy akcyzy, rajcy <strong>Stanisławowi Nawrockiemu</strong>, podburzanych przez Żyda <strong>Szymona Joska</strong> arendarza blinowskiego hasłem o zniesieniu akcyzy w Lublinie (<code>#119–#121</code>). Obie strony złożyły wzajemne protestacje i przesłuchały świadków z Kraśnika, Opoki, Rzeczycy, Rudnika Małego i Chrzanowa. Obok protestacji ławnika <strong>Jana Chrzelewskiego</strong> o zdeptanie <code>24</code> zagonów zboża (<code>#122</code>) i taksy kożuszka przez Żyda <strong>Dawida Muszę</strong> na <code>14 złp 11 gr</code> (<code>#123</code>), skan <code>#124</code> zachował unikatowe <em>Laudum Commune</em> ustalające maksymalne dniówki żniwne pod vadium <code>20 grzywien</code>: <code>10 gr</code> za dzień od sierpa (<code>8 gr</code> z obiadem) oraz <code>9 gr</code> do kosy.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXI: Kontrakt Budzyński Pyszczyków z Mazurem i Śledztwo w Stróży o Śmierć Dziecka (skany 126–133)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 61v–64v</code> zamykają trzecią skargę kuśnierza <strong>Tomasza Paichowica</strong> przeciw <strong>Janowi Grudzieńkowi</strong> o kradzież skóry kozłowej i <code>4 złp</code> oraz nocne włóczęgi z Balajem (<code>#126</code>), a także kontrakt sprzedaży domu z ćwiercią roli we wsi <strong>Budzyń</strong> przez <strong>Jerzego i Annę Pyszczyków</strong> <strong>Stanisławowi Mazurowi</strong> za <code>15 złp</code> (<code>#127–#128</code>). Na kartach <code>fol. 63r–64v</code> (<code>#129–#133</code>, przy czym skan <code>#133</code> stanowi dublet mikrofilmu skanu <code>#132</code>) zachował się blok akt o wcześniejszej/mieszanej chronologii: m.in. zeznania sześciu świadków ze <strong>Stróży</strong> (w tym ławników <strong>Filipa Adama</strong> i <strong>Wojciecha Kępki</strong>) potwierdzających, że dziecko po odprawieniu mamki <strong>Pawełkowej</strong> zmarło wskutek srogiej <strong>ospy i bolączki</strong> (<code>#129–#130</code>), jak również wyrok skazujący <strong>Macieja Klimaska</strong> na <code>1 tydzień</code> wieży <em>Baba</em> i <code>5 złp</code> kary w sporze z <strong>Walentym Pyzikiem</strong> (<code>#131</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXII: Działy Gruntowe Rodziny Kępków i Pyzików oraz Trwoga Tatarska (skany 134–140)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 65r–68v</code> przynoszą dwa rozbudowane wyroki działowo-majątkowe z remisy komisarzy w sprawie <strong>Walentego Pyzika</strong> (<code>#134–#135</code>) i <strong>Adama Pyzika</strong> (<code>#140</code>) przeciw <strong>Maciejowi Kępce</strong> o grunt po żonie <em>Kępionce</em>, obciążony czynszem kościelnym po <code>3 złp 15 gr</code> (łącznie <code>7 złp</code>) pod bezprecedensowym rygorem gąsiora dworskiego, łańcucha w niedzielę i <code>20 grzywien</code> winy. Na <code>fol. 66r–67r</code> (<code>#136–#138</code>) odnotowano proces o spalenie chałupy <strong>Macieja Skrzypka</strong> (zeznania komorników <strong>Grzegorza Grabarza</strong> i <strong>Jadwigi Pałubowej</strong> o ogniu nad drzwiami siennymi z zewnątrz), spór <strong>Walentego Karbka</strong> z <strong>Pawłem Sukiennikiem</strong> o stodołę Szafankowską, protestację Żyda lubelskiego <strong>Lejzora Łazarzowica</strong> przeciw furmanom z Goraja oraz sprawę krowy zaginionej podczas <strong>trwogi od Tatarów</strong> (<strong>T. Starybracik vs S. Magierowski</strong>, <code>#138–#140</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIII: Wizja Folwarku Szafankowskiego i Kradzież Włoka Klasztornego (skany 141–146)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 69r–71v</code> dokumentują urzędową wizję lokalną ławników <strong>Michała Dubielowica</strong> i <strong>Sebastiana Balusika</strong> w zrujnowanym folwarku <strong>Wojciecha Szafankowica</strong> arendowanym przez <strong>Walentego Karbka</strong> (<code>#141–#142</code>), wyrok dla <strong>Macieja Biernackiego</strong> na <code>17 złp</code> za żyto (<code>#143</code>) oraz wyrok zaoczny Bractwa Różańcowego przeciw <strong>Tomaszowi Jajczykowi</strong> na <code>30 złp</code> z prawem egzekucji na dobrach (<code>#144</code>). Szczególnie barwną sprawą z pogranicza kłusownictwa i prawa własności jest proces <strong>Konwentu Kraśnickiego</strong> przeciw <strong>Jakubowi Liskowi</strong> o kradzież wielkiego <strong>włoka rybackiego</strong>, którym Lisek wraz z synem Balajowym i Tokarczykiem łowił ryby na stawiskach w Budzyniu (<code>#145–#146</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIV: Awantura w Domu Żydówki Zariczki i Pobicie S. Pietraka Obuchem (skany 147–150)</h2>
          <div class="chapter-content">
            <p>Ostatnie skany Partii 6 (<code>fol. 72r–73v</code>) przynoszą zeznanie <strong>Sebastiana Mazianowicza</strong> o nocnym gwałcie i krzykach w zamkniętym domu Żydówki <strong>Zariczki</strong> (<code>#147</code>), spór panny <strong>Marianny Częstkowiczówny</strong> przeciw <strong>Janowi Szymurze</strong> o dom po ojcu <strong>Mateuszu Częstkowicu</strong> oraz ugodę <strong>Tomasza Paichowica</strong> z <strong>Aleksandrem Szymańskim</strong> pod vadium <code>15 grzywien</code> (<code>#148</code>). Wreszcie karty <code>fol. 73r–73v</code> (<code>#149–#150</code>) przywracają wyraźną datację na <strong>czerwiec 1673 r.</strong> (po św. Trójcy i w oktawę Bożego Ciała): uwolnienie <strong>Wawrzyńca Dudka</strong> z pozwu <strong>Zofii Wolakowej</strong> o najście domu z furią (<code>#149</code>) oraz obdukcję ran przedmieszczanina <strong>Sebastiana Pietraka</strong> pobitego obuchem przez <strong>Baltazara Szafankowica</strong> tak mocno, że obuch pękł, w obecności <strong>Pawła Madeya</strong> wójta gromadzkiego z Budzynia i Piasków (<code>#150</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXV: Otwarcie Roku 1674, Sprzedaż Słodowni Żydowi M. Koplikowi i Ogród Bractwa Różańcowego (skany 151–161)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 74r–79r</code> zamykają sprawę kosztowności (<code>19</code> sztuk srebra, <code>29</code> korali, <code>12</code> ortów) skradzionych przez <strong>Jana Grudzieńka</strong> i zastawionych u Żyda <strong>Izraela</strong> (<code>#151–#152</code>), a od skanu <code>#153</code> otwierają rok <strong>1674</strong> (<em>Utinam DEO Feliciter novus Annus incipiatur</em>). Na <code>fol. 76r</code> (<code>#155</code>) zapisano doniosły kontrakt sprzedaży własnej słodowni z ogrodem przez <strong>Wawrzyńca Zająca</strong> z małżonką Żydowi kraśnickiemu <strong>Moszkowi Koplikowi</strong> za <code>200 złp</code>. Z kolei w styczniu 1674 r. (<code>#157</code>) skazano <strong>Panka</strong> za pobicie Żyda <strong>Abrama</strong> we młynie na siedzenie w drewnianej klatce na bramie miejskiej przez cały dzień, a na <code>fol. 78v</code> (<code>#160</code>) ks. dziekan <strong>Tomasz Pomoracki</strong> jako przełożony Bractwa Różańcowego przejął opuszczony ogród po śp. <strong>Stanisławie Borkowskim</strong> za Fortą Podleską za <code>50 złp</code> zapisu nieboszczki <strong>Kurewiczowej</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVI: Tumult Antyżydowski 1675 r., Banicja M. Ryczywołka i Proces o Banię Gorzałczaną (skany 162–170)</h2>
          <div class="chapter-content">
            <p>Karta <code>fol. 79v</code> (<code>#162</code>) otwiera rok <strong>1675</strong> skryptem dłużnym <strong>Jana Młynarza ze Stróży</strong> na <code>40 złp</code> wobec arendarza <strong>Marka Ularowskiego</strong> oraz dramatyczną protestacją Żyda <strong>Eliasza Korzennika</strong> (<code>#162–#163</code>) o pijacki tumult poddanych Sędziego Ziemskiego Lubelskiego (<strong>Wawrzyńca Łukasika</strong>, <strong>Wojciecha i Walentego Wójcików</strong>), którzy w oktawę Trzech Króli pobili Żydów na Ulicy Żydowskiej i w Rynku. W tym samym czasie egzaktorzy miejscy <strong>Stanisław Nawrocki</strong> i <strong>Aleksander Fox</strong> protestowali przeciw burmistrzowi <strong>Antoniemu Chmielowskiemu</strong> o brak egzekucji podatkowych (<code>#163</code>), złodzieja <strong>Marcina Ryczywołka</strong> skazano na tydzień wieży na Ratuszu i <strong>wygnanie z miasta</strong> (<code>#167–#168</code>), a kotlarz <strong>Piotr Ogonek</strong> wytoczył Żydowi <strong>Markowi Chai</strong> wielki proces gospodarczy o zniszczenie bani gorzałczanej (<code>90 złp</code>) i słodowni (<code>70 złp</code>, <code>#169–#170</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVII: Wielki Pożar Miasta Kraśnika w 1678 r. (skany 171–173)</h2>
          <div class="chapter-content">
            <p>Na <code>fol. 84r</code> (<code>#171</code>) księga przechodzi do roku <strong>1678</strong>, dokumentując proces z 15 VIII 1678 r. wytoczony przez instygatora i pospólstwo miasta Kraśnika (w obecności podstarościego <strong>Jakuba Stępkowskiego</strong>) przeciw mieszczce <strong>Dorocie Bambinie</strong> i jej zięciowi <strong>Wojciechowi Dziwanowskiemu</strong> o wzniecenie pożaru i <strong>spalenie miasta Kraśnika</strong>. Mimo przysięgi oczyszczającej oskarżonych, sąd (powołując się na deklarację pana dziedzicznego kasztelana halickiego) zasądził <code>200 złp</code> z ich gruntów na poratowanie pogorzelców (<code>#172</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVIII: Elekcja Władz Miejskich i Pięciu Cechmistrzów w 1679 r. oraz Roty Przysiąg (skany 174–175)</h2>
          <div class="chapter-content">
            <p>Zamykające Partię 7 karty <code>fol. 86r–86v</code> stanowią bezcenny dokument ustrojowy miasta Kraśnika z <strong>1679 r.</strong> Karta elekcyjna (<code>#174</code>) wymienia pełny skład dawnej ławy, burmistrza <strong>Marcina Sitarskiego</strong>, egzaktorów miejskich (w tym <strong>Wojciecha Kołodziejczyka</strong>) oraz pięciu <strong>cechmistrzów</strong> (<em>Archimagistri</em>): kuśnierzy (<strong>Tomasz Paichowic</strong>), szewców (<strong>Marcin Sitarski</strong>), krawców (<strong>Paweł Chmarowic</strong>), kowali (<strong>Grzegorz Fox</strong>) i tkaczy (<strong>Sebastian Balusik</strong>). Na odwrocie (<code>#175</code>) wpisano trzy pełne, kanoniczne roty przysiąg: <strong>Przysięgę Radziecką</strong>, <strong>Przysięgę Przysiężników</strong> oraz <strong>Przysięgę Nowego Mieszczanina</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIX: Przyjęcia do Prawa Miejskiego 1679 r. i Fałszywy Korzec na Targu (skany 176–181)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 87r–89v</code> kontynuują księgę elekcyjną i radziecką z <strong>1679 r.</strong>, otwierając się rotami przysiąg <strong>Starszych Cechów</strong> oraz <strong>Sług Miejskich</strong>, a następnie przyjęciem do prawa miejskiego (<em>Ius Civile</em>) pięciu nowych mieszczan: <strong>Stanisława Sobieckiego</strong>, <strong>Wojciecha Kostki</strong>, <strong>Szczepana Cwieki</strong>, <strong>Stanisława Kwiatkowskiego</strong> (<code>#176</code>) oraz <strong>Macieja Mikowskiego</strong> (<code>#177</code>). Ten ostatni jako instygator urzędowy wytoczył proces <strong>Maciejowi Skrzypkowi</strong> i jego żonie o posługiwanie się na targu <strong>fałszywym korcem</strong> oraz rzucenie się z kamieniem na sługę miejskiego — sąd skazał ich na tydzień więzienia, <code>12 grzywien</code> kary i <code>12 gr</code> dla sług miejskich (<code>#180</code>). Obok spraw o pobicie Żyda <strong>Abrama Gąsiorka</strong> (<code>#177–#178</code>) zapisano też wyrok i kontrakt sprzedaży ogródka między <strong>Grzegorzem Wolakiem</strong> a <strong>Walentym Świechowiczem</strong> za <code>20 złp</code> (<code>#178–#181</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXX: Napad z Obuchem na Burmistrza J. Chrzelewskiego i Oblata Dekretu S. Koniecpolskiego (skany 182–190)</h2>
          <div class="chapter-content">
            <p>Wiosna i lato 1679 r. (<code>fol. 90r–93v</code>) przyniosły intensywne spory kredytowo-handlowe mieszczan z Żydami kraśnickimi (<strong>Smul</strong>, <strong>Moszko Koplikowic</strong>, <strong>Ancel</strong>, <strong>Marek Ularowski</strong>, <strong>Feliks</strong>, <code>#182–#186, #188–#190</code>, przy czym skan <code>#189</code> stanowi dublet mikrofilmu skanu <code>#188</code>), jak również wyrok w sporze o konie z <strong>Bartłomiejem Hubką</strong> z <strong>Modliborzyc</strong> (<code>#185</code>). Szczególny wydźwięk ustrojowy ma protestacja burmistrza/ławnika <strong>Jana Chrzelewskiego</strong> przeciw <strong>Józefowi Curelikowi</strong> o znieważenie jego urzędu i napad z obuchem w domu Żyda <strong>Mośka Koplowica</strong> (<code>#184</code>). Ponadto rajcy <strong>Grzegorz Fox</strong> i <strong>Michał Dubielowic</strong> dokonali oblaty dekretu komisarskiego <strong>Stanisława Koniecpolskiego</strong> starosty dolińskiego z 1672 r. (<code>#187</code>), a ks. <strong>Augustyn Pomoracki</strong> egzekwował od rajcy Foxa wykonanie dekretu Trybunału Zamojskiego (<code>#186, #188</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXI: Szabrownictwo Podczas Trwogi Tatarskiej i Bójka M. Sopelki (skany 191–195)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 94r–96r</code> dokumentują dramatyczne zeznania o rabunku mienia podczas <strong>trwogi tatarskiej</strong> (<em>pod czas trwogi przyszłey od Tatarow</em>), kiedy mieszkańcy uciekali z miasta. Żyd <strong>Moszko Koplik</strong> oskarżył <strong>Sobotkę alias Rożniatowskiego</strong>, <strong>Macieja Szypskę [Szyszkę?]</strong>, <strong>Partykę</strong>, <strong>Macala</strong> i <strong>Grzegorza Wolaka</strong> o rozgrabienie jego domu z garców gorzałczanych, naczyń, żyta i kół od wozu (<code>#191–#194</code>), co potwierdzili świadkowie <strong>Jakub Wolski</strong> i <strong>Wojciech Butka</strong>. Na skanie <code>#191</code> zeznano również o bójce <strong>Marcina Sopelki</strong> z młynarzem w domu żydowskim, a na <code>#195</code> rozpoczęto procesy z <strong>1674 r.</strong> między <strong>Pawłem Różyńskim</strong> a <strong>Grzegorzem Stryjowskim</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXII: Proces o 45 Snopów Żyta (A. Panek vs T. Jaszek) i Chłosta 30 Plag (skany 196–200)</h2>
          <div class="chapter-content">
            <p>Ostatnia grupa skanów Partii 8 (<code>fol. 96v–98v</code>) przynosi głównie akta z listopada <strong>1678 r.</strong>, zdominowane przez wieloetapowy proces sąsiedzki <strong>Andrzeja Panka</strong> (oraz <strong>Macieja Skrzypka</strong>) przeciw <strong>Tomaszowi Jaszkowi</strong> o wywiezienie z pola <code>45</code> snopów żyta i owsa (<code>#196–#200</code>). Świadkowie <strong>Maciej Słabek</strong> i parobek <strong>Tomasz Dębski</strong> obciążali Jaszka, natomiast parobek <strong>Grzegorz Kłopotek</strong> i <strong>Wawrzyniec Dudek</strong> zeznawali, że wozili nocą wyłącznie własne zboże. Na skanie <code>#199</code> zachował się również wyrok skazujący na <code>30 plag</code> za kradzież sukni z komory oraz spór <strong>Wojciecha Wardęgi</strong> z <strong>Marcinem Stadnickim</strong>, <strong>Wawrzyńcem Kieleńskim</strong> i <strong>Bartłomiejem Rodzonkiem</strong> o szkodę w owsie.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXIII: Otwarcie Akt Wójtowskich 1679 r., Pożar u Żyda Mośka i Obdukcje w Szpitalu Farnym (skany 201–209)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 99r–103v</code> zamykają rok 1678 protestacją <strong>Zofii Płazowej</strong> o kradzież rzeczy w noc pożaru oraz rozprawami przed św. Katarzyną (<code>#201–#202</code>), a od skanu <code>#203</code> (<code>fol. 100v</code>, brak w mikrofilmie klatki <code>100r</code>) otwierają księgę roku <strong>1679</strong> formułą <em>Incipit Novus Annus 1679</em>. Pięciu świadków (<strong>J. Niedźwionek</strong>, <strong>M. Skrzypek</strong>, <strong>J. Paluchowa</strong>, <strong>Sz. Jagiełło</strong>, <strong>W. Łatka</strong>) złożyło szczegółowe zeznania o ratowaniu kramnicy i kożuchów podczas pożaru u Żyda <strong>Mośka</strong> (<code>#204–#205</code>). Z kolei na <code>#208–#209</code> zapisano dwie drastyczne obdukcje ran: młodzieńca <strong>Szymona Klekowica</strong> porąbanego szablą oraz <strong>Doroty Pąskowskiej</strong>, leżącej w szpitalu kościoła farnego po ciężkim pobiciu przez męża Pawła.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXIV: Suplika o Dział Ojcowizny (fol. 104v/104r) i Zbezczeszczenie Cmentarza Farnego przez W. Kudrelika (skany 210–217)</h2>
          <div class="chapter-content">
            <p>Na karcie <code>fol. 104</code> (zmikrofilmowanej odwrotnie: <code>104v</code> na <code>#210</code> przed <code>104r</code> na <code>#211</code>) wklejono unikatową suplikę syna do sądu wójtowskiego wyliczającą wieloletnie nakłady na utrzymanie ojca (pożyczki u <strong>p. Kamockiego</strong> i <strong>Marcina Starego</strong>, zakup wozu w Turobinie za <code>30 złp</code>) oraz szczegółowy inwentarz pośmiertny. Na skanie <code>#212</code> wpisano przyjazną ugodę <strong>Stanisława Szymona Szygowskiego</strong> z bratem <strong>Wojciechem Bzurkowskim</strong> o odbudowę domu po pożarze miasta za <code>200 złp</code>. Centralne miejsce zajmuje jednak proces karny przeciwko <strong>Wojciechowi Kudrelikowi</strong> o napaść z gołą szablą na <strong>Szymona Klekowica</strong> w bramie cmentarza farnego (<em>violatio coemeterii</em>, <code>#214–#217</code>), zakończony wyrokiem 2 niedziel wieży pańskiej, <code>6 grzywien</code> wosku do zakrystii, <code>10 grzywien</code> odszkodowania, zapłaty balwierza i <code>6 grzywien</code> sądowi.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXV: Zajście w Domu Berka Krawca, Obrót Nieruchomościami Wójta W. Janaszkowica i Furtka Klasztorna (skany 218–222)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 108r–110r</code> łączą zeznania świadków (m.in. wdowy <strong>Małgorzaty Krawcowej</strong>) o gwałtownym starciu <strong>Sardsika</strong> z <strong>Miedzionkiem</strong> i Żydami w domu <strong>Berka Krawca</strong> oraz groźbach przed domem <strong>Dawida</strong> (<code>#218–#220</code>) z dwiema ważnymi transakcjami majątkowymi. Na skanach <code>#220–#221</code> wójt i sędzia kraśnicki <strong>Wojciech Janaszkowic</strong> wraz z żoną <strong>Różą</strong> sprzedali grunt na <strong>Podlesiu</strong> (po śp. słodowniku <strong>Pawle Janaszkowicu</strong>) <strong>Grzegorzowi Guckiemu</strong> za <code>600 złp</code>, natomiast wdowa <strong>Ewa Starzyńska</strong> w asyście ławnika <strong>Sobestiana Polusiewicza</strong> sprzedała zrujnowany domek przy <strong>Furcie Klasztornej</strong> <strong>Janowi Frankowi</strong> za <code>90 złp</code> z prawem dożywocia w izbie (<code>#221–#222</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXVI: Kradzież Śledzi w Drodze na Jarmark w Turobinie i Spory Kredytowe przed Zwiastowaniem 1679 r. (skany 223–225)</h2>
          <div class="chapter-content">
            <p>Końcowe skany Partii 9 (<code>fol. 110v–111v</code>) dokumentują protestację Żyda <strong>Grocha Kozłowica</strong> przeciw <strong>Wawrzyńcowi Żytkowicowi</strong> o wyzwanie od „złodzieja pogańskiego” na ustępie sądowym oraz wyrok przeciw <strong>Kawrockiej</strong> o <code>4 złp</code> za słoninę (<code>#223</code>). Na skanie <code>#224</code> kupiec żydowski z Lublina <strong>Marek Chaimowicz</strong> wniósł protestację przeciwko furmanowi lubelskiemu <strong>Niewierowskiemu</strong> o wykradzenie śledzi z beczki w drodze na jarmark do <strong>Turobina</strong>, co potwierdzili urzędowi rewizorzy <strong>S. Szebesowski</strong> i <strong>P. Norkowski</strong> oraz furman <strong>Andrzej Pączek</strong> z <strong>Olbięcina</strong>. Na <code>#225</code> Żyd <strong>Grocho Moskowic</strong> uzyskał nakaz egzekucji <code>40 złp</code> na dobrach <strong>Wojciecha Kogaya</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXVII: Kompromis o Garce Gorzałczane, Kontrakty za Bramą Lubelską i Sprawy Poświąteczne 1679 r. (skany 226–230)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 112r–114r</code> rozpoczynają się wklejoną mniejszą kartką z relacją kompromisu między Żydem <strong>Markiem Chają</strong> a <strong>Piotrem Kołodziejem</strong> o zwrot spalonego garca gorzałczanego (<code>32 złp</code> / <code>22 złp</code> do odkupienia u kotlarza, <code>#226–#227</code>). Po Wielkanocy <strong>1679 r.</strong> (<code>#228</code>) otwarto sesje sądu wójtowsko-ławniczego, gdzie <strong>ks. Augustyn Pomoracki</strong> jako dyrektor bractwa różańcowego dochodził należności od <strong>Wawrzyńca Duzika</strong> i <strong>Pawła Szubki</strong>. Z kolei na <code>#229</code> wpisano dwie oblaty kontraktów sprzedaży chałupy za <strong>Bramą Lubelską</strong> przy gościńcu lubelskim naprzeciw szpitala św. Ducha przez <strong>Piotra Bzurka alias Kołodzieja</strong> i żonę <strong>Annę</strong> na rzecz Żyda <strong>Marka Chai</strong> za <code>150 złp</code> (z <code>15 złp</code> czynszu dla kościoła św. Ducha).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXVIII: Konflikt A. Malickiego z Synagogą Kraśnicką o Przysięgę w Bóżnicy (skany 231–235)</h2>
          <div class="chapter-content">
            <p>Wiosną <strong>1679 r.</strong> (<code>fol. 114v–116r</code>) doszło do głośnego sporu o <code>27 złp</code> między szlachetnym <strong>Andrzejem Malickim</strong> a Żydami kraśnickimi (<strong>Moszko</strong> i starsi synagogi). Po manifestacji Malickiego przeciwko ławnikom (<code>#231–#232</code>), Żydzi w asyście <strong>Szkolnika</strong> wnieśli protestację i kontraprotestację (<code>#232–#233</code>, przy czym skan <code>#234</code> stanowi dublet mikrofilmu skanu <code>#233</code>), opisując jak Malicki wywołał tumult w szkole żydowskiej i nie dopuścił do odebrania przysięgi przez delegowanych ławników <strong>Sobestiana Polusiewicza</strong> i <strong>Stanisława Grymuszkę</strong>. Spór zakończył się ugodową kwitacją starszych synagogi dla Malickiego na skanie <code>#235</code> (<code>fol. 116r</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXIX: Dział Braci Wardęgów, Wklejona Replika o Pustkę Grzebieniewskiego i Koligacje z Izbicy (skany 236–244)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 116v–120v</code> obfitują w bogaty materiał majątkowy i genealogiczny: spór braci <strong>Jakuba i Wojciecha Wardęgów</strong> o podział ojcowizny (<code>#236–#237</code>), proces wdowy <strong>Zofii Dzierzbowej</strong> z <strong>Pawłem Stankowskim</strong> o 3-letnią dzierżawę ogródka (<code>#237–#238</code>) oraz wklejona mniejsza karta (<code>fol. 118r–118v</code>, <code>#239–#240</code>) z repliką sądową o pustkę po <strong>Grzebieniewskim</strong> i wykazem długów (m.in. za bakałarza <code>80 złp</code>). Po obdukcji ran <strong>Katarzyny Chudzikowej</strong> pobitej kijem przez szwagra Wojciecha (<code>#241</code>), na <code>#242–#244</code> zapisano szczegółowe zeznania starego <strong>Jana Kuśnierza</strong> i wdowy <strong>Doroty Kowalowej</strong> odtwarzające trzy pokolenia migracji między <strong>Izbicą</strong> a <strong>Kraśnikiem</strong> (rodziny <strong>Jana Furmana</strong>, <strong>Róży Rybakowej</strong>, <strong>Stanisława Kowala</strong> i <strong>Maryny Cieszkowiczowej</strong>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XL: Kradzież Koni z Wyżnicy do Turobina i Bójka na Jarmarku w św. Stanisława (skany 245–250)</h2>
          <div class="chapter-content">
            <p>Ostatnia grupa skanów Partii 10 (<code>fol. 121r–123v</code>) dokumentuje sprawę oczyszczenia z zarzutu kradzieży konia służącego <strong>Jana Grudzienia</strong> przez czterech świadków (w tym ławników S. Polusiewicza i S. Grymuszkę, <code>#245–#246</code>) oraz skargę <strong>Walentego Dąbickiego</strong> z <strong>Wyżnicy</strong>, który na jarmarku w Kraśniku rozpoznał swoje skradzione konie (białego i karego z gwiazdką) u mieszczki turobińskiej <strong>Reginy Maśkowskiej</strong> (<code>#246–#247</code>). Na <code>#248–#250</code> zachowały się zeznania świadków (m.in. kramarza <strong>Szymona Dąbrowskiego</strong> z <strong>Osieka</strong>) o bójce <strong>Benedykta Kowala</strong> z <strong>Maciejem Pielaszkiewiczem</strong> na jarmarku w dzień św. Stanisława oraz protestacje <strong>Macieja Stryjowskiego</strong> i <strong>Grzegorza Sokołowskiego</strong> przeciwko <strong>Pawłowi Stankowskiemu</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLI: Wklejona Replika J. Grudzienia, Spór z A. Cymbalistą oraz Sprzedaże Słodowni i Domów z Wyderkafem (skany 251–256)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 124r–126v</code> otwiera wklejona mniejsza kartka z repliką procesową <strong>Jana Grudzienia</strong> oraz wzajemnymi protestacjami <strong>Sobestiana Studzickiego</strong> i <strong>Andrzeja Maciejewskiego alias Cymbalisty</strong> o pobicie w gospodzie i wybicie zębów (<code>#251–#252</code>). Na skanach <code>#253</code> i <code>#255–#256</code> zapisano dwie ważne transakcje nieruchomościami z udziałem ludności żydowskiej: <strong>Walenty Kołodziej</strong> z żoną <strong>Anną</strong> sprzedali słodownię za Bramą Lubelską nad rzeką ku szpitalowi św. Ducha Żydowi <strong>Markowi Chai</strong> za <code>150 złp</code>, natomiast <strong>Wojciech Kofranowic</strong> z żoną <strong>Jadwigą</strong> sprzedali swój dom Żydowi <strong>Heliaszowi Korzennikowi</strong> za <code>250 złp</code> z przejęciem przez nabywcę ciężaru wyderkafowego <code>50 złp</code> (<code>3,5 złp</code> rocznie) na rzecz <strong>Bractwa Różańcowego</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLII: Świadkowie Bójki na Jarmarku, Spór o Łąkę Z. Dzierzbowej i Rozliczenie po Macieju Krawcu (skany 257–262)</h2>
          <div class="chapter-content">
            <p>Na skanie <code>#257</code> czterej świadkowie (Żyd <strong>Berek</strong>, sługa radziecki <strong>Jakub Bobowski</strong>, <strong>Jan Niedźwionek</strong> oraz <strong>Maryna Dukowa</strong>) zeznali z instancji <strong>Benedykta Kowala</strong> o jego kłótni z <strong>Maciejem Pielaszkiewiczem</strong> o skradzione buty i uderzeniu laską na jarmarku. Na <code>#258–#259</code> sąd rozstrzygnął spór wdowy <strong>Zofii Dzierzbowej</strong> z <strong>Pawłem Stankowskim</strong> o łąkę trzymaną w zastawie za <code>40 złp</code>. Z kolei na <code>#260</code> (<code>fol. 129v</code> — brak klatki <code>128v/129r</code> w mikrofilmie) wdowa <strong>Magdalena Soptowa</strong> i córka <strong>Anna Krawcówna</strong> pokwitowały Żyda <strong>Moszka</strong> z wypłaty <code>20 złp</code> po zmarłym <strong>Macieju Krawcu</strong>, a na <code>#262</code> <strong>Piotr Ogonek alias Kołodziej</strong> sprzedał słodownię Żydowi <strong>Markowi Chai</strong> za <code>150 złp</code> z czynszem <code>3 złp 15 gr</code> Bractwu Różańcowemu.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLIII: Napaść z Siekierą Jakuba Wardęgi na Brata oraz Proces Bractwa Różańcowego z Walentym Dubielem (skany 263–270)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 131r–134v</code> przynoszą obdukcję ran Żydówki <strong>Baranowej</strong> oraz sprawę <strong>J. C. Siemianowskiego</strong> przeciw czeladzi <strong>Mateusza Ćwikły</strong> o kradzież sukien podczas pożaru (<code>#263</code>). Szczególny wymiar mają trzy zeznania kobiet (<strong>Dorota Jacikowa</strong>, <strong>Jadwiga Jędrzejowska</strong>, <strong>Zofia Mazurkowa</strong>) w sprawie gwałtownego najścia <strong>Jakuba Wardęgi</strong> z siekierą na dom rodzonego brata <strong>Wojciecha Wardęgi</strong> (<code>#264</code>), zakończonego na <code>#270</code> wyrokiem więzienia w wieży, <code>10 grzywien</code> dla sądu i <code>30 grzywien</code> dla poszkodowanego brata. Równolegle na <code>#267–#269</code> rozegrał się wieloetapowy proces <strong>Bractwa Różańcowego</strong> przeciwko <strong>Walentemu Dubielowi</strong> o <code>100 złp</code> wyderkafu na placu w rynku po zmarłym <strong>Michale Dubielu</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLIV: Pobicie Dziecka przez J. Babaka oraz Alibi Opolskie W. Karaskiego w Sprawie o Podpalenie (skany 271–275)</h2>
          <div class="chapter-content">
            <p>Końcowe skany Partii 11 (<code>fol. 135r–137r</code>) dokumentują sprawę <strong>Łukasza Cielaka</strong> przeciwko <strong>Józefowi Babakowi</strong> o pobicie małego dziecka na ulicy: na podstawie zeznań <strong>Doroty Szulowej</strong>, służącej <strong>Małgorzaty</strong> i <strong>Piotra Tokarza</strong> (<code>#272</code>) sąd skazał Babaka na 3 niedziele więzienia i <code>3 grzywny</code> pod zakładem <code>20 grzywien</code> (<code>#273</code>). Równocześnie na <code>#271, #274–#275</code> wpisano głośną protestację <strong>Wojciecha Karaskiego</strong> przeciwko Żydowi <strong>Szmulowi</strong> i <strong>Ryfce</strong> o bezpodstawne posądzenie o podłożenie ognia podczas pożaru Kraśnika — pięciu świadków (m.in. wdowa <strong>Maryna Kwiatkowa</strong>, ławnik <strong>Tomasz Pąskowicz</strong>, <strong>Marianna Dąbrowska</strong> i <strong>Wojciech Kogay</strong>) potwierdziło, że Karaski przebywał tego dnia na jarmarku w <strong>Opolu Lubelskim</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLV: Finał Procesu Pożarowego (Winiarka Urszula, Starszy Żydowski Wigdor) i Pobicia na Ulicy Żydowskiej (skany 276–285)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 137v–142r</code> zamykają głośny proces Żyda <strong>Szmula</strong> przeciwko <strong>Wojciechowi Karaskiemu</strong> i jego żonie o 4 poduszki (<code>20 złp</code>) zaginione podczas wielkiego pożaru Kraśnika: po zeznaniu starszego żydowskiego <strong>Wigdora</strong> (o ratowaniu skór wołowych przez Karaskową, <code>#277</code>) winiarka <strong>Urszula</strong> dobrowolnie przyznała przed sądem, że to ona sama zabrała poduszki, co skutkowało pełnym uniewinnieniem Karaskiego (<code>#278–#279</code>). Następnie na <code>#285</code> świadkowie <strong>Maciej Mikołajowski</strong> i <strong>Benedykt</strong> ujawnili, że Szmul próbował przekupić ich po <code>2 złp</code> za fałszywe zeznania. Obok tego zapisano obdukcję ran <strong>Szymona Piotrowskiego</strong> pobitego w polu przez ojczyma <strong>Jakuba Plewnika</strong> (<code>#279–#280</code>) oraz czterech świadków (<strong>W. Konopacki</strong>, <strong>A. Gąskowa</strong>, Żydzi <strong>Feliks</strong> i <strong>Abel</strong>) w sprawie pobicia <strong>Jana Grudniowica</strong> przez braci <strong>Wojciecha i Jana Żydków</strong> (<code>#280–#282</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLVI: Napaść w Gospodzie Żydowskiej na A. Lachowskiego i Wyrok 12 Niedziel Wieży (skany 286–292)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 143r–146r</code> (z brakiem klatki <code>fol. 142v</code> w mikrofilmie) przynoszą wielowątkowy proces karny o pobicie <strong>Aleksandra Lachowskiego</strong> podczas tańców w gospodzie żydowskiej (<code>#286–#292</code>). Po obdukcji ciężkich ran przez ławników <strong>Sobestiana Polusiewicza</strong> i <strong>Tomasza Pąskowicza</strong> oraz zeznaniach świadków (<strong>Maciej Polusiewicz</strong>, <strong>Stanisław</strong>, <strong>Tomasz Winiarz</strong>, <strong>Krystyna Ćwikłowa</strong>), sąd wójtowski pod przewodem <strong>Pawła Różyńskiego</strong> i syna <strong>Jakuba</strong> skazał <strong>Wojciecha Kominka</strong>, <strong>Szymona Soleckiego</strong> i <strong>Pawła Dymowskiego</strong> na <code>12 niedziel</code> więzienia w wieży pańskiej, podwójne nawiązki <code>30 grzywien</code> dla poszkodowanego oraz <code>20 grzywien</code> dla sądu (<code>#292</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLVII: Obrót Placami w Rynku (W. Dzierżanowski, J. Barankowic, Żyd Herszko) i Plenipotencja Kanoników (skany 293–297)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 146v–148v</code> (w tym na wklejonej mniejszej karcie <code>fol. 147r–147v</code> na <code>#294–#295</code>) zapisano dwie transakcje nieruchomościami w samym sercu miasta: <strong>Wojciech Dzierżanowski</strong> z żoną <strong>Ewą</strong> sprzedali plac w rynku (między wójtem <strong>Walentym Janaszkowicem</strong> a <strong>Michałem Dubielowicem</strong>) sławetnemu <strong>Janowi Barankowicowi</strong> i żonie <strong>Annie</strong> za <code>150 złp</code> (<code>90 złp</code> gotówką, <code>60 złp</code> na termin, z dożywotnim mieszkaniem do św. Marcina, <code>#294, #296–#297</code>), a także pokwitowali Żyda <strong>Herszka Moskowica</strong> ze <code>160 złp</code> (<code>#296</code>). Ponadto na <code>#295</code> prepozyt kanoników regularnych <strong>ks. Piotr Wereszczyński</strong> ustanowił <strong>Stanisława Drąga</strong> swoim pełnomocnikiem w sądach ziemskim i grodzkim lubelskim.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLVIII: Bunt w Cechu Kuśnierskim (T. Pąskowicz vs St. Cieszkowic) i Spory Sąsiedzkie (skany 298–300)</h2>
          <div class="chapter-content">
            <p>Ostatnia grupa skanów Partii 12 (<code>fol. 149r–150r</code>) dokumentuje z października <strong>1679 r.</strong> głośny konflikt wewnątrz cechu kuśnierskiego: gdy cechmistrz i ławnik <strong>Tomasz Pąskowicz</strong> z braćmi cechowymi prowadził nieposłusznego kuśnierza <strong>Stanisława Cieszkowica</strong> do więzienia, ten wyrwał się i pobił cechmistrza w twarz (zeznania <strong>Jana Sadowskiego</strong>, <strong>Stanisława Soleckiego</strong>, <strong>Szymona Świątka</strong>, <strong>Tomasza Kowalczyka</strong>, <code>#298–#299</code>). Z kolei świadkowie obrony (<strong>Sobestian Studzicki</strong>, <strong>Zuzanna Pankowa</strong> ze Starego Kraśnika i wdowa <strong>Matowikowa</strong>) zeznali, że to cechmistrz bez przyczyny zatrzymał Cieszkowica na ulicy (sprawę odłożono do przyjazdu wójta na <code>#300</code>, obok wyroków w sprawach wdowy <strong>Dronowej</strong> vs <strong>Jakuba Wojtala</strong> ze Zdziechowic oraz <strong>K. Barcheńskiego</strong> vs Żyda <strong>Marka</strong>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLIX: Finał Buntu Cechowego St. Cieszkowica, Poręczenie za Sz. Soleckiego i Spory Majętnościowe 1679 r. (skany 301–307)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 150v–153v</code> otwiera poręczenie sześciu mieszczan (<strong>M. Mikołajowic</strong>, <strong>T. Górka</strong>, <strong>I. Borkowski</strong>, <strong>S. Partyka</strong>, <strong>B. Sadzeń</strong>, <strong>W. Dudek</strong>) za zwolnienie z więzienia <strong>Szymona Soleckiego</strong> (<code>#301</code>), a następnie wyrok w sprawie cechu kuśnierskiego skazujący <strong>Stanisława Cieszkowica</strong> za pobicie cechmistrza <strong>Tomasza Pąskowicza</strong> na <code>12 niedziel</code> wieży, <code>20 grzywien</code> sądowi, <code>10 grzywien</code> szpitalowi i <code>30 plag</code> lub wosk do kościoła (<code>#302–#303</code>). Wśród sporów jesieni 1679 r. wyróżnia się rezygnacja gruntu przy młynie przez wdowę po młynarzu <strong>Dorotę Wilkową</strong> i syna <strong>Jana</strong> na rzecz <strong>Andrzeja Mostrąga</strong> z <strong>Wąwolnicy</strong> (<code>#306</code>) oraz protestacja ławnika <strong>Walentego Dubiela</strong> przeciw szlachetnemu <strong>Janowi Kozłowskiemu</strong> (<code>#307</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział L: Sukcesja po Rajcy Michale Dubielu, Wyderkaf na Niwie Wrocławskiej i Spór W. Dubielowica z Rajcą P. Chmarowicem (skany 308–317)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 154r–159r</code> (z brakiem klatki <code>fol. 157v</code>) skupiają się wokół podziału i zarządu dobrami po zmarłym rajcy <strong>Michale Dubielu</strong>: po wyroku nakazującym wdowie <strong>Annie Dubielowej</strong> zapłatę <code>30 złp</code> za trzyletnie użytkowanie ogrodu i uwolnieniu jej od odpowiedzialności za spaloną stodołę (<code>#308–#309</code>), ławnik <strong>Walenty Dubielowic</strong> sprzedał odziedziczone dobra rajcy <strong>Pawłowi Chmarowicowi</strong> za <code>120 złp</code> (<code>#309</code>) i spłacił <code>50 złp</code> <strong>Bractwu Różańcowemu</strong> (<code>#310</code>). Na <code>#311</code> ławnik <strong>Tomasz Pąskowicz</strong> z żoną <strong>Anną</strong> zapisali Bractwu Różańcowemu czynsz <code>3 złp 15 gr</code> od <code>50 złp</code> z testamentu <strong>Stanisława Kuflowicza</strong> na niwie zwanej <em>Wrocławska</em>. Spór opiekuńczy między W. Dubielowicem a P. Chmarowicem (<code>#312, #315–#316</code>) zakończył się przyjazną ugodą na <code>#317</code>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LI: Przemoc Domowa Jakuba Plewnika, Bójka na Saniach pod Borem Urzędowskim i Koniec Warstwy 1679 r. (skany 318–321)</h2>
          <div class="chapter-content">
            <p>Zapisy z grudnia <strong>1679 r.</strong> (<code>fol. 159v–161v</code>, z brakiem klatki <code>fol. 161r</code>) dokumentują sprawę <strong>Katarzyny Plewnikowej</strong> przeciwko mężowi <strong>Jakubowi Plewnikowi</strong> o bicie i wyganianie z domu pasierbów (<code>#318–#319</code>): po upokorzeniu się pozwanego sąd skazał go 19 grudnia 1679 r. na <code>3 grzywny</code> na szpital, publiczne przeprosiny i zakład pokoju <code>20 grzywien</code>. Na <code>#320</code> młodzieniec <strong>Stanisław Korecki</strong> i <strong>Grzegorz Pezik</strong> zeznali o bójce <strong>Józefa Babaczka</strong> z <strong>Andrzejem Wójcikiem</strong> na saniach pod borem w drodze z jarmarku w <strong>Urzędowie</strong>, a na <code>#321</code> zamknięto warstwę 1679 r. wyrokiem na <strong>Szymona Soleckiego</strong>, <strong>Jakuba Różyńskiego</strong> i <strong>Pawła Dymowskiego</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LII: Przejście Chronologiczne do Roku 1682 i Oblata Dekretu Kasztelana S. D. Borkowskiego z Delegacji Doroty Zamoyskiej (skany 322–325)</h2>
          <div class="chapter-content">
            <p>Na skanie <code>#322</code> (<code>fol. 162r</code>) następuje wyraźna cezura chronologiczna — akta przeskakują z końca 1679 r. do <strong>1682 r.</strong> (<code>1682.</code>). Najważniejszym dokumentem tej warstwy jest wpisana przez oblatę sentencja sądu delegowanego w Lublinie (<code>#322–#324</code>): przed kasztelanem połanieckim <strong>Stanisławem Duninem Borkowskim</strong>, działającym ze specjalnej delegacji <strong>Doroty z Leszczyńskich Zamoyskiej</strong> (kasztelanowej kijowskiej i pani dożywotniej miasta Kraśnika), Żyd <strong>Abraham z Opola</strong> dochodził od Żydów kraśnickich <strong>Wigdora Markowica</strong>, <strong>Erska Koplowicza</strong> i <strong>Kopla Moskowica</strong> sum <code>2000 złp</code> i <code>800 złp</code>. Na <code>#324–#325</code> zapisano relację <strong>Wawrzyńca Bachowskiego</strong> w sprawie śp. <strong>Stanisława Kawrockiego</strong> oraz spory mieszczan z lipca 1682 r. (m.in. Żyd <strong>Heliasz Korzennik</strong> vs <strong>Wojciech Sosnowski</strong> o lisią szubkę).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LIII: Spór o Konie Pośmiertne St. Kawrockiego, Bójki i Żniwa Lata 1682 r. (skany 326–331)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 164r–166v</code> otwierają serię letnich sesji z <strong>1682 r.</strong>: zeznanie <strong>Tomasza Jajczyka</strong> o płocie między Kurelem a Kołakowskim, protestację i obdukcję ran chłopa <strong>Stefana Nosidły</strong> ze wsi <strong>Błonie</strong> pobitego przez rodzonego brata <strong>Jana Nosidłę</strong> (<code>#326</code>) oraz kontynuację procesu o konie zabrane przez <strong>Jakuba Wardęgę</strong> po zmarłym <strong>Stanisławie Kawrockim</strong> (<code>#327–#328</code>). Po zeznaniach <strong>Wawrzyńca Bachowskiego</strong>, <strong>Andrzeja Chmarowica</strong> i <strong>Alberta Lisa</strong> oraz oszacowaniu obu koni na <code>70 złp [?]</code> przez przysięgłych taksatorów <strong>Macieja Pielaszkiewicza</strong> i <strong>Stanisława Krupkę</strong>, sąd miejski odesłał sprawę do sądu zamkowego i podstarościego (<code>#328</code>). Lipiec przyniósł także obdukcję ran <strong>Jana Grudniowica</strong> przeciwko <strong>Janowi Majowskiemu alias Lymbarowi</strong> i <strong>Wojciechowi Foxikowi</strong> (<code>#330</code>), protestację <strong>Andrzeja Macala</strong> przeciw braciom <strong>Soleckim</strong> oraz zeznania Żydów <strong>Mośka</strong> i <strong>Lemla</strong> w sprawie bójki <strong>Bartłomieja Grudnia</strong> z <strong>Cieszkowicem</strong> (<code>#331</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LIV: Limitatio Causarum na Czas Żniw, Wielki Sąd Gajony Sierpnia i Transakcja na Podlesiu (skany 332–338)</h2>
          <div class="chapter-content">
            <p>W połowie sierpnia <strong>1682 r.</strong> wójt kraśnicki <strong>Walenty Janaszkowic</strong> wydał <em>Limitatio Causarum</em> — zawieszenie zwykłych sądów z powodu pilnych robót żniwnych aż do środy po św. Bartłomieju (<code>#334</code>). W tym czasie przeprowadzono jedynie wizję graniczną ławników <strong>Pawła Norkowskiego</strong> i <strong>Jana Chrzelewskiego</strong> w domu młynarza <strong>Wojciecha Łacińskiego</strong> na granicy z gruntem żydowskim (<code>#334</code>). Obrady wznowiono 31 sierpnia na <em>Wielkim Sądzie Gajonym</em> (<code>#335</code>), po czym na początku września zaprotokołowano potrójny areszt ławnika <strong>Tomasza Pazikiewica</strong> na gruncie P. Sikorskiego zwanym <em>Błam</em> przeciw <strong>Monice Niużkiewiczowej</strong> oraz sprzedaż placu i ogrodu na <strong>Przedmieściu Podleśnym</strong> przez wdowę <strong>Jadwigę Jerecbuscową</strong> i opiekuna <strong>Wawrzyńca Dudka</strong> na rzecz <strong>Augustyna i Elżbiety Cwieczków</strong> za <code>50 złp</code> (<code>#337</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LV: Proces Konwentu Kraśnickiego z Rajcą Marcinem Sitarskim o Skradzioną Czapkę i Oskarżenia o Czary (skany 339–346)</h2>
          <div class="chapter-content">
            <p>Wrzesień <strong>1682 r.</strong> (<code>fol. 170v–174r</code>) zdominował głośny proces przeora konwentu kraśnickiego przeciwko rajcy <strong>Marcinowi Sitarskiemu</strong> w sprawie czapki ze srebrnymi krzyżykami skradzionej z zakrystii (<code>#343–#344, #346</code>). Świadkowie (<strong>Ewa Gorlicka</strong>, mieszczanin <strong>Michał</strong>, <strong>Anna Baszkowska</strong>) zeznali o <code>5 złp</code> na wykupienie czapki oraz rozmowach w domu Sitarskich, co doprowadziło do dekretu nakazującego Sitarskiemu zwrot czapki lub zapłatę jej wartości i kosztów konwentowi (<code>#346</code>). Równolegle małżonkowie <strong>Wojciech i Zofia Kominkowicowie</strong> złożyli manifestację przeciwko żonie rajcy, <strong>Mariannie Sitarskiej</strong>, oskarżając ją o dwuletnie uwodzenie ich syna <strong>Szymona</strong> oraz podawanie mu podejrzanych korzeni i ziół (<code>#344</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LVI: Bójki Karczemne u Żyda Mośka i Heliasza, Obdukcja Kowali oraz Spór P. Chmarowica z M. Peonikiem (skany 347–350)</h2>
          <div class="chapter-content">
            <p>Ostatnie karty Partii 14 (<code>fol. 174v–176r</code>) przynoszą ugodę majątkową <strong>Krystyny Mazurowej alias Kujonkowej</strong> z bratem <strong>Tomaszem Haburem</strong> (<code>#347</code>) oraz obdukcję ran kowala <strong>Stanisława Małkowiczowica</strong> pobitego w gospodzie przez drugiego kowala <strong>Jana Ryceka</strong> (<code>#347–#348</code>). W sprawie o spasienie łąki <em>Grochowskiej</em> i zniesławienie sąd skazał <strong>Macieja Peonika</strong> na przeprosiny rajcy <strong>Pawła Chmarowica</strong> w obecności sześciu osób (<code>#349</code>). Całość zamyka wielowątkowy spór między <strong>Marcinem i Marianną Sitarskimi</strong> a <strong>Józefem Rabackim</strong>, <strong>Maciejem Pałką</strong>, <strong>Maciejem Raimakiem</strong> i <strong>Szymonem Soleckim</strong> o nocną bójkę i zniesławienie w gospodzie u Żyda <strong>Mośka</strong> (<code>#348–#350</code>, dokończenie w Partii 15).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LVII: Kradzież Pieniędzy u Żyda Mośka, Przysięga Szl. Jana Porębowskiego i Spór o Żyto (skany 351–359)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 176v–180v</code> z przełomu września i października <strong>1682 r.</strong> zamykają głośny konflikt między <strong>Marcinem i Marianną Sitarskimi</strong> a <strong>Maciejem Pałką</strong>, <strong>Józefem Rabackim</strong> oraz <strong>Bartłomiejem Grudniewicem</strong>, w którym zapadł wyrok skazujący rajcę Sitarskiego za niestawiennictwo na koszty, grzywny i <code>8 dni</code> więzienia (<code>#356</code>). Równolegle szlachetny <strong>Jan Porębowski</strong> oskarżył <strong>Mariannę Sitarską</strong> o wyjęcie pieniędzy z woreczka podczas płacenia za dwa garnce miodu w karczmie Żyda <strong>Mośka</strong> (<code>#354</code>): po zeznaniach samego Mośka oraz jego kucharki <strong>Zofii Piotrowczykówny</strong> (<code>#355</code>) Porębowski złożył przysięgę, a Sitarska z mężem publicznie zwrócili mu <code>9 złp 3 gr [6 gr?]</code> (<code>#357</code>). W tym samym czasie rozpatrywano spór szl. <strong>Stanisława Kufarskiego</strong> z <strong>Jakubem Liskiem</strong> o cenę żyta (<code>11–12 złp</code> vs <code>4,5 złp</code>, <code>#358–#359</code>) oraz pobicie <strong>Stanisława Siadzika</strong> przez <strong>Wojciecha Chudzika</strong> na jarmarku w <strong>Białej</strong> (<code>#358</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LVIII: Wielki Proces Kryminalny Żyda Xendra Przeciwko Andrzejowi Macalowi i Synowi Józefowi (skany 360–368)</h2>
          <div class="chapter-content">
            <p>Na <code>fol. 181r</code> (<code>#360</code>) rozpoczyna się największy proces kryminalny tej części księgi: niewierny Żyd <strong>Xender [Sender?]</strong> oskarżył <strong>Andrzeja Macala</strong> o nocne włamanie do komory i kradzież bogatej garderoby (żupana czarnego kamelowego, serdaka kitajkowego, jupki jedwabnej, czapki popielicy, spódnic i fartuchów kramrasowych). Kluczowym dowodem okazało się dobrowolne zeznanie (<em>confessata</em>) małoletniego syna oskarżonego, <strong>Józefa Macala</strong> (<code>#356, #360–#361</code>), który opisał, jak <strong>Mikołaj Macal</strong> wsadził go przez parkan i odbierał podawane przez okno ubrania. W kolejnych dniach Xender przedstawił zeznania czterech świadków o dawnych kradzieżach Macala (m.in. rajcy <strong>Marcina Sitarskiego</strong>, <strong>Tomasza Korzanowskiego</strong> i <strong>Wojciecha Łusy</strong>, <code>#363</code>) oraz szczegółową analizę śladów stóp i porzuconego zielonego fartucha (<code>#363–#364</code>), podczas gdy oskarżony zabiegał o patrona z <strong>Lublina</strong> (<code>#366–#368</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LIX: Połączony Sąd Radziecko-Wójtowski, Obrona Macala i Wyrok Tortur (skany 369–373)</h2>
          <div class="chapter-content">
            <p>Dnia 26 października <strong>1682 r.</strong> sprawę rozpatrzył połączony sąd radziecki i wójtowski (<em>Composito tam Consulari quam Advocatiali</em>, <code>#369</code>). Po zeznaniach kolejnych świadków — <strong>Macieja Pałki</strong> (o podkopaniu pod jego komorę), <strong>Maryny Kowalczyk</strong> i <strong>Wojciecha Dudka</strong> oraz inkwizycji <strong>Wojciecha Kogaya</strong>, kowala <strong>Jana Ryczelewskiego</strong>, <strong>Marcina Pietraszkowica</strong> ze wsi <strong>Wyżna</strong> i bakałarza kraśnickiego <strong>Wawrzyńca Szafrańskiego</strong> (<code>#371</code>) — przyprowadzony z więzienia <strong>Andrzej Macal</strong> złożył obszerną pisemną obronę, twierdząc, że zeznania syna wymuszono przez draganów i rózgi (<code>#369–#371</code>). Sąd uznał jednak poszlaki za wystarczające (<em>semi plenis probatis</em>) i skazał Macala na przesłuchanie nadzwyczajne (<em>ad extraordinarias quaestiones</em> — tortury) przez egzekutora w obecności dwóch ławników i pisarza (<code>#372–#373</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LX: Vadium Małżeńskie Plewników, Kwitacja na Podlesiu i Wyderkafy Szpitalne Jesieni 1682 r. (skany 362, 365, 373–375)</h2>
          <div class="chapter-content">
            <p>Poza procesem kryminalnym październik i początek listopada <strong>1682 r.</strong> przyniosły szereg spraw gospodarczych i porządkowych: za spasienie dwóch kop tatarki <strong>Jakubowi Rogalikowi</strong> sąd obciążył pięciu mieszczan (<strong>M. Rymarczyka</strong>, <strong>W. Dudka</strong>, <strong>Taraszka</strong>, <strong>Raganę</strong> i <strong>W. Kogaya</strong>) zwrotem łącznie <code>110 snopów</code> (<code>#362</code>), a w burzliwym małżeństwie <strong>Jakuba i Katarzyny Plewników</strong> nałożono <em>vadium</em> pokoju z zakazem pijaństwa i bicia (<code>#365</code>). Ponadto szewca <strong>Tomasza Banaszka</strong> skazano na zapieczętowanie komory z instancji Żyda <strong>Mendla</strong> (<code>#368</code>), <strong>Marcin i Krystyna Kaydukowie</strong> w asystencji opiekuna <strong>Macieja Pałki</strong> pokwitowali <strong>Tomasza Mazurka</strong> z <code>15 złp</code> spłaty sukcesyjnej na <strong>Podlesiu</strong> (<code>#373–#374</code>), a <strong>Grzegorza Polaka</strong> pozwano o zaległy czynsz wyderkafowy dla szpitala kraśnickiego (<code>#375</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXI: Spory Listopadowe 1682 r., Bójka na Weselu u Mośka i Wyrok po Torturach Andrzeja Macala (skany 376–383)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 189r–192v</code> obejmują wydarzenia listopada <strong>1682 r.</strong>: dług <strong>Stanisława Soleckiego</strong> i <strong>Wojciecha Borowskiego</strong> u Żyda <strong>Heliasza Korzennika</strong> (<code>70 złp 18 gr [?]</code>, <code>#376, #379</code>), wzajemne oskarżenia <strong>Kazimierza Waszkowskiego</strong> z ławnikiem <strong>Tomaszem Pazikiewicem</strong> (<code>#377, #379–#380</code>) oraz wyrok skazujący <strong>Stefana Strycharza</strong> za wszczęcie bójki ze szklanicą przeciw <strong>Mikołajowi Mularzowi</strong> na weselu u Żyda <strong>Mośka</strong> (<code>#380–#381</code>). Punktem kulminacyjnym tej części jest dekret połączonego sądu radzieckiego i wójtowskiego z 26 listopada 1682 r. (<code>#382–#383</code>): po odbyciu tortur <strong>Andrzej Macal</strong> wytrzymał kwestie bez przyznania się, wobec czego został uwolniony z więzienia przy poręczeniu czterech mieszczan (ławnik <strong>Jan Grzymała</strong>, <strong>Wojciech Kominkowic</strong>, <strong>Jakub Lisek</strong>, <strong>Sobestian Siadkowski</strong>), a Żyd <strong>Xender</strong> wniósł apelację do pani dożywotniej Kraśnika <strong>Doroty Zamoyskiej</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXII: Rezygnacje Grudnia 1682 r., Testament Marianny Szafrankowej i Furmani na Śląsku (skany 384–391)</h2>
          <div class="chapter-content">
            <p>Grudzień <strong>1682 r.</strong> (<code>fol. 193r–196v</code>) przyniósł ożywiony obrót ziemią: <strong>Elżbieta Kuczewiczowa</strong> sprzedała połowę niwy <em>Grzymałowskiej</em> <strong>Szymonowi Kosińskiemu</strong> za <code>50 złp</code> (<code>#384–#385</code>), <strong>Stanisław Reszka</strong> odstąpił ogród <em>Węgłowski</em> na Podlesiu rajcy <strong>Stanisławowi Grymuszce</strong> za <code>100 złp</code>, a <strong>Stanisław Kawrocki</strong> sprzedał część roli na niwie <em>Łęczyńskiej</em> <strong>Maciejowi Peonikowi</strong> za <code>36 złp</code> (<code>#386</code>). Na <code>#390</code> uwolniony niedawno <strong>Andrzej Macal</strong> sprzedał swój plac przy ulicy <strong>Lubelskiej</strong> Żydowi <strong>Berkowi Koplowiczowi</strong> za <code>60 złp</code>. Ponadto spisano testament wdowy <strong>Marianny Szafrankowej</strong> z podziałem ćwierci roli między trzech synów (<code>#388</code>) oraz wyrok w sprawie długu furmana <strong>Sobestiana Maślarczyka</strong>, który odbywał podróże handlowe do <strong>Żmigrodu</strong> i <strong>Wrocławia</strong> na Śląsku (<code>#389</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXIII: Otwarcie Roku Sądowego 1683, Egzekucja u W. Kogaya i Bójka w Bramie Murowanej (skany 392–395)</h2>
          <div class="chapter-content">
            <p>Po świątecznej limitacji (<code>#391</code>) karta <code>fol. 197r</code> (<code>#392</code>) otwiera uroczyście akta roku <strong>1683</strong> pierwszą sesją Wielkiego Sądu Gajonego w dniu 8 stycznia pod przewodnictwem wójta <strong>Walentego Janaszkowica</strong>. W pierwszych dniach stycznia rozpatrywano głośną sprawę bójki podczas egzekucji cechowej w domu garbarza <strong>Wojciecha Kogaya</strong> o dług za skóry Żyda <strong>Heliasza Korzennika</strong> (<code>#387, #393–#394</code>), zakończoną wyrokiem połączonego sądu skazującym Kogaya na grzywny i publiczne przeprosiny w cechu wobec <strong>Wojciecha Borowskiego</strong> (<code>#400</code>). Równolegle na <code>#395–#396</code> przeprowadzono pięcioosobową inkwizycję w sprawie bójki na jarmarku w Trzech Króli w <strong>Bramie Murowanej</strong> między <strong>Wojciechem Kanaszkowicem</strong> a Żydami <strong>Feliksem</strong> i <strong>Gąsiorkiem</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXIV: Proces z Opola o 110 złp po Furmanie z Tarnogrodu, Poręczenie za J. Grudniewica i Czynsze Szpitalne (skany 396–400)</h2>
          <div class="chapter-content">
            <p>W połowie stycznia <strong>1683 r.</strong> (<code>fol. 199r–201v</code>, z brakiem klatki <code>fol. 200v</code>) toczył się międzyregionalny proces mieszczanina opolskiego <strong>Macieja Dankiewica</strong> przeciwko <strong>Maciejowi Pielaszkiewiczowi</strong> z Kraśnika o dług <code>110 złp</code> po zmarłym <strong>Wojciechu Furmanie</strong> z <strong>Tarnogrodu</strong> (<code>#396–#397</code>). W związku z tym długiem uwolniono z więzienia <strong>Jana Grudniewica</strong> za zbiorową poręką sześciu obywateli kraśnickich (<strong>P. Kominkowski</strong>, <strong>S. Kawrocki</strong>, <strong>W. Kominkowic</strong>, <strong>W. Borowski</strong>, <strong>J. Młynarczyk</strong>, <strong>W. Chudzik</strong>) oraz własnoręcznym podpisem Jana, jego ojca <strong>Bartłomieja</strong> i żony <strong>Zofii</strong> (<code>#398</code>). Końcowe wpisy stycznia 1683 r. dotyczą ochrony dochodów szpitala kraśnickiego przed dłużnikami <strong>Grzegorzem Polakiem</strong> (<code>100 złp</code>) i <strong>Sobestianem Bąbem</strong> (<code>#399</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXV: Konflikty Lutowe 1683 r., Spór Szewca M. Lubonieckiego z Lublina i Rezygnacje na Zarzeczu oraz w Rynku (skany 401–409)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 202r–206r</code> z lutego <strong>1683 r.</strong> dokumentują serię spraw kryminalnych i majątkowych: obdukcję ran <strong>Krzysztofa Przyłuby</strong> oraz Żydów <strong>Sklary Józefa</strong> i <strong>Jakuba</strong> (<code>#401</code>), wzajemną inkwizycję w sprawie bójki u Żyda <strong>Muchy</strong> między <strong>Józefem Rabackim</strong> a <strong>Krzysztofem Przyłubą</strong> (<code>#402–#403</code>) oraz wielowątkowy spór o wyzwiska i pobicie na drodze do <strong>Cegielni</strong> między <strong>Jakubem Liskiem</strong> a <strong>Wojciechem Piaseckim</strong> (<code>#406–#409</code>). Odnotowano również przekreślone rezygnacje: sprzedaż ćwierci roli <em>Bielskiej</em> na <strong>Zarzeczu</strong> przez ławnika <strong>Jana Grymuzę</strong> <strong>Sobestianowi i Zuzannie Dubayom</strong> za <code>100 złp</code> (<code>#404</code>) oraz placu w Rynku Kraśnickim przy ul. <strong>Żydowskiej</strong> przez wdowę szl. <strong>Barbarę Piotrowską</strong> Żydowi <strong>Musze</strong> za <code>110 złp</code> (<code>#405</code>), a także spór lubelskiego szewca <strong>Macieja Lubonieckiego</strong> i jego żony <strong>Moniki Kościerzanki</strong> z ławnikiem <strong>Tomaszem Pazikiewicem</strong> o dziedziczny plac (<code>#408–#409</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXVI: Testament Anny Dubielowej, Protestacja Spadkobierców i Sukcesja po Archidiakonie S. Wężykowskim (skany 410–417)</h2>
          <div class="chapter-content">
            <p>W dniach 23–24 lutego <strong>1683 r.</strong> spisano w dwóch redakcjach testament wdowy <strong>Anny Dubielowej</strong> po rajcy <strong>Michale Dubielu</strong> (pierwsza z adnotacją <em>Nullitatis</em> na <code>#410</code>, druga oficjalna na <code>#411</code>). Testatorka zapisała <code>100 złp</code> dla <strong>Bractwa Różańca Świętego</strong>, chałupę z ogrodem na <strong>Zarzeczu</strong> wnuczce <strong>Katarzynie</strong>, a egzekutorem mianowała zięcia <strong>Mikołaja Mularza</strong>; mimo to już 12 marca pełnomocnik <strong>Wojciech Pużyński</strong> w imieniu <strong>Jana Łubienieckiego</strong> i <strong>Katarzyny Mularzowej</strong> oprotestował testament (<code>#415–#416</code>). W tych samych tygodniach toczył się łaciński proces ks. proboszcza <strong>Jana Rogalowskiego</strong> jako sukcesora śp. archidiakona kraśnickiego <strong>Sobestiana Wężykowskiego</strong> przeciw <strong>Grzegorzowi Sielskiemu</strong> i <strong>Dorocie</strong> (<code>#414, #416–#417</code>), a <strong>Maciej Szafranek</strong> z żoną <strong>Katarzyną</strong> sprzedali kwaterę roli na Zarzeczu <strong>Stanisławowi i Agnieszce Siadzikom</strong> za <code>36 złp</code> (<code>#412</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXVII: Spory Cechowe i Sąsiedzkie Marca 1683 r. oraz Wyrok przeciw Ks. Bakałarzowi i Tkaczowi Reszce (skany 415, 417–419, 421–423)</h2>
          <div class="chapter-content">
            <p>Połowa marca <strong>1683 r.</strong> (<code>fol. 209r–213r</code>) przyniosła wyrok skazujący <strong>Tomasza Korbanowskiego</strong> na więzienie i zwrot <code>3 złp</code> ks. bakałarzowi <strong>Wawrzyńcowi Szafrańskiemu</strong> (<code>#415</code>) oraz obdukcję ran <strong>Wojciecha Kominkowica</strong> pobitego u Żyda przez tkacza <strong>Stanisława Reszkę</strong> (<code>#418</code>), którego oskarżył też <strong>Szymon Solecki</strong> o zaginięcie <code>50 złp</code> z woreczka (<code>#419</code>). Na <code>#421–#422</code> przeprowadzono wizję szkody na gruncie <strong>Tomasza Jajczyka</strong> po puszczeniu wody gościńcowej przez <strong>Jana Smoczka</strong>, a na <code>#423</code> sąd oddalił roszczenia <strong>Wojciecha Tuszyńskiego</strong> o <code>150 złp</code> na kamienicy i <code>100 złp</code> na placu przeciw <strong>Mikołajowi Mularzowi</strong>, uznając testament jego matki za nieważny.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXVIII: Dekrety Działowe Rodzin Biernatków i Peoników oraz Spory Rolne Końca Marca 1683 r. (skany 420–425)</h2>
          <div class="chapter-content">
            <p>Ostatnie karty Partii 17 (<code>fol. 211v–214r</code>) zawierają dwa wzorcowe dekrety działowe określające zasady dziedziczenia gruntów podmiejskich. W pierwszym (<code>#420–#421</code>) sąd przyznał ćwierć roli <strong>Maciejowi Biernatkowi</strong>, zobowiązując go do spłaty siostry <strong>Jadwigi</strong> (żony <strong>Stanisława Dańka</strong>) sumą <code>30 złp</code> w dwóch ratach po <code>15 złp</code> (plus <code>4 złp</code> i krowę lub <code>18 złp</code>). W drugim (<code>#424–#425</code>) uregulowano podział ćwierci roli po zmarłym <strong>Andrzeju Peoniku</strong> między najstarszego syna z pierwszego małżeństwa <strong>Macieja Peonika</strong> a dzieci z drugiego małżeństwa (<strong>Stanisława</strong>, <strong>Wojciecha</strong> i <strong>Annę</strong>), nakazując Maciejowi spłatę braci po <code>40 złp</code>. Zapisy z 29 marca 1683 r. zamyka skazanie <strong>Jakuba Wardęgi</strong> na więzienie w sporze ze <strong>Stanisławem Kawrockim</strong> (<code>#425</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXIX: Spory Przedświąteczne Wiosny 1683 r., Komplanacja M. Macka alias Mularza i Pochodzenie Szafranków z Modliborzyc (skany 426–435)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 214v–219r</code> z przełomu marca i kwietnia <strong>1683 r.</strong> (zakończone wielkanocną <em>Limitatio Causarum</em> do 28 kwietnia, <code>#435</code>) przynoszą szereg ważnych ustaleń genealogiczno-majątkowych. Na <code>#427</code> <strong>Mikołaj Macek alias Mularz</strong> wraz z żoną <strong>Marianną</strong> zawarli w obecności sześciu rozjemców komplanację z <strong>Wojciechem Tuszyńskim</strong> na <code>30 złp</code> (skwitowaną później na <code>60 złp</code>, <code>#433</code>). Zeznania <strong>Marcina Starybrata</strong>, <strong>Kaspra Swietca</strong> i <strong>Tomasza Jajczyka</strong> ujawniły, że bracia <strong>Tomasz i Maciej Szafrankowie</strong> pochodzili z <strong>Modliborzyc</strong> (<code>#429</code>), zaś na <code>#431</code> sąd rozstrzygnął podział kwatery roli po Tomaszu Szafranku między <strong>Elżbietę Majowską</strong> a <strong>Macieja Szafranka</strong>. Odnotowano także relację <strong>Jana Koczuły</strong> z <strong>Budzynia</strong> o rodzinie Kowalików (<code>#432</code>) oraz ustąpienie przez <strong>Konwent Kraśnicki</strong> placu obciążonego sumą <code>100 złp</code> <strong>Szymonowi Soleckiemu</strong> (<code>#433</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXX: Proces Moniki Kościerzanki Przeciwko Marcinowi Sitarskiemu i Infamia Oraz Jej Kasacja (skany 436–443)</h2>
          <div class="chapter-content">
            <p>W maju i czerwcu <strong>1683 r.</strong> (<code>fol. 220r–223v</code>, z brakiem klatki <code>fol. 219v</code>) dawny rajca <strong>Marcin Sitarski</strong> (<em>Consul Antiquus</em>) dwukrotnie stanął w centrum głośnych procesów. W maju przegrał kontumacyjnie z <strong>Szymonem Soleckim</strong> spór o plac po niegd. <strong>Bełżeckim</strong> i został ogłoszony infamisem (<code>#436</code>), jednak 21 czerwca zdołał skasować wyrok z powodu braku pełnomocnictwa matki Soleckiego (<code>#442–#443</code>). Równolegle 11 czerwca przed połączonym sądem wójtowsko-ławniczo-radzieckim <strong>Monika Kościerzanka</strong> (żona szewca lubelskiego <strong>Macieja Lubowieckiego</strong>) przez pełnomocnika <strong>Wojciecha Dziewanowskiego</strong> dochodziła od Sitarskiego pieniędzy ze sprzedaży domu i placu niegd. <strong>Pawłowi Dzierżkowi</strong> za <code>100 złp</code> (<code>#437–#439</code>). Po złożeniu przysięgi przed krucyfiksem na kolanach (wpisanej na <code>#440–#441</code> z datą <code>1684 [1683?]</code>) Sitarski wypłacił jej brakujące <code>20 złp</code> i otrzymał kwitację na <code>40 złp</code>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXI: Pręgierz i Gąsior na Ratuszu za Kradzież Koła, Spadek Sówków i Areszt w Cechu Rzeźników (skany 443–449)</h2>
          <div class="chapter-content">
            <p>Lato <strong>1683 r.</strong> (<code>fol. 223v–226v</code>) przyniosło wzorcowy wyrok karny za kradzież mienia gospodarskiego: za zabranie koła wozowego <strong>Szymonowi Tokarczykowi</strong> oraz żelaz płużnych <strong>Maciejowi Bernatkowi</strong> sąd skazał recydywistę <strong>Szymona Starybrata</strong> na siedzenie pod pręgą przez cały tydzień do południa w <em>gąsiorze na Ratuszu</em>, zwrot koła i zapłatę <code>6 złp</code> Bernatkowi (<code>#444–#445</code>). W sprawie sukcesorów zmarłego <strong>Wojciecha Sówki</strong> (<strong>Pawła</strong> i <strong>Maryny</strong> pod opieką <strong>Tomasza Jajczyka</strong>) przeciwko <strong>Stanisławowi Kowalikowi</strong> okazany testament ustalił wysokość zastawu ogrodu na dokładnie <code>5 złp 12 gr</code> (<code>#443, #445–#446</code>). Z kolei w sporze Żyda <strong>Herszkowica</strong> z <strong>Wojciechem Kogayem</strong> o rzeźnika <strong>Stanisława Studzica</strong> (którego brat <strong>Andrzej</strong> wyjechał do <strong>Zamościa</strong>) sąd nałożył areszt na wolną jatkę rzeźniczą wartą <code>50 złp</code> w cechu rzeźników (<code>#446–#447</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXII: Proces o Czary w Opolu i Wyrok Śmierci na Małżonków Diaków z Apelacją do Kasztelana Borkowskiego (skany 449–450)</h2>
          <div class="chapter-content">
            <p>Na ostatnich dwóch skanach Partii 18 (<code>fol. 226v–227r</code>, 6 sierpnia <strong>1683 r.</strong>) wpisano wstrząsający dekret sądu radzieckiego i wójtowskiego miasta <strong>Opola</strong> w sprawie wytoczonej przez wdowę <strong>Elżbietę Skokowską</strong> przeciwko małżonkom <strong>Szymonowi i Zofii Diakom</strong> o zgładzenie czarami jej męża, szlachetnego <strong>Andrzeja Skokowskiego</strong> (<code>#449–#450</code>). Mimo że oskarżeni wytrzymali tortury bez przyznania się (a Zofia Diakowa przed torturami dwukrotnie pchnęła się nożem, próbując odebrać sobie życie), sąd uznał ich winę na podstawie zeznań świadków i skazał <strong>Zofię Diakową</strong> jako czarownicę na <strong>spalenie żywcem na stosie</strong>, a jej męża <strong>Szymona Diaka</strong> za współudział na <strong>ścięcie mieczem</strong> (<code>#450</code>). Skazani wnieśli apelację do przebywającego w Opolu pana dziedzicznego, kasztelana połanieckiego <strong>Stanisława Dunina Borkowskiego</strong> (ciąg dalszy w Partii 19).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXIII: Finał Procesu o Czary z Opola — Śmierć Zofii Diakowej i Przysięga Kaucjonalna Szymona Diaka (skany 451–454)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 227v–229r</code> zapisano zakończenie głośnego procesu o czary przeciw małżonkom Diakom z Opola. Kasztelan połaniecki <strong>Stanisław Dunin Borkowski</strong> (zapisany tu jako <em>Sutaniecki [Połanieckiego?]</em>) po rozpatrzeniu apelacji zatwierdził dekret sądu opolskiego, wstrzymał egzekucję na <code>20 dni</code> i odesłał obwinionych do więzienia w <strong>Kraśniku</strong> (<code>#451</code>). Gdy przed wykonaniem wyroku <strong>Zofia Diakowa</strong> zmarła w więzieniu kraśnickim, wdowa <strong>Elżbieta Skokowska</strong> odstąpiła od konwikcji jej męża <strong>Szymona Diaka</strong>. Podczas przesłuchania 17 sierpnia <strong>1683 r.</strong> Diak zeznał o zabobonnych modlitwach żony pod krucyfiksem i w kościele na śmierć <strong>Jana Skokowskiego</strong> oraz o czarach z mlekiem (<code>#452–#453</code>), po czym złożył przed krucyfiksem na kolanach przysięgę oczyszczającą i kaucjonalną (<em>de non laedendo</em>), odzyskując wolność (<code>#454</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXIV: Sprawa Małżeńska Wojciecha Nawoyskiego, Kontrakty Gruntowe i Przeskok Chronologiczny do 1684 r. (skany 455–461)</h2>
          <div class="chapter-content">
            <p>W drugiej połowie sierpnia <strong>1683 r.</strong> (<code>fol. 229v–231v</code>) sąd kraśnicki rozpatrzył areszt <strong>Macieja Psikita [Pszkiet?]</strong> na półćwierci roli Psikitowskiej na Zarzeczu przeciw <strong>Wawrzyńcowi Kiliankowi</strong> (<code>#455–#456</code>), sprzedaż ogrodu na Podzamczu przez <strong>Wojciecha Butkę</strong> na rzecz <strong>Marcina Rymarczyka</strong> za <code>15 złp</code> (<code>#458</code>) oraz targ opiekuńczy <strong>Stanisława Grymuzy</strong> i <strong>Krzysztofa Troycaka</strong> o ćwierć roli po zm. <strong>Janie Sułce</strong> za <code>70 złp</code> (<code>#459</code>). Niezwykłą wartość obyczajową ma sprawa <strong>Wojciecha Nawoyskiego</strong> ze wsi <em>Sienadowska [Strzadowska?]</em>, który po kilkunastu latach służby i niewoli powrócił i pozwał <strong>Mikołaja Kuczmańskiego</strong> oraz swoją żonę o 3-letnie nieślubne współżycie; sąd nakazał żonie powrót do pierwszego ślubnego męża (<code>#456–#457</code>). Od <code>fol. 232r</code> (<code>#460</code>) księga przeskakuje do sesji letnich <strong>1684 r.</strong> (spory o szkody w zbożu, niezagrodzenie zagrody i podkupienie wieprza przez <strong>Michała Pietrowskiego</strong>, <code>#460–#461</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXV: Taksacja Roli Zdebiowskiej, Sesje Wiosenne 1684 r. i Proces o Bezprawne Represalia w Chmielowie (skany 462–472)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 233r–238r</code> dokumentują wiosenne posiedzenia sądu z <strong>1684 r.</strong> (m.in. taksację ćwierci roli <em>Zdebiowskiej</em> na Zarzeczu na <code>80 złp</code>, w tym <code>50 złp</code> wyderkaufu dla <strong>Bractwa Różańca Świętego</strong>, <code>#462–#463</code>; wielkanocną limitację sądów z 14 IV 1684 r. i dług <code>42 złp</code> za woły, <code>#465</code>). Kulminacją prawniczą partii jest obszerny wyrok sądu złożonego radziecko-wójtowsko-ławniczego z 15 marca <strong>1684 r.</strong> w sprawie <strong>Grzegorza Gurskiego [Surskiego?]</strong> i <strong>Jana Pękaja [Pekaya?]</strong> przeciw rajcy <strong>Maciejowi Pilaszkowicowi</strong> (<code>#466–#472</code>). Sąd uwolnił Pilaszkowica od roszczeń poręczycieli, potępił <strong>Macieja/Jana Zdankowica</strong> oraz urząd chmielowski za bezprawne represalia i zakucie mieszczanina kraśnickiego w łańcuch, przywołując zasadę <em>Actor debet sequi forum Rei</em> oraz autorytet <strong>Justusa Lipsiusa</strong> (<em>Centuria IV, Observatio 9 i 16</em>), i zastrzegł protestację miasta Kraśnika do <strong>Trybunału Koronnego</strong> (<code>#470–#472</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXVI: Spory Rzemieślnicze i Konflikt Burmistrza Macieja Pilaszkowica z Rajcą Stanisławem Nawrockim (skany 472–475)</h2>
          <div class="chapter-content">
            <p>Końcowe karty Partii 19 (<code>fol. 238r–239v</code>, 15 marca <strong>1684 r.</strong>) ukazują z jednej strony spór mularza kraśnickiego <strong>Mikołaja Mauckrowicza [Manckrowicza?]</strong> z <strong>Janem Cieślą</strong> o <code>9 złp</code> długu przejętego rzekomo u mularza <strong>Wojciecha Antoniego Krakowczyka</strong> z <strong>Modliborzyc</strong> (<code>#472–#473</code>), z drugiej zaś ostry konflikt wewnątrz elity władzy Kraśnika. Burmistrz <strong>Maciej Pilaszkowic</strong> pozwał dawnego rajcę <strong>Stanisława Nawrockiego</strong> i innych rękojemców <strong>Jana Grudniewicza</strong> (<code>#473–#474</code>), a następnie oskarżył Nawrockiego o zniewagi i pomówienie o rozbiórkę domu. W odpowiedzi Nawrocki zarzucił burmistrzowi oskarżenie go o rzekome kosztowanie miasta na <code>1200 złp</code> i nazwanie go zdrajcą (<code>#475</code>). Na dole ostatniego skanu wpisano początek asekuracji ławnika <strong>Jana Grymuzy</strong> dla Żyda <strong>Herszka Wigdora</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXVII: Regulacja Spływu Wody na Przedmieściu Piasek i Rzemieślnicze Spory Marca 1684 r. (skany 476–485)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 240r–244v</code> z 17–20 marca <strong>1684 r.</strong> przynoszą szczegółowy obraz sąsiedzkiej gospodarki wodnej i rzemiosła. Po oględzinach pól <strong>Jakuba i Wojciecha Wardęgów</strong> oraz <strong>Tomasza Jajczyka</strong> (<code>#476</code>) i oddaleniu skargi Jajczyka (<code>#480–#481</code>) siedmioosobowa deputacja urzędowa z podwojcim <strong>Pawłem Konkowskim</strong> i wójtami przedmiejskimi wyznaczyła na przedmieściu <strong>Piasek</strong> dokładnie <strong>9 wspólnych miedzów</strong> (<em>meatus aquae</em>) od gruntów Jajczyka i <strong>Bartłomieja Rodzonka</strong> po grunty <strong>Łazarzyńskiego</strong> i <strong>Wawrzyńskiego</strong> pod karą <code>10 grzywien toties quoties</code> za tamowanie wody (<code>#482–#483</code>). Równolegle sąd rozstrzygnął spór towarzysza szewskiego <strong>Błażeja Stachowicza</strong> z szewcem <strong>Wojciechem Nogajem</strong> o pobicie i myto zarobne (<code>#477</code>), sprawę <strong>Maryny Grotowej</strong> z zięciem szewcem <strong>Sebastianem Koreckim</strong> o bawełnicę, spódnicę i skrzynię po zmarłej córce (<code>#478</code>) oraz proces <strong>Stanisława Pochwaty [Pochwały?]</strong> z <strong>Jakubem Lisem</strong> o <code>15 złp</code> za konia (<code>#477, #484–#486</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXVIII: Eskalacja Konfliktu Pilaszkowica z Nawrockim — Świadkowie Żydowscy, Wizja Domu i Szewcy Kraśniccy (skany 478–487, 491–492)</h2>
          <div class="chapter-content">
            <p>Spór burmistrza <strong>Macieja Pilaszkowica</strong> z dawnym rajcą <strong>Stanisławem Nawrockim</strong> zdominował księgę wiosną i latem <strong>1684 r.</strong> Żydowscy obywatele kraśniccy <strong>Felix Juda</strong> i <strong>Icyk [Ileyzyk?]</strong> zeznali pod przysięgą składaną w bóżnicy, że słyszeli pod domem Pilaszkowica wzajemne oskarżenia o zabranie miejskich <code>1200 złp</code> oraz rozebranie domu (<code>#478–#479</code>), co potwierdził pod przysięgą <strong>Tomasz Jajczyk</strong> (<code>#479–#480</code>). Wizja urzędowa w domu Pilaszkowica (z udziałem żydowskich lokatorów <strong>Moszkowicza</strong> i <strong>Herszka</strong>) ujawniła wbudowane drzewo sosnowe i dębowe oraz sporną szafę (<code>#481–#482</code>). Z kolei szewcy <strong>Wojciech Kominkowic</strong>, <strong>Wojciech Nogaj</strong> i <strong>Tomasz Koczanowski</strong> oraz rajca <strong>Jan Barankowic</strong> zeznali 22 marca i 28 lipca o wynoszeniu drzewa, tarcic i gontów z domu Nawrockiego, arendzie jego ogrodu na Podlesiu oraz sprzedaży stodoły <strong>Walentemu Błotnickiemu</strong> za <code>5 złp 15 gr</code> (<code>#486–#487, #497</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXIX: Sesje Lipcowe 1684 r. — Sprawa Żyda Ablika, Dział Łąki Sadzików i Wyrok o Jabłonkę (skany 488–498)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 246r–251r</code> (5–28 lipca <strong>1684 r.</strong>) dokumentują m.in. spór <strong>Niewiernego Ablika [Andrzeja Abla]</strong> Żyda z <strong>Marcinem Sitarskim</strong> o <code>40 złp</code> dla szl. <strong>Piotra Poniatowskiego</strong>, zakończony przysięgą cielesną Sitarskiego i apelacją Żyda na marginesie (<code>#489–#490</code>), a także wielowątkowy proces działowy sióstr <strong>Katarzyny Pławnikowej</strong> i <strong>Agnieszki Łyskowej [Łyszkowej?]</strong> przeciw bratu <strong>Grzegorzowi Sadzikowi [Siadzikowi?]</strong> o łąkę ojczystą wykupioną z długów po nieboszczyku <strong>Wawrzyńcu Sadziku</strong> (<code>#492–#494</code>). Odnotowano także szereg drobnych dekretów i dylacji: <strong>Macieja Rzepki [Kępki?]</strong> z <strong>Wawrzyńcem Dudkiem</strong> o <code>6 złp</code> podatków z roli (<code>#494</code>), wygraną <strong>Tomasza Jajczyka</strong> z <strong>Janem Smoczkiem</strong> o przywłaszczenie <code>3 łokci</code> gruntu w ogrodzie z jabłonką (<code>#495, #498</code>) oraz kontumację zbiegłego <strong>Jana Tkaczyka</strong> skazanego na <code>12 grzywien</code> i więzienie (<code>#497</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXX: Procesy Przełomu Lipca i Sierpnia 1684 r. oraz Kondemnata Rękojemców Grudniewicza (skany 496–500)</h2>
          <div class="chapter-content">
            <p>Na ostatnich kartach Partii 20 (<code>fol. 250r–252r</code>, 21 VII – 7 VIII <strong>1684 r.</strong>) burmistrz <strong>Maciej Pilaszkowic</strong> uzyskał kondemnatę na nieobecnych rękojemców <strong>Jana Grudniewicza</strong>, z wyraźnym wyłączeniem obecnego przed sądem podwojcigo <strong>Pawła Konkowskiego</strong> (<code>#499</code>). Równolegle toczył się przewlekły spór <strong>Marcina Sitarskiego</strong> z <strong>Wojciechem Dziewanowskim [Dzierżanowskim?]</strong> (odroczony z powodu ciężkiej choroby żony pozwanego, <code>#496, #499–#500</code>) oraz kolejne odsłony konfliktu <strong>Nawrockiego</strong> z <strong>Pilaszkowicem</strong> (oblata pisma na <code>#491</code>, wzmianka o Trybunale Lubelskim na <code>#492</code>, zniesienie kontumacji i wyznaczenie terminu zawitego na <code>#499–#500</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXI: Wyrok na Rękojemców Jana Grudniewicza, Cedula Przysięgi Sitarskiego i Wielka Komplanacja Pilaszkowica z Nawrockim (skany 501–510, 514, 522)</h2>
          <div class="chapter-content">
            <p>Sierpień <strong>1684 r.</strong> (<code>fol. 252v–257v</code>) przyniósł rozstrzygnięcie dwóch najgłośniejszych procesów cywilno-publicznych w mieście. Dnia 9 sierpnia sąd nakazał solidarnym rękojemcom zbiegłego za sfałszowanie cyrografu <strong>Jana Grudniewicza</strong> — w tym <strong>Stanisławowi Nawrockiemu</strong>, młynarzowi miejskiemu <strong>Wojciechowi Boszkowicowi [Roszkowicowi?]</strong> i <strong>Wojciechowi Kominkowicowi</strong> — spłacić dług <strong>Maciejowi Pilaszkowicowi</strong> z prawem regresu do dóbr Jana i <strong>Bartłomieja Grudniewiczów</strong> (<code>#502–#503</code>), co po czterech pozwach woźnego <strong>Jana Dębnickiego</strong> (<code>#506–#507, #510, #515</code>) doprowadziło 22 września do przysądzenia rękojemcom intromisji w dom i pola Grudniewiczów (<code>#522</code>). Równolegle 11 sierpnia <strong>Marcin Sitarski</strong> złożył przed krucyfiksem przysięgę przeciw <strong>Ablikowi Żydowi</strong> o <code>40 złp</code> wójta urzędowskiego <strong>Piotra Poniatowskiego</strong> (<code>#505</code>, z wszytą oryginalną cedulą brudnopisu roty na <code>k. 259</code>, <code>#514</code>), a 21 sierpnia zawarto formalną komplanację między <strong>Stanisławem Nawrockim</strong> a burmistrzem <strong>Maciejem Pilaszkowicem</strong> (wypłata <code>30 złp + 5 złp</code> dla Nawrockiego, umorzenie zarzutu o <code>1200 złp</code> pod vadium <code>50 grzywien</code>, <code>#509</code>), choć jej wykonanie wywołało już 27 września kolejną protestację Nawrockiego (<code>#525</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXII: Obdukcje Ran, Kradzieże Zboża i Wielki Zatarg Sąsiedzki Bartoszków ze Świetkową (skany 506, 508, 511–513, 516–520)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 255r–262v</code> dokumentują wyjątkowe nasilenie sporów obyczajowych i przemocy sąsiedzkiej późnym latem <strong>1684 r.</strong> Odnotowano m.in. ciężkie pobicie <strong>Mikołaja Rączkowica</strong> przez <strong>Marcina Sitarskiego</strong> (<code>#506</code>), kradzież snopów żyta przez <strong>Szymona Chmielarczyka</strong> ukaranego kuną z zawieszeniem snopków nad głową (<code>#508</code>), zeznania <strong>Jana Tokarza</strong> o czeladzi żołnierskiej z <strong>Bielusem</strong> zabierającej zboże (<code>#512–#513</code>) oraz pobicie <strong>Jana Kłopotka</strong> przez <strong>Macieja Peonika</strong> (<code>#516–#517, #520</code>). Najobszerniejszą serię obdukcji i zeznań (<strong>Zofia Młynarzonka</strong>, <strong>Wojciech Łysko</strong>, młynarka grzebienna, <strong>Katarzyna Szadzikówna</strong>) wywołała krwawa bójka na grobli młyńskiej między <strong>Dorotą i Wojciechem Bartoszkami</strong> a wdową <strong>Świetkową</strong>, <strong>Kasprowną</strong> i <strong>Stanisławem Babiarczykiem</strong>, zakończona 15 września wyrokiem aresztu i dwóch niedziel więzienia na skarbnicy (<code>#511–#513, #515, #518–#520</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXIII: Śledztwo w Sprawie Podpalenia Młyna Grzebiennego i Kondemnata na Marcina Sitarskiego (skany 515, 517–519)</h2>
          <div class="chapter-content">
            <p>We wrześniu <strong>1684 r.</strong> sąd kraśnicki przeprowadził pilną inkwizycję w sprawie nocnego podpalenia <strong>młyna grzebiennego</strong>: świadek <strong>Wojciech Rzepka</strong> zeznał pod przysięgą na krucyfiks, jak wraz z chłopcem wdowy <strong>Konopacikowej</strong> dostrzegł ogień na rogu komory i zdołał go ugasić przed rozprzestrzenieniem się pożaru (<code>#519</code>). W tych samych dniach dawny rajca <strong>Marcin Sitarski</strong> poniósł dotkliwą porażkę kontumacyjną w sporze z mieszczaninem żydowskim <strong>Fersikiem Koplem</strong> o <code>15 złp</code>, <code>5 łokci</code> falandryszu i pół łyżki srebrnej — wobec trzykrotnego niestawiennictwa sąd zasądził zwrot długu, <code>20 grzywien</code> na miasto, <code>6 grzywien</code> na szpital oraz zagroził banicją i osadzeniem w więzieniu na skarbnicy (<code>#515, #517–#518</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXIV: Protestacja o Gwałt w Bóżnicy Kraśnickiej oraz Sprawa Bójki z Woźnym Miejskim Janem Dębnickim (skany 521–525)</h2>
          <div class="chapter-content">
            <p>Ostatnie karty Partii 21 (<code>fol. 263r–265r</code>, 20–27 IX <strong>1684 r.</strong>) przynoszą dramatyczną protestację gminy żydowskiej w Kraśniku przeciwko <strong>Pochwacie [Pochwatce?]</strong>, <strong>Piotrowi</strong> i <strong>Kebeszy [Kebedzynie?]</strong> z pomocnikami o nocne wtargnięcie do szkoły/bóżnicy, rozbicie wielkiej świecy, trzech lichtarzy i zabranie obrusa oraz przedmiotów kultu (<code>#521</code>). Tego samego dnia odnotowano skargę przeciw Żydom <strong>Majerowi i Stomie [Słomie?]</strong> o szarpanie pod kościołem (<code>#521</code>), a 22 września sąd wydał surowy wyrok w sprawie pobicia i znieważenia woźnego miejskiego <strong>Jana Dębnickiego</strong> przez <strong>Magierowskiego</strong> i jego córkę (zeznania <strong>Stanisława Sołeckiego</strong>, <strong>Stanisława Nawrockiego</strong>, <strong>Karola Malisza</strong> i <strong>Felixa Judy</strong>): Magierowski został skazany na <code>20 grzywien</code> i <code>2 niedziele</code> więzienia oraz przeprosiny w asyście <strong>6 mężów</strong>, a jego córka na <code>5 grzywien</code> i więzienie na skarbnicy (<code>#523–#524</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXV: Akta Października 1684 r., Dyspozycja Spadkowa Katarzyny Zdebikowej i Kodykologiczny Przeskok do Roku 1662 (skany 526–530)</h2>
          <div class="chapter-content">
            <p>Początek Partii 22 (<code>fol. 265v–267v</code>) zamyka jesienne wpisy <strong>1684 r.</strong>: obdukcje wzajemnych ran <strong>Stanisława Pochwaty</strong> i <strong>Adama Foxa</strong> z udziałem <strong>Stanisława Rożeńskiego</strong> (<code>#526–#527</code>), spór <strong>Wojciecha Dziewanowskiego</strong> z <strong>Błażejem i Marianną Kobieszowskimi</strong> o kontusz wartości <code>30 złp</code> zatrzymany przed sześciu laty w Lublinie (<code>#527–#528</code>) oraz wpisaną na <code>fol. 267r–267v</code> dyspozycję spadkową z 21 kwietnia <strong>1684 r.</strong>, w której chora <strong>Katarzyna Zdebikowa</strong> przekazała synowi <strong>Tomaszowi Zdebikowi</strong> ćwierć roli obciążoną <code>50 złp</code> wyderkaufu dla <strong>Bractwa Różańca Świętego</strong>, dzieląc wartość gruntu na <code>6</code> części między siebie i dzieci (<strong>Tomasza</strong>, <strong>Katarzynę Chudzikową</strong>, <strong>Annę</strong>, <strong>Jana</strong> i <strong>Szymona</strong>, <code>#529–#530</code>). Bezpośrednio po tej karcie księga cofa się o 22 lata wstecz — karty <code>fol. 268r–277v</code> (<code>#531–#549</code>) to zwarta, zachowana składka z okresu styczeń–marzec <strong>1662 r.</strong></p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXVI: Wielka Elekcja Władz Miejskich i Cechów Kraśnika z 10 Stycznia 1662 r. (skan 531)</h2>
          <div class="chapter-content">
            <p>Karta <code>fol. 268r</code> (<code>#531</code>) zawiera kompletny protokół uroczystej elekcji magistratu i starszyzny cechowej z 10 stycznia <strong>1662 r.</strong> odbytej w domu wójta <strong>Wojciecha Janaszkowica</strong> z ramienia wojewody sandomierskiego <strong>Jana Zamoyskiego</strong> i tenutariusza <strong>Bartłomieja Sarmułtowskiego</strong>. Na rajców rezydentów powołano <strong>Wojciecha Szafrankowica</strong>, <strong>Walentego Thazkę [Tharzkę?]</strong>, <strong>Błażeja Kołodziejczyka</strong> i <strong>Marcina Sitarskiego</strong> (który objął burmistrzostwo wraz z <strong>Janem Reikiettem [Reichetem?]</strong>). Skład ławy utworzyli: <strong>Marcin Starzyński</strong>, <strong>Stanisław Szczurkowic</strong>, <strong>Jan Chudzikowic</strong>, <strong>Grzegorz Fox</strong> (także asesor trybunalski w Zamościu i egzaktor dochodów miejskich), <strong>Stanisław Cichoń</strong> i <strong>Stanisław Nawrocki</strong>. Odnotowano ponadto pięciu cechmistrzów (kuśnierzy <strong>W. Thazkę</strong>, szewców <strong>B. Kołodziejczyka</strong>, krawców <strong>Lentę [Pentę?]</strong>, kowali <strong>B. Dąbrowskiego</strong>, tkaczy <strong>S. Balusika [Batusika]</strong>) oraz egzaktorów publicznych (<strong>W. Zarębka</strong> i <strong>Ł. Baczana</strong>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXVII: Pobicie Sług Miejskich przez Żydów przy Poborze Podatków i Spory Sąsiedzkie 1662 r. (skany 532–544, 548–549)</h2>
          <div class="chapter-content">
            <p>Akta ze stycznia–marca <strong>1662 r.</strong> rzucają jaskrawe światło na trudności skarbowe i porządkowe w Kraśniku tuż po wojnach połowy XVII w. Dnia 1 lutego burmistrz <strong>Marcin Sitarski</strong> oprotestował pobicie trzech sług miejskich (<strong>Stanisława Jastrzębskiego</strong>, <strong>Łukasza Rzepki</strong> i <strong>Jakuba Łokcia</strong>) przez <strong>Icka Łobodę</strong> i <strong>Dawida Rzeźnika</strong> podczas egzekucji podatków prowadzonej przez <strong>Grzegorza Foxa</strong> (<code>#534–#535</code>), a 15 marca zeznawali świadkowie (<strong>Maciej Konieca</strong> i <strong>Jan Zacharski</strong>) w sprawie podobnego zajścia u <strong>Żyda Lejby</strong> (<code>#549</code>). W tym samym okresie rajca <strong>Maciej Tharzka</strong> i prepozyt szpitala św. Ducha ks. <strong>Grzegorz Cichoprawic</strong> egzekwowali wyderkaufy szpitalne od <strong>Stanisława Ćwieczki</strong> (<code>#532, #534</code>), rajcowie <strong>Tharzka i Wojciech Kurzowic</strong> uzyskali intromisję trybunalską z Zamościa w dobra <strong>Pawła Kozyckiego</strong> na ul. Lubelskiej na <code>55 złp</code> (<code>#538, #540, #543–#544</code>), a <strong>Wojciech Szafrankowic</strong> procesował się z wdową <strong>Maryną Kwaszowicą</strong> o <code>61 złp</code> długu na niwce <em>Foxowskiej</em> (<code>#540–#543</code>). Na <code>fol. 272v–273r</code> wpisano także obdukcję pobitego w karczmie u Żydówki w <strong>Budzyniu</strong> poddanego <strong>Stanisława Bańki</strong>, z cytacją <em>Speculum Saxonum</em> (<code>#539–#540</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXVIII: Sprawa Zaginionej 5-letniej Maryny Szynglówny, Sprzedaż Domu na ul. Kościelnej i Powrót do Roku 1683 (skany 545–550)</h2>
          <div class="chapter-content">
            <p>Jednym z najbardziej poruszających wpisów składki z <strong>1662 r.</strong> jest proces z 3 marca wytoczony przez ciotkę <strong>Zofię Orłową [Ortową?]</strong> i jej opiekuna <strong>Pawła Jurka</strong> przeciwko <strong>Szymonowi Szynglowi</strong> o zaginięcie 5-letniej sieroty <strong>Maryny Szynglówny</strong> i przejęcie majątku po jej zmarłych rodzicach <strong>Stanisławie i Elżbiecie Szynglach</strong>; sąd nakazał pozwanemu poszukiwać dziecka i przywozić atestacje z odwiedzonych wsi i miast oraz zdać rachunek z dóbr sierocych (<code>#545–#546</code>). Dnia 13 marca <strong>Andrzej i Anna Miedziankowie</strong> sprzedali szl. <strong>Grzegorzowi i Marice Onaszkowicom</strong> dom na ulicy Kościelnej za <code>130 złp</code> (<code>#546–#547</code>). Na ostatnim skanie partii (<code>fol. 278r</code>, <code>#550</code>) księga opuszcza składkę z 1662 r. i powraca do roku <strong>1683</strong> (areszt <strong>Wojciecha Chudzika</strong> i jego żony <strong>Katarzyny Zdebikówny</strong> na ćwierci roli Zdebiowskiej przeciw <strong>Tomaszowi Zdebikowi</strong>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXIX: Wielki Proces Stanisława Nawrockiego z Jakubem Wardęgą przed Sądem Złożonym i Apelacja do Pani Dziedziczki (skany 551–563)</h2>
          <div class="chapter-content">
            <p>Partia 23 (<code>fol. 278v–290v</code>, rok <strong>1683</strong>) otwiera się kwitacją <strong>Katarzyny Kiliankowej</strong> (żony <strong>Wawrzyńca</strong>, z opiekunem <strong>Stanisławem Kafarskim</strong>) dla <strong>Grzegorza Łazika [Łozika?]</strong> i przyrodniej siostry <strong>Agnieszki</strong> z <code>25 złp</code> spadku po matce <strong>Zuzannie</strong> primo voto <strong>Czichietkowej [?]</strong>, secundo voto <strong>Stanisławowej Magierowskiej</strong> (<code>#551–#552</code>). Od 5 do 12 maja toczył się rozbudowany proces dawnego rajcy <strong>Stanisława Nawrockiego</strong> przeciwko <strong>Jakubowi Wardędze</strong> o <code>14 złp</code> ze składek publicznych, bezprawne zajęcie bydła oraz zbiegostwo do <strong>Dzierzkowic</strong> (<code>#552–#555, #559–#563</code>). W dniu 12 maja przed szerokim sądem złożonym z udziałem wójtów przedmiejskich (<strong>Krzysztofa Troycaka</strong>, <strong>Pawła Macieja</strong> i <strong>Macieja Lisa</strong>), dziesiętników i starszych pospólstwa skasowano dawny kompromis spisany pod nieobecność wójta <strong>Jana Młodowskiego</strong> (przebywającego we <strong>Gdańsku</strong>), zasądzono od pozwanego <code>26 złp</code> za świnię, <code>15 złp</code> za konia, <code>70 złp</code> i <code>30 złp</code> oraz <code>14 grzywien</code> kary, na co <strong>Wardęga</strong> założył apelację do dziedziczki <strong>Doroty Zamoyskiej</strong> i podstarościego.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XC: Bunt Młodszych Braci Cechu Kuśnierskiego, Spory Spadkowe i Zeznanie o Zarazie „po Kozakach” (skany 556–558, 563–568)</h2>
          <div class="chapter-content">
            <p>Wpis z 7 maja <strong>1683 r.</strong> utrwalił protestację młodszych braci cechu kuśnierskiego (<strong>Bartłomieja Gnidmowicza [Gnidmiewicza?]</strong>, <strong>Wojciecha Raty [Rafy?]</strong>, <strong>Jana Gnidmowicza</strong> i <strong>Stanisława Lęskowica [Łęskowica?]</strong>) przeciwko cechmistrzowi <strong>Tomaszowi Paszkowicowi</strong> o zadłużenie cechu na kilkaset złotych (<code>#556</code>). Obok toczyły się spory majątkowe: <strong>Stanisława Sadzika</strong> z przyrodnim bratem <strong>Andrzejem Jasiewiczem</strong> o spadek po <strong>Jakubie Sadziku</strong> (<code>#556–#558</code>), <strong>Katarzyny Darszyny [Darzyny?]</strong> z <strong>Wawrzyńcem Piotrowskim</strong> o rolę po zm. <strong>Grzegorzu Sułce</strong> oraz przysięga <strong>Jana Jasiewicza</strong> w sporze z <strong>Szymonem Grząską [Grzązką?]</strong> (<code>#558</code>). Dnia 12 maja ustanowiono kuratorów (prokonsula <strong>Stanisława Grymuzę</strong> i wójta przedmiejskiego <strong>Krzysztofa Troycaka</strong>) dla dóbr nieobecnego <strong>Jana Kulki</strong> na Piasku przeciwko <strong>Szafarzowi [Mensatorowi]</strong> z Urzędowa (<code>#563</code>). Z kolei w procesie <strong>Maryny Smokówny [Kowalikówny]</strong> przeciwko <strong>Andrzejowi Kowalikowi</strong> z Urzędowa leciwa wdowa <strong>Zuzanna Kowalikowa</strong> złożyła przejmujące zeznanie sięgające czasów wielkiej zarazy „po Kozakach”, co pozwoliło sądowi oddalić roszczenie wskutek 40-letniego przedawnienia (<code>#565–#567</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XCI: Oblata Dokumentów Marcina Rymarczyka Spalonych w Pożarze Miasta Kraśnika (skany 569–573)</h2>
          <div class="chapter-content">
            <p>Bezcenne świadectwo dziejów miasta przynosi wpis z 19 maja <strong>1683 r.</strong> (<code>#569–#573</code>), w którym przedmieszczanin <strong>Marcin Rymarczyk</strong> oblatował trzy dawniejsze transakcje z lat <strong>1675</strong> i <strong>1681</strong>, ponieważ jego oryginalne ekstrakty spłonęły podczas wielkiego pożaru całego miasta (<em>cum tempore incendi totius Civitatis igne sunt consumptae</em>). Pierwszy akt z 8 listopada <strong>1675 r.</strong> dokumentuje kupno półćwierci na <strong>Zarzeczu</strong> od <strong>Jana i Anny Wiatrków</strong> za <code>25 złp</code> oraz <code>3</code> zagonów od <strong>Wawrzyńca Myszaka</strong> za <code>7 złp</code> (w sąsiedztwie ról <strong>Tomasza Grudnika [Grudniewica?]</strong> i <strong>Zajączkowskiej</strong>). Drugi zapis z 26 lutego <strong>1681 r.</strong> dotyczy nabycia ogrodu na <strong>Podzamczu</strong> (przy drodze ku Zamczysku, łące <strong>Piotra Kępki</strong> i ogrodzie <strong>Marcina Stadnickiego</strong>) od wdowy <strong>Agnieszki Karbeckiej [Harbeckiej?]</strong> po <strong>Walentym Karbeckim</strong> za <code>20 złp</code> (<code>9 + 11 złp</code>), a trzeci z 3 marca <strong>1681 r.</strong> zawiera kwitację <strong>Wojciecha Butki</strong> na <code>15 złp</code>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XCII: Spory o Długi Konwentu, Wyrok Przeciw Sitarskiemu i Protestacja Burmistrza Pilaszkowica (skany 564, 567–569, 574–575)</h2>
          <div class="chapter-content">
            <p>Wśród spraw majątkowych maja i listopada <strong>1683 r.</strong> odnotowano proces <strong>Moniki Kościerzanki</strong> (żony szewca lubelskiego <strong>Macieja Lubowieckiego</strong>, z patronem <strong>Wojciechem Dziewanowskim</strong>) przeciwko <strong>Marcinowi Sitarskiemu</strong> o <code>80 złp</code> ze <code>100 złp</code> z kontraktu po <strong>Pawle Dzierżku</strong> z 26 VII <strong>1657 r.</strong> (<code>#564–#565</code>), zasądzenie <code>4 złp</code> dla <strong>Jakuba Młynarczyka</strong> od <strong>Wawrzyńca Kilianka</strong> (<code>#567–#568</code>), pozew zakrystiana konwentu kraśnickiego ks. <strong>Wojciecha Zataszowicza [Tafiszowicza?]</strong> przeciw <strong>Wojciechowi i Katarzynie Chyłkom</strong> o <code>16 złp</code> po zm. <strong>Grzegorzu Główce</strong> (<code>#568</code>) oraz kontumację <strong>Sitarskiego</strong> wobec <strong>Szymona Soleckiego</strong> o plac po wuju <strong>Andrzeju Bełżeckim</strong> (<code>#569</code>). Na ostatnich dwóch kartach partii (19 listopada <strong>1683 r.</strong>, <code>#574–#575</code>) burmistrz <strong>Maciej Pilaszkowic</strong> oprotestował <strong>Marcina i Mariannę Sitarskich</strong> za odmowę płacenia składki publicznej i znieważenie egzekucji urzędowej, a <strong>Bractwo Różańca Świętego</strong> pozwało wdowę po <strong>Pawle Jurku</strong>, obecnie żonę <strong>Wojciecha Taraska [Puraszka?]</strong>, o wyderkauf od <code>20 złp</code> na Piasku.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XCIII: Egzekucje Wyderkafów Konwentu, Reces Moniki Kościerzanki i Zajęcie Mieszkania Koczanowskich (skany 576–590)</h2>
          <div class="chapter-content">
            <p>Końcowa partia Jednostki 21 (<code>fol. 291r–305v</code> oraz metryka końcowa, skany <code>#576–#606</code>) domyka księgę aktami z listopada–grudnia <strong>1683 r.</strong>, stycznia i listopada <strong>1684 r.</strong> oraz maja <strong>1685 r.</strong> W listopadzie i grudniu <strong>1683 r.</strong> promotorowie <strong>Bractwa Różańca Świętego</strong> dochodzili zaległych czynszów wyderkafowych od <strong>Anny Foxowej</strong> (wdowy po rajcy <strong>Grzegorzu Foxie</strong>) i ławnika <strong>Grzegorza Gutskiego</strong> (<code>#577–#578</code>), a ks. <strong>Józef Chmarzyński</strong> (KRL) wyegzekwował od braci <strong>Jakuba i Wojciecha Wardęgów</strong> czynsz od <code>50 złp</code> po ojcu <strong>Andrzeju</strong>, oblatując wcześniejszy dekret z 15 III <strong>1682 r.</strong> uzyskany przez organistę <strong>Jana Chrzczowskiego</strong> (<code>#579–#584</code>). Dnia 4 grudnia sąd nakazał opieczętowanie mieszkania szewca <strong>Tomasza i Anny Koczanowskich</strong> na rzecz Żyda <strong>Wigdora Herszkowica</strong> (<code>#578, #589–#590</code>). Z kolei 16–17 grudnia zapadł ostateczny wyrok w długim procesie <strong>Moniki Kościerzanki</strong> (żony szewca lubelskiego <strong>Macieja Lubowieckiego</strong>) przeciw <strong>Marcinowi Sitarskiemu</strong>: sąd uwolnił pozwanego od roszczeń o <code>60 złp</code> i nakazał powódce zwrot <code>20 złp</code> oraz <code>20 złp</code> kosztów, po czym Lubowieccy złożyli dobrowolny reces od apelacji do dziedziczki <strong>Doroty Zamoyskiej</strong> (<code>#584–#590</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XCIV: Kradzież Płotów Szpitalnych i Skazanie Kuśnierza Stanisława Cestkowica za Gwałt w Domu Wójta (skany 591–595)</h2>
          <div class="chapter-content">
            <p>Wpisy z 22–23 grudnia <strong>1683 r.</strong> przynoszą barwny obraz dyscypliny miejskiej przed świętami Bożego Narodzenia. Najpierw prefekt szpitala św. Ducha <strong>Aleksander</strong> oprotestował kuśnierza <strong>Stanisława Cestkowica [Czestkowica?]</strong> o rozbieranie płotów szpitalnych, co potwierdził pod przysięgą kowal <strong>Jan Ryczewczyk [Rycerzczyk?]</strong> (<code>#591–#592</code>). Już następnego dnia, 23 grudnia, instygator wraz z delatorem Żydem <strong>Markiem Chają</strong> oskarżyli tegoż <strong>Stanisława Cestkowica</strong> i jego matkę o pijacką napaść na dom Chai oraz ściganie pobitego Żyda aż do mieszkania samego wójta kraśnickiego i próbę uderzenia go w obecności urzędu. Sąd uznał to za zuchwałe pogwałcenie przywileju domu wójtowskiego i skazał Cestkowica na <strong>100 plag</strong> (po 25 przez 4 niedziele w więzieniu o chlebie i wodzie) oraz roczny zakaz picia gorzałki, a jego matkę na <code>2 grzywny</code> kary (<code>#593–#595</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XCV: Zabójstwo 15-letniego Czeladnika Jakuba Gruszki i Wyrok Śmierci na Jakuba Łysa (skany 595–601)</h2>
          <div class="chapter-content">
            <p>Rok <strong>1684</strong> otwierają spór <strong>Macieja Pełki</strong> z <strong>Marcinem Rymarczykiem</strong> o <code>20 złp</code> dla sieroty <strong>Katarzyny Rymarczykówny</strong> (<code>#595–#596</code>) oraz manifestacja gotowości do przysięgi młynarzy z <strong>Wyżnicy</strong> (<strong>Macieja</strong>, <strong>Maryny</strong> i <strong>Wojciecha Włoszków</strong>) przed podstarościm <strong>Stanisławem Bielickim</strong> (<code>#597</code>). Najbardziej wstrząsającym aktem końcówki księgi jest sprawa kryminalna z 3 listopada <strong>1684 r.</strong> (<code>#598–#601</code>): przedmieszczanka <strong>Maryna Szotkowa</strong> (z mężem <strong>Wojciechem Szotkiem</strong> i krewnym <strong>Augustynem Ćwiką</strong>) oskarżyła <strong>Jakuba Łysa</strong> o okrutne skatowanie siekierą, obuchem i kijem jej 15-letniego syna <strong>Jakuba Gruszki</strong> oddanego mu na służbę. Powtórna obdukcja podwojskiego <strong>Pawła Słomkowskiego</strong>, ławnika <strong>Sebastiana Balusika [Batusiowica?]</strong> oraz dwóch cyrulików wykazała śmiertelną ranę głowy i złamanie krzyża; piątego dnia chłopiec zmarł. Sąd wójtowsko-ławniczy wraz z radą uznał Łysa za zabójcę i odesłał sprawę do aprobaty <strong>Jaśnie Wielmożnego Państwa</strong>, po której nadejściu wydał ostateczny wyrok <strong>ścięcia mieczem</strong> oraz zasądził matce zabitego zaległą 5-letnią zasługę (<code>#600–#601</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XCVI: Epilog Księgi z 1685 r. — Finał Procesu Nawrockiego z Wardęgą i Zakończenie Jednostki 21 (skany 602–606)</h2>
          <div class="chapter-content">
            <p>Ostatnia składka rękopisu (<code>fol. 304r–305v</code>, maj <strong>1685 r.</strong>, skany <code>#602–#605</code>) dokumentuje wznowienie i ostateczne rozstrzygnięcie wieloletniego sporu między dawnym rajcą <strong>Stanisławem Nawrockim</strong> a <strong>Jakubem Wardęgą</strong> przed sądem złożonym z 12 V <strong>1685 r.</strong> Na podstawie zeznań egzaktora <strong>Dudkowica</strong>, wójtów przedmiejskich (<strong>Krzysztofa Troycaka</strong>, <strong>Pawła Macieja</strong> i <strong>Matyjasza</strong>) oraz rajców (<strong>Macieja Pilaszkowica</strong> i <strong>Pawła Słomkowskiego</strong>) sąd oczyścił Nawrockiego z zarzutu zaboru koni (wskazując na rekwizycję dokonaną przez żołnierzy Ordynata), skasował dawny kompromis i zasądził zwrot <code>26 złp</code> za świnię, <code>15 złp</code> za konia oraz <code>70 złp</code> za konie. Wolumin zamyka karta metryki końcowej mikrofilmu nr <strong>110402</strong> z 4 XI <strong>1959 r.</strong> (<code>#606</code>), kończąc pełne opracowanie <strong>100% Jednostki 21 (606 / 606 skanów)</strong>.</p>
          </div>
        </article>'''

analytics_html = '''        <article class="analytic-card">
          <h2 class="card-title">📑 1. Kodykologia: Brulion (fol. 1r–8v) i Czystopis (fol. 9r–11r) w Jednym Tomie (skany #5–#25)</h2>
          <div class="card-content">
            <p>Porównanie skanów <code>#5–#10</code> ze skanami <code>#21–#25</code> dowodzi, że pierwsze 8 kart woluminu stanowiło roboczy brulion protokołów z IX–X 1671 r., przepisany następnie na czysto od <code>fol. 9r</code>. W czystopisie skorygowano omyłkę roczną <code>1670 → 1671</code> (<code>#5</code> vs <code>#21</code>) oraz zaktualizowano dług <strong>Grzegorza Foxa</strong> z <code>30 złp</code> na <code>60/65 złp</code> (<code>#9</code> vs <code>#24</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">👞 2. Handel Skórami na Jarmarku w Urzędowie i Cech Szewski (skany #6–#8, #10–#12, #22–#23, #25)</h2>
          <div class="card-content">
            <p>Zeznania świadków w sporze <strong>Stanisława Partyki</strong> z <strong>Wojciechem Nogajem</strong> odsłaniają realia jarmarków w Urzędowie w Poniedziałek Przewodni: wspólne stoiska szewców kraśnickich i opolskich pod ratuszem oraz procedurę oczyszczenia z zarzutu kradzieży wraz z publicznymi przeprosinami przy 6 świadkach w Zarzeczu.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">💍 3. Zastawy Rzemieślnicze i Taksa Srebra Próby 9 (skany #8, #14, #20, #23)</h2>
          <div class="card-content">
            <p>Akta z września–października 1671 r. ukazują funkcjonowanie kredytu zastawnego w Kraśniku: ślusarz <strong>Andrzej Pieniążek</strong> zastawił pierścień i narzędzia u Żyda <strong>Wygdora</strong> na <code>14 złp</code> (<code>#8, #23</code>), a na sesji z 2 X 1671 r. złotnicy i sąd dokonali urzędowej taksy srebra guzikowego próby <code>9</code> (<code>3 łuty po 50 gr</code>) z zastawu <strong>Jana Pieniążka</strong> (<code>#14</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🩹 4. Obdukcje Sądowe i Konflikty Elit Miejskich Jesienią 1671 r. (skany #12, #15–#19)</h2>
          <div class="card-content">
            <p>Aż sześć obdukcji ran w ciągu jednego miesiąca (IX–X 1671 r.) dokumentuje napięcia w mieście: pobicie brzemiennej <strong>Marianny Nawrockiej</strong> przez ławnika <strong>Macieja Bielaszkowica</strong> (<code>#16</code>), napaść na ławnika <strong>Wojciecha Kurewica [?]</strong> i jego furmana (<code>#15</code>), a także udział wójta <strong>Ubalda Janaszkowicza</strong> i burmistrza <strong>Michała Dubielowica</strong> w rozstrzyganiu sporów (<code>#16, #18</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏰 5. Więzienie Miejskie „Baba” i Zamkowa Wieża Karna (skany #26, #38, #43)</h2>
          <div class="card-content">
            <p>Akta z jesieni 1671 r. precyzyjnie rozróżniają miejsca odbywania kar pozbawienia wolności: wieżę zwaną <em>Baba</em> (<code>#26, #38</code> — dla dłużników i awanturników, takich jak <strong>Adam Łeżyk</strong> czy <strong>Tomasz Łążkowic</strong>), klatkę miejską (<code>#26</code>) oraz dwutygodniową wieżę na zamku kraśnickim (<code>#43</code> — dla ławnika <strong>Macieja Bielaszkowica alias Ratusznego</strong>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏠 6. Topografia Ul. Kościelnej i Podlesia w Kontrakcie Dubielowica (skany #32–#33)</h2>
          <div class="card-content">
            <p>Wpis z 9 X 1671 r. (<code>#32</code>) utrwala lokalizację domu burmistrza <strong>Michała Dubielowica</strong> przy ulicy Kościelnej (między placami <strong>Grabowskiego</strong> i <strong>Stosarowskiego [?]</strong>), sprzedanego rajcy <strong>Szymonowi Wiązkowicowi</strong> za <code>160 złp</code> wraz z ogrodem na Podlesiu należącym uprzednio do malarza <strong>Jana Soleckiego</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📜 7. Testament Wawrzyńca Młynarczyka i Protestacja Przeciw Jasiewiczowi (skany #39, #45–#46, #49–#50)</h2>
          <div class="card-content">
            <p>Testament z 6 XI 1671 r. (<code>#39</code>) ukazuje procedurę spisywania ostatniej woli przez dwóch ławników u łoża chorego przedmieszczanina oraz późniejszy konflikt spadkowy między wdową <strong>Agnieszką Jasiewiczową</strong> a rodzeństwem zmarłego (<strong>Anną Skoraczową</strong> i <strong>Jakubem Młynarczykiem</strong>), zakończony ukaraniem <strong>Sebastiana Jasiewicza</strong> grzywną <code>3 grzywien</code> za podważanie ważności aktu.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🦊 8. Kredyt Kuśnierski: Żyd Andrzej Abel vs Tomasz Łążkowic (skany #47–#50)</h2>
          <div class="card-content">
            <p>Proces o <code>136 złp</code> (z rozliczeniem raty <code>53 złp 20 gr</code>) i zeznania kuśnierzy <strong>Stanisława Żurkowca</strong> oraz <strong>Jana Barankowica</strong> dokumentują hurtowe transakcje skórami na jarmarku św. Franciszka między chrześcijańskimi rzemieślnikami a kupcem żydowskim <strong>Andrzejem Ablem [Ablikiem]</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🧙‍♀️ 9. Proces o Czary i Pomówienie o Odbieranie Mleka Krowom (skany #66–#67, #73)</h2>
          <div class="card-content">
            <p>Sprawa <strong>Bartosza Kłopota</strong> przeciw wdowie <strong>Marynie Balasionie [Balaowej]</strong> z 1672 r. ilustruje racjonalne podejście sądu miejskiego do oskarżeń o czary: wobec braku dowodów na czarowanie krów sąd oczyścił pomówioną kobietę przysięgą, a oszczerczynię skazał na posługę w Szpitalu św. Ducha, wieżę i karę pieniężną.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🍺 10. Gospodarka Piwowarska i Słodownie Kraśnickie w 1672 r. (skany #71–#72)</h2>
          <div class="card-content">
            <p>Zeznania w procesie <strong>Walentego Sitarskiego</strong> z Żydem <strong>Dawidem Muszą</strong> o <code>24</code> beczki piwa (po <code>4 złp</code> za beczkę) odsłaniają współpracę chrześcijańskich słodowników i piwowarów (<strong>Wawrzyniec Zając</strong>, <strong>Jędrzej Piwowar</strong>) z kupcami żydowskimi z Kraśnika i ze Stróży (<strong>Izaak</strong>), jak również ówczesne standardy jakości trunku.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 11. Rekordowe Vadium 100 Grzywien i Egzekucja Wobec Rajcy Foxa (skany #53, #68, #70)</h2>
          <div class="card-content">
            <p>Aby powstrzymać eskalację konfliktu między <strong>Stanisławem Nawrockim</strong> a ławnikiem <strong>Matyjaszem Bielaszkowicem alias Ratusznym</strong>, sąd nałożył <code>30 grzywien</code> kary na rzecz kościoła i szpitala oraz niezwykle wysokie <em>vadium</em> <code>100 grzywien</code> (<code>#53</code>). Z kolei długi bractwa różańcowego były egzekwowane bez wyjątku nawet wobec urzędujących rajców — jak w przypadku intromisji w dobra <strong>Grzegorza Foxa</strong> (<code>#68, #70</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚔️ 12. Przemoc na Drogach i Ochrona Poddanych z Krężnicy (skan #74)</h2>
          <div class="card-content">
            <p>Obdukcja z 18 VII 1672 r. dokumentuje rolę sądu miejskiego jako forum rejestracji przestępstw popełnianych na okolicznej ludności wiejskiej: trzej chłopi z Krężnicy (<strong>Jakub Kutka</strong>, <strong>Błażej Wierzbicki</strong>, <strong>Stefan Latoszek</strong>) pobici i obrabowani przez sługi szlacheckie <strong>Żabickiego</strong> i <strong>Łojowskiego [?]</strong> obdukowali rany przed wójtem <strong>Ubaldem Janaszkowicem</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 13. Wyrok Śmierci za Podpalenie — Ścięcie i Spalenie na Stosie (skany #81–#83)</h2>
          <div class="card-content">
            <p>Proces <strong>Krzysztofa Sado</strong> przeciw <strong>Agnieszce Łazenkowskiej</strong> z 1672 r. stanowi rzadki, kompletny zapis miejskiego procesu gardłowego: od oskarżenia w sądzie wójtowskim, przez konfirmację Sądu Komisarskiego Księcia, przesłuchanie przedegzekucyjne na Koronie (<em>confessata</em>) o udziale <strong>Jana Balaja</strong>, po relację ławników o ścięciu i spaleniu ciała na stosie.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🪖 14. Paraliż Sądów Miejskich przez Przemarsze Wojskowe (skan #79)</h2>
          <div class="card-content">
            <p>Krótka klauzula łacińska na <code>fol. 38r</code> (<em>Causae et Actiones Vacabantur ob quotidianas incommodas a militibus</em>) dokumentuje bezpośredni wpływ niestabilności militarnej Rzeczypospolitej w 1672 r. (przedednie wojny z Turcją) na funkcjonowanie kraśnickiego wymiaru sprawiedliwości.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚔️ 15. Bójka Szablą i Obuchem w Izbie Pani Wójtowej (skany #84–#88, #92)</h2>
          <div class="card-content">
            <p>Dziesięć zeznań świadków (m.in. rajcy <strong>Mikołaja Dubińskiego</strong> i służebnic wójtowej) w sporze między <strong>Baltazarem i Wojciechem Szafankowicami</strong>, organistą <strong>Janem Strzelewskim</strong> a <strong>Grudniami</strong> stanowi barwny obraz obyczajowości mieszczańskiej, ukazując wnętrze domu wójtowskiego, rolę sług i rodzaje broni używanej w zwadach sąsiedzkich.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕍 16. Przysięga Mojżeszowa i Wspólne Gaszenie Pożaru przez Żydów i Chrześcijan (skany #91, #96, #99–#100)</h2>
          <div class="card-content">
            <p>W sprawie o pożar z komina Bartosza zeznawali wspólnie mieszczanie chrześcijańscy oraz Żydzi <strong>Marek Chaja</strong> i <strong>Moszek Skolnik</strong> (składający przysięgę <em>sub lege Mosaica</em>), potwierdzając solidarne ratowanie sąsiedzkiego domu z udziałem ławnika <strong>Błażeja Kołodziejczyka</strong>. Ponadto na <code>#100</code> odnotowano transgraniczny spór kredytowy Żyda <strong>Lejzora</strong> z mieszczaninem janowskim na <code>90 złp</code>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 4 (skany #76–#100, fol. 36v–48v)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>100 / 606</code> skanów jednostki), <code>367</code> unikalnych profili genealogicznych (<code>783</code> wzmianki), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne w nawiasach kwadratowych (m.in. <em>Sascewicz [Sascewic?]</em>, <em>Karczczyk [Kaszczyk?]</em>, <em>Sado [Szado / Sadowski?]</em>, <em>Łazenkowska [Łazękowska?]</em>, <em>Pacanowski [Zacanowski?]</em>, <em>Cukielka [Kukielka?]</em>, <em>Ładnorek [Ładniak?]</em>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚔️ 17. Zbrojny Najazd Chorągwi Starosty Wolbromskiego na Kraśnik (25 VI 1673, skany #108–#109, #114)</h2>
          <div class="card-content">
            <p>Protokół z 25 VI 1673 r. utrwalił rzucenie o ziemię uniwersału hetmańskiego przez namiestnika <strong>Dobroskiego</strong>, wybicie wrót bramy miejskiej i porąbanie mieszczan (z burmistrzem <strong>W. Zydkowiczem</strong> na czele) oraz Żydów (<strong>J. Horowicza</strong> i <strong>A. Nechy</strong>). Echem najazdu jest też proces <strong>Tomasza Kochańskiego</strong> przeciw młynarzowi <strong>W. Łazińskiemu</strong> o otwarcie furtki przy młynie (<code>#114</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 18. Prawo Karne w Praktyce: Tortury, Pręgierz i Ułaskawienia w 1673 r. (skany #111–#118, #125)</h2>
          <div class="card-content">
            <p>Wyroki z czerwca i lipca 1673 r. pokazują pełne spektrum miejskiej represji karnej: wyrok na tortury i <code>30 plag</code> pod pręgierzem dla <strong>Jana Grudzieńka</strong> (z banicją paserki <strong>Zofii Janowej</strong>), <code>50 plag</code> dla <strong>Piotra Muszki</strong> oraz zamianę kary szubienicy na <code>60 plag</code> i publiczną pokutę w kościele dla <strong>Wawrzyńca Głuszka</strong> z Rzeczycy za poręczeniem dwóch gromad wiejskich.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 19. Bunt Podatkowy na Targu Przeciw Akcyzie (skany #119–#121)</h2>
          <div class="card-content">
            <p>Konflikt między rajcą <strong>Stanisławem Nawrockim</strong> a Żydem <strong>Szymonem Joskiem</strong> arendarzem blinowskim z lipca 1673 r. ukazuje mechanizm zbiorowego oporu podatkowego chłopów na targu kraśnickim, ucieczkę poborcy do kościoła przed tłumem oraz wzajemne obdukcje i zeznania kilkunastu świadków z sąsiednich wsi.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌾 20. Gospodarka Wojenna: Pożyczka 600 złp i Taksa Płac Żniwnych 1673 r. (skany #110, #124)</h2>
          <div class="card-content">
            <p>Dwa <em>Lauda Communia</em> z 1673 r. dokumentują zarząd kryzysowy miasta: zaciągnięcie <code>600 złp</code> pożyczki u proboszcza kraśnickiego na podymne i wyprawę wojenną (<code>#110</code>) oraz urzędową regulację stawek dniówkowych w żniwa (<code>10 gr</code> / <code>8 gr</code> za sierp, <code>9 gr</code> za kosę pod karą <code>20 grzywien</code>, <code>#124</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 5 (skany #101–#125, fol. 49r–61r)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>125 / 606</code> skanów jednostki), <code>489</code> unikalnych profili genealogicznych (<code>1003</code> wzmianki), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne w nawiasach kwadratowych (m.in. <em>Wielicki [Winiączek?]</em>, <em>Zdeb [Zdebik?]</em>, <em>Sasiolski [Jasielski?]</em>, <em>Oraśkowicowa [Orzechowicowa?]</em>, <em>Dzięcioł [Dziurdzel?]</em>, <em>Chrzelewski [Chrzanowski?]</em>, <em>Karemowski [Karczewski?]</em>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🩺 21. Śledztwo Demograficzno-Medyczne ze Stróży: Ospa i Mamki (skany #129–#130, #132)</h2>
          <div class="card-content">
            <p>Zeznania sześciu świadków ze Stróży (m.in. ławników <strong>Filipa Adama</strong> i <strong>Wojciecha Kępki</strong>) dokumentują XVII-wieczną praktykę oddawania dzieci na wykarmienie mamkom (<strong>Pawełkowa</strong>) oraz śmierć niemowląt wskutek epidemii <em>ospicy i bolączki</em> (ospy), a także osobne świadectwo o zgonie położnicy <strong>Jajczykowej</strong> (<code>#132</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🐎 22. Echa Trwogi Tatarskiej i Ochrona Dóbr w Kraśniku (skany #138–#140)</h2>
          <div class="card-content">
            <p>Proces <strong>Tomasza Starybracika</strong> przeciw <strong>Stanisławowi Magierowskiemu</strong> o krowę zaginioną podczas <em>trwogi od Tatarów blisko przeszłej</em> potwierdza bezpośrednie zagrożenie najazdami tatarskimi na Lubelszczyznę w pierwszych latach 70. XVII w., kiedy to mieszkańcy masowo wyganiali bydło w bezpieczniejsze miejsca.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🐟 23. Kłusownictwo Włokiem Klasztornym i Prawo Rzeczypospolitej (skany #145–#146)</h2>
          <div class="card-content">
            <p>Sprawa <strong>Konwentu Kraśnickiego</strong> przeciw <strong>Jakubowi Liskowi</strong> ujawnia wartość gospodarczą wielkich sieci rybackich (<em>włok klasztorny</em>) i stawów w rejonie Kraśnika i Budzynia, a zarazem powtarzające się pojawianie w przestępstwach grupy związanej z <strong>Balajem</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 24. Gąsior Dworski, Wieża „Baba” i Samorząd Gromadzki Budzynia (skany #131, #134–#135, #150)</h2>
          <div class="card-content">
            <p>Wyroki z tej partii pokazują lokalny system karny: tydzień w kraśnickiej wieży <em>Baba</em> za zniesławienie (<code>#131</code>) oraz groźbę osadzenia w dworskim <em>gąsiorze</em> i łańcuchu w niedzielę w przypadku złamania ugody gruntowej Pyzika i Kępki (<code>#135</code>). Skan <code>#150</code> poświadcza również urząd wójta gromadzkiego <strong>Pawła Madeya</strong> z Budzynia i Piasków.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 6 (skany #126–#150, fol. 61v–73v)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>150 / 606</code> skanów jednostki, w tym dublet mikrofilmu na skanie <code>#133</code> = <code>fol. 64v bis</code>), <code>561</code> unikalnych profili genealogicznych (<code>1139</code> wzmianek), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Pyszczyk [Pyszczik?]</em>, <em>Rybielowa [Rybel?]</em>, <em>Łyżczka [Łyżwa?]</em>, <em>Oleżak [Olejnik?]</em>, <em>Onysz [Onysa?]</em>, <em>Tomaszewski [Zomarowski?]</em>, <em>Pomoracki [Somoracki?]</em>, <em>Pietrak [Piotrak?]</em>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 25. Wielki Pożar Kraśnika 1678 r. i Fundusz Pogorzelców (skany #171–#172)</h2>
          <div class="card-content">
            <p>Proces instygatora i pospólstwa miasta przeciw <strong>Dorocie Bambinie</strong> i <strong>Wojciechowi Dziwanowskiemu</strong> z sierpnia 1678 r. dokumentuje wielki pożar miasta oraz bezprecedensowe rozstrzygnięcie: mimo przysięgi o niewinności z gruntów pozwanych zasądzono <code>200 złp</code> na ratowanie pogorzelców z mocy deklaracji dziedzica (kasztelana halickiego).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏛️ 26. Elekcja 1679 r. i Pięć Cechów Rzemieślniczych Kraśnika (skany #174–#175)</h2>
          <div class="card-content">
            <p>Spis elekcyjny z 1679 r. ujawnia strukturę cechową miasta Kraśnika z pięcioma cechmistrzami (<em>Archimagistri</em>): kuśnierzy, szewców, krawców, kowali i tkaczy, obsadzonymi przez czołowych rajców i ławników (<strong>T. Paichowic</strong>, <strong>M. Sitarski</strong>, <strong>P. Chmarowic</strong>, <strong>G. Fox</strong>, <strong>S. Balusik</strong>), a także pełne teksty przysiąg radzieckiej, ławniczej i mieszczańskiej.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚗️ 27. Przemysł Gorzałczany i Słodowniczy: P. Ogonek vs M. Chaja i W. Zając vs M. Koplik (skany #155, #169–#170)</h2>
          <div class="card-content">
            <p>Kontrakt sprzedaży słodowni z ogrodem Żydowi <strong>Moszkowi Koplikowi</strong> za <code>200 złp</code> (<code>#155</code>) oraz proces kotlarza <strong>Piotra Ogonka</strong> przeciw Żydowi <strong>Markowi Chai</strong> o zniszczoną banię gorzałczaną (<code>90 złp</code>) i dzierżawę słodowni (<code>70 złp</code>, <code>#169–#170</code>) odsłaniają skalę inwestycji żydowskich i chrześcijańskich w produkcję alkoholu w Kraśniku.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 28. Tumult Antyżydowski 1675 r. i Ochrona Prawna Żydów w Sądzie Miejskim (skany #157, #162–#163, #165)</h2>
          <div class="card-content">
            <p>Sąd miejski konsekwentnie ścigał przemoc wobec mieszkańców żydowskich: za pobicie Żyda <strong>Abrama</strong> we młynie skazano <strong>Panka</strong> na klęczenie w drewnianej klatce na bramie miejskiej (<code>#157</code>), a protestacja <strong>Eliasza Korzennika</strong> i obdukcja ran po tumulcie z 13 I 1675 r. (<code>#162–#163</code>) potwierdzają dostęp Żydów do miejskich ksiąg i obdukcji urzędowych.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 7 (skany #151–#175, fol. 74r–86v)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>175 / 606</code> skanów jednostki), <code>630</code> unikalnych profili genealogicznych (<code>1294</code> wzmianki), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Marczewski [Mardszarczewski?]</em>, <em>Trycek [Irycek?]</em>, <em>Zięba [Szyba?]</em>, <em>Garwoszyk [Garwosz?]</em>, <em>Gonska [Gąskowa?]</em>, <em>Chmielowski [Chmielowicz?]</em>, <em>Duryc [Duraj?]</em>, <em>Tkaik [Tkaczyk?]</em>, <em>Bambina [Bąkowa?]</em>, <em>Chmarowic [Gmarowicz?]</em>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 29. Kontrola Rynku i Miara Miejska: Fałszywy Korzec na Targu (skan #180)</h2>
          <div class="card-content">
            <p>Wyrok skazujący <strong>Macieja Skrzypka</strong> i jego żonę na tydzień więzienia, <code>12 grzywien</code> kary i <code>12 gr</code> dla sług miejskich za posługiwanie się <em>fałszywym korcem</em> na targu oraz opór z kamieniem w ręku ukazuje rygorystyczną ochronę rzetelności miar i wag oraz autorytetu sług miejskich w Kraśniku w 1679 r.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🛡️ 30. Przyjęcia do Prawa Miejskiego (Ius Civile) i Roty Przysiąg Cechowych (skany #176–#177)</h2>
          <div class="card-content">
            <p>Wpisy z wiosny 1679 r. zachowały kompletną rotę przysięgi <strong>Starszych Cechów</strong> (zakaz partactwa i zmów cenowych), rotę <strong>Sług Miejskich</strong> oraz imienne zaprzysiężenia pięciu nowych obywateli (<strong>S. Sobiecki</strong>, <strong>W. Kostka</strong>, <strong>Sz. Cwieka</strong>, <strong>S. Kwiatkowski</strong>, <strong>M. Mikowski</strong>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🐎 31. Szabrownictwo Podczas Trwogi Tatarskiej i Oblata Trybunalska (skany #187, #191–#194)</h2>
          <div class="card-content">
            <p>Zeznania <strong>Jakuba Wolskiego</strong> i <strong>Wojciecha Butki</strong> w procesie Żyda <strong>Mośka Koplika</strong> odtwarzają realia panicznej ucieczki przed najazdem tatarskim i rabunku pozostawionego mienia (garców gorzałczanych, żyta i kół). Z kolei skan <code>#187</code> dokumentuje wpisanie do ksiąg miejskich oblaty dekretu komisarskiego <strong>Stanisława Koniecpolskiego</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌾 32. Spory Polowe o 45 Snopów Żyta i Chłosta 30 Plag (skany #196–#200)</h2>
          <div class="card-content">
            <p>Proces <strong>Andrzeja Panka</strong> z <strong>Tomaszem Jaszkiem</strong> z listopada 1678 r. ilustruje rolę parobków jako kluczowych świadków w sporach o nocne zbiory z sąsiednich zagonów (<code>45 snopów żyta</code> i owsa), natomiast na <code>#199</code> odnotowano wymierzenie kary <code>30 plag</code> za kradzież sukni mimo zaprzeczania obwinionego.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 8 (skany #176–#200, fol. 87r–98v)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>200 / 606</code> skanów jednostki, w tym dublet mikrofilmu na skanie <code>#189</code> = <code>fol. 93r bis</code>), <code>679</code> unikalnych profili genealogicznych (<code>1420</code> wzmianek), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Cwieka [Ćwieka?]</em>, <em>Mikowski [Mikorski?]</em>, <em>Lorkowic [Borkowic?]</em>, <em>Waliszczyńska [Waliszewska?]</em>, <em>Pabianowska [Babiarzowa?]</em>, <em>Hubka [Subka?]</em>, <em>Szypska [Szyszka?]</em>, <em>Słabek [Stabek?]</em>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⛪ 33. Zbezczeszczenie Cmentarza Farnego (Violatio Coemeterii) i Wyrok na W. Kudrelika (skany #207–#208, #214–#217)</h2>
          <div class="card-content">
            <p>Proces o napaść z gołą szablą na <strong>Szymona Klekowica</strong> w bramie cmentarza kościoła farnego ukazuje rygorystyczną ochronę miru kościelnego: obok obdukcji ran i zeznań ławnika <strong>Sobestiana Babińskiego</strong>, sąd wymierzył <strong>Wojciechowi Kudrelikowi</strong> karę <code>2 niedziel</code> wieży pańskiej, <code>6 grzywien wosku</code> dla zakrystii, <code>10 grzywien</code> dla poszkodowanego oraz koszty balwierza.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏥 34. Szpital Farny i Ochrona Kobiet przed Przemocą Domową: Sprawa Doroty Pąskowskiej (skany #208–#209)</h2>
          <div class="card-content">
            <p>Delegowani ławnicy <strong>Sobestian Polusiewicz</strong> i <strong>Stanisław Grymuszka</strong> przeprowadzili w szpitalu kościoła farnego szczegółową obdukcję <strong>Doroty Pąskowskiej</strong> skatowanej przez męża Pawła (rany głowy, podbite oko, ślady kopania podkówkami), co poświadcza funkcjonowanie szpitala parafialnego jako miejsca schronienia dla ofiar przemocy.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📜 35. Suplika Rodzinna i Inwentarz Chłopsko-Mieszczański (skany #210–#211) oraz Transakcja na Podlesiu (600 złp, #220–#221)</h2>
          <div class="card-content">
            <p>Odwrotnie zmikrofilmowana karta <code>fol. 104v/104r</code> zawiera bezcenny wykaz cen i majątku ruchomego (wóz okowany <code>30 złp</code>, koń <code>60 złp</code>, krowa <code>15 złp</code>, sukmana biała, kożuch, pług z żelazami), natomiast na <code>#220–#221</code> wójt <strong>Wojciech Janaszkowic</strong> sprzedał grunt na Podlesiu <strong>Grzegorzowi Guckiemu</strong> za <code>600 złp</code>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🐟 36. Handel Dalekosiężny i Transport na Jarmark w Turobinie: Kradzież Śledzi (skany #224–#225)</h2>
          <div class="card-content">
            <p>Protestacja lubelskiego kupca <strong>Marka Chaimowicza</strong> przeciw furmanowi <strong>Niewierowskiemu</strong> z udziałem świadka <strong>Andrzeja Pączka</strong> z <strong>Olbięcina</strong> dokumentuje szlak handlowy Lublin–Kraśnik–Turobin, procedurę urzędowej wizji uszkodzonej beczki śledzi oraz współpracę furmanów wiejskich z kupcami żydowskimi.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 9 (skany #201–#225, fol. 99r–111v)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>225 / 606</code> skanów jednostki; odnotowano brak klatki <code>fol. 100r</code> w mikrofilmie oraz odwrotne zmikrofilmowanie karty <code>fol. 104v/104r</code> na <code>#210–#211</code>), <code>762</code> unikalnych profili genealogicznych (<code>1547</code> wzmianek), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Płazowa [Płaszkowa?]</em>, <em>Łątkowski [Rzątkowski?]</em>, <em>Łazowic [Łazowicki?]</em>, <em>Wąsowicz [Wąsiewicz?]</em>, <em>Siopel [Sopel?]</em>, <em>Klekowic [Klekocki?]</em>, <em>Szadzik [Kładzik?]</em>, <em>Rynek [Dynek?]</em>, <em>Kiełbaska [Kucharek?]</em>, <em>Bzurkowski [Bzurowski?]</em>, <em>Gucki [Łucki?]</em>, <em>Starzyńska [Strasyńska?]</em>, <em>Sadzioszek [Sadzioski?]</em>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕍 37. Procedura Przysięgi w Bóżnicy i Tumult A. Malickiego (skany #231–#235)</h2>
          <div class="card-content">
            <p>Akta z kwietnia 1679 r. szczegółowo opisują delegowanie dwóch ławników przysięgłych (<strong>S. Polusiewicza</strong> i <strong>S. Grymuszki</strong>) do kraśnickiej bóżnicy dla odebrania przysięgi od Żyda <strong>Moszka</strong> w obecności <strong>Szkolnika</strong>, przerwanie ceremonii przez tumult szlachetnego <strong>Andrzeja Malickiego</strong> oraz finalną ugodę i kwitację starszych synagogi.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏠 38. Topografia Nieruchomości: Chałupa za Bramą Lubelską naprzeciw Szpitala św. Ducha (skan #229)</h2>
          <div class="card-content">
            <p>Kontrakt sprzedaży chałupy przez <strong>Piotra Bzurka alias Kołodzieja</strong> i żonę <strong>Annę</strong> Żydowi <strong>Markowi Chai</strong> za <code>150 złp</code> precyzyjnie lokalizuje zabudowę przedmiejską <em>za Bramą Lubelską nad gościńcem lubelskim przeciwko szpitalowi kościoła św. Ducha</em> oraz poświadcza stały czynsz <code>15 złp</code> na rzecz tego szpitala.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌳 39. Migracja Rodzinna Izbica–Kraśnik w Zeznaniach J. Kuśnierza i D. Kowalowej (skany #242–#244)</h2>
          <div class="card-content">
            <p>Unikatowe trzykartkowe zeznania w sprawie spadku wdowy <strong>Maryny Borzkowskiej</strong> rekonstruują powiązania rodzinne między <strong>Izbicą</strong> a <strong>Kraśnikiem</strong> (<strong>Jan Furman</strong>, <strong>Róża primo voto Rybakowa</strong>, <strong>Stanisław Kowal</strong> z żoną <strong>Dorotą</strong> oraz <strong>Maryna Cieszkowiczowa</strong>) wraz z obrotem sum <code>50 złp</code> i <code>60 złp</code>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🐴 40. Sieć Jarmarczna Kraśnik–Turobin–Osiek i Kradzież Koni z Wyżnicy (skany #246–#248)</h2>
          <div class="card-content">
            <p>Proces <strong>Walentego Dąbickiego</strong> z <strong>Wyżnicy</strong> przeciw <strong>Reginie Maśkowskiej</strong> z <strong>Turobina</strong> (odesłany do sądu turobińskiego) oraz zeznanie kramarza <strong>Szymona Dąbrowskiego</strong> z <strong>Osieka</strong> z jarmarku na św. Stanisława dokumentują ponadlokalny zasięg handlu jarmarcznego w Kraśniku w 1679 r.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 10 (skany #226–#250, fol. 112r–123v)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>250 / 606</code> skanów jednostki; w tym dwie wklejone mniejsze karty <code>fol. 112r–112v</code> na <code>#226–#227</code> i <code>fol. 118r–118v</code> na <code>#239–#240</code> oraz dublet mikrofilmu na <code>#234</code> = <code>fol. 115v bis</code>), <code>813</code> unikalnych profili genealogicznych (<code>1661</code> wzmianek), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Kołodziej [Kołodziejski?]</em>, <em>Sokołowski [Sokołowic?]</em>, <em>Duzik [Duzia?]</em>, <em>Szubka [Szubek?]</em>, <em>Chomątowska [Chmielowska?]</em>, <em>Kobyłecki [Kobyłkowski?]</em>, <em>Bączykowa [Bączkiewiczowa?]</em>, <em>Paluchówna [Paluszkówna?]</em>, <em>Kachorowski [Kaczorowski?]</em>, <em>Dzierzbowa [Dzierżkowa?]</em>, <em>Borzkowska [Borkowska?]</em>, <em>Dąbicki [Dubicki?]</em>, <em>Gąsiorowski [Gąsior?]</em>, <em>Stryjowski [Strzyżowski?]</em>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⛪ 41. Gospodarka Bractwa Różańcowego: Wyderkafy na Nieruchomościach Żydowskich i Rynkowych (skany #255–#256, #262, #267–#269)</h2>
          <div class="card-content">
            <p>Trzy niezależne wpisy ukazują rolę <strong>Bractwa Różańcowego</strong> przy kościele farnym jako kluczowego wierzyciela hipotecznego: przy sprzedaży domu przez <strong>W. Kofranowica</strong> Żydowi <strong>Heliaszowi Korzennikowi</strong> oraz słodowni przez <strong>P. Ogonka</strong> Żydowi <strong>Markowi Chai</strong> nabywcy żydowscy przejmowali obowiązek płacenia rocznego czynszu wyderkafowego (<code>3 złp 15 gr</code>), a <strong>Walenty Dubiel</strong> został zobowiązany do spłaty prowizji od <code>100 złp</code> na placu w rynku.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🪓 42. Konflikt Braterski i Surowa Ochrona Domu: Najście Jakuba Wardęgi z Siekierą (skany #264, #270)</h2>
          <div class="card-content">
            <p>Sprawa <strong>Wojciecha Wardęgi</strong> przeciwko rodzonemu bratu <strong>Jakubowi</strong> za najście na dom z siekierą ukazuje wysoką wartość zeznań sąsiedzkich kobiet (<strong>D. Jacikowa</strong>, <strong>J. Jędrzejowska</strong>, <strong>Z. Mazurkowa</strong>) oraz surowość wyroku za naruszenie miru domowego (więzienie w wieży, <code>10 grzywien</code> dla sądu i <code>30 grzywien</code> odszkodowania dla brata).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">👶 43. Ochrona Dzieci w Sądownictwie Miejskim: Wyrok na Józefa Babaka (skany #271–#273)</h2>
          <div class="card-content">
            <p>Proces z powództwa <strong>Łukasza Cielaka</strong> przeciwko <strong>Józefowi Babakowi</strong> o bezpodstawne pobicie małego dziecka na ulicy zakończył się po przesłuchaniu 3 świadków (w tym służącej <strong>Małgorzaty</strong> u P. Tokarza) karą <code>3 niedziel</code> więzienia, <code>3 grzywien</code> dla sądu i wysokim zakładem pokoju <code>20 grzywien</code>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 44. Alibi Jarmarczne z Opola Lubelskiego i Posądzenie o Podpalenie Kraśnika (skany #271, #274–#275)</h2>
          <div class="card-content">
            <p>Zeznania pięciu świadków (m.in. ławnika <strong>Tomasza Pąskowicza</strong> i <strong>Wojciecha Kogaya</strong>) oczyszczające <strong>Wojciecha Karaskiego</strong> z zarzutów Żyda <strong>Szmula</strong> i <strong>Ryfki</strong> o podłożenie ognia dokumentują zarówno pamięć wielkiego pożaru Kraśnika i pomoc księży z klasztoru w ratowaniu dobytku, jak i kontakty handlowe mieszczan z jarmarkiem w <strong>Opolu Lubelskim</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 11 (skany #251–#275, fol. 124r–137r)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>275 / 606</code> skanów jednostki; w tym wklejona mniejsza karta <code>fol. 124r–124v</code> na <code>#251–#252</code> oraz brak klatki <code>fol. 128v/129r</code> przed <code>fol. 129v</code> na <code>#260</code>), <code>861</code> unikalnych profili genealogicznych (<code>1773</code> wzmianki), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Maciejewski [Cymbalista]</em>, <em>Gąsiorek [Gąsiorkiewicz?]</em>, <em>Chmielowa [Chaiowa?]</em>, <em>Maśka [Maśko?]</em>, <em>Kofranowic [Kafrankowic?]</em>, <em>Soptowa [Sobkowa?]</em>, <em>Sandomierski [Sandomirski?]</em>, <em>Ćwikła [Cwikła?]</em>, <em>Trybałowa [Trybulka?]</em>, <em>Sławicki [Kielich?]</em>, <em>Cielak [Cieląg?]</em>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 45. Oczyszczenie W. Karaskiego i Próba Przekupstwa Świadków przez Żyda Szmula (skany #276–#279, #285)</h2>
          <div class="card-content">
            <p>Proces o 4 poduszki z pożaru Kraśnika ukazał rzetelność sądu wójtowskiego: po zeznaniu starszego żydowskiego <strong>Wigdora</strong> i dobrowolnym przyznaniu się winiarki <strong>Urszuli</strong>, sąd uniewinnił <strong>Wojciecha Karaskiego</strong>, a świadkowie <strong>M. Mikołajowski</strong> i <strong>Benedykt</strong> ujawnili próbę przekupienia ich kwotą <code>2 złp</code> przez Żyda <strong>Szmula</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🍷 46. Napaść w Gospodzie Żydowskiej i Surowy Wyrok na Tumult (skany #286–#292)</h2>
          <div class="card-content">
            <p>Sprawa o pobicie <strong>Aleksandra Lachowskiego</strong> w gospodzie żydowskiej zakończyła się jednym z najsurowszych wyroków w księdze: <strong>Wojciech Kominek</strong>, <strong>Szymon Solecki</strong> i <strong>Paweł Dymowski</strong> zostali skazani na <code>12 niedziel</code> więzienia w wieży pańskiej, <code>30 grzywien</code> nawiązki oraz <code>20 grzywien</code> winy sądowej.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏛️ 47. Rynek Kraśnicki i Klasztor Kanoników Regularnych: Sprzedaże Placów i Plenipotencja (skany #294–#297)</h2>
          <div class="card-content">
            <p>Kontrakty <strong>Wojciecha Dzierżanowskiego</strong> z <strong>Janem Barankowicem</strong> (<code>150 złp</code>) oraz Żydem <strong>Herszkiem Moskowicem</strong> (<code>160 złp</code>) precyzyjnie lokują działki w rynku między posesjami wójta <strong>Walentego Janaszkowica</strong> i <strong>Michała Dubielowica</strong>, natomiast prepozyt <strong>ks. Piotr Wereszczyński</strong> ustanowił <strong>Stanisława Drąga</strong> plenipotentem w sądach lubelskich.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🧥 48. Dyscyplina Cechu Kuśnierskiego: Sprawa Cechmistrza T. Pąskowicza vs St. Cieszkowica (skany #293, #298–#300)</h2>
          <div class="card-content">
            <p>Zeznania siedmiu świadków z obu stron odtwarzają uprawnienia policyjno-porządkowe cechmistrza kuśnierskiego <strong>Tomasza Pąskowicza</strong> (aresztowanie nieposłusznego mistrza na ulicy i prowadzenie go do więzienia miejskiego) oraz opór członków cechu.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 12 (skany #276–#300, fol. 137v–150r)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>300 / 606</code> skanów jednostki; w tym wklejona mniejsza karta <code>fol. 147r–147v</code> na <code>#294–#295</code> oraz brak klatki <code>fol. 142v</code> przed <code>#286</code>), <code>912</code> unikalnych profili genealogicznych (<code>1890</code> wzmianek), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Łysak [Łyszczak?]</em>, <em>Grudniowic [Grudzień?]</em>, <em>Gąskowa [Gąsiorkowa?]</em>, <em>Smogorzewski [Smogorzowski?]</em>, <em>Dziewanowski [Dzierżanowski?]</em>, <em>Mikołajowski [Mikołajczyk?]</em>, <em>Lachowski [Lachorowski?]</em>, <em>Pestka [Pąstka?]</em>, <em>Drąg [Drąś?]</em>, <em>Sadowski [Gadowski?]</em>, <em>Dronowa [Bronowa?]</em>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏰 49. Cezura 1682 r. i Władza Patrymonialna Doroty z Leszczyńskich Zamoyskiej (skany #322–#324)</h2>
          <div class="card-content">
            <p>Oblata dekretu kasztelana połanieckiego <strong>Stanisława Dunina Borkowskiego</strong> z czerwca <strong>1682 r.</strong> poświadcza bezpośrednie zwierzchnictwo <strong>Doroty z Leszczyńskich Zamoyskiej</strong>, kasztelanowej kijowskiej i pani dożywotniej Kraśnika, nad sądownictwem apelacyjnym w sporach kredytowych między kupcami żydowskimi z <strong>Opola Lubelskiego</strong> i Kraśnika (<code>2000 złp</code> i <code>800 złp</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌾 50. Topografia Rolna i Wyderkafy: Niwa Wrocławska i Sukcesja Rajcy M. Dubiela (skany #308–#311, #315–#317)</h2>
          <div class="card-content">
            <p>Zapis czynszu <code>3 złp 15 gr</code> od sumy <code>50 złp</code> z testamentu <strong>Stanisława Kuflowicza</strong> na niwie zwanej <em>Wrocławska</em> (<code>#311</code>) oraz ugodowe rozliczenie opieki po zmarłym rajcy <strong>Michale Dubielu</strong> między <strong>Walentym Dubielowicem</strong> a rajcą <strong>Pawłem Chmarowicem</strong> (<code>#317</code>) odsłaniają mechanizmy dziedziczenia i zabezpieczeń kościelnych w Kraśniku.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 51. Poręczenia Sądowe (Fideiussores) i Kara Chłosty w Sprawie Cechowej (skany #301–#302)</h2>
          <div class="card-content">
            <p>Zwolnienie <strong>Szymona Soleckiego</strong> z więzienia za zbiorowym poręczeniem sześciu mieszczan (<code>#301</code>) oraz wyrok przeciw <strong>Stanisławowi Cieszkowicowi</strong> za napaść na cechmistrza kuśnierskiego (<code>12 niedziel</code> wieży, <code>20 grzywien</code> sądowi, <code>10 grzywien</code> szpitalowi i <code>30 plag</code> z możliwością zamiany na wosk) ilustrują gradację kar i instytucję rękojmi.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🛷 52. Przemoc Domowa (J. Plewnik) i Starcie na Saniach pod Urzędowem (skany #318–#320)</h2>
          <div class="card-content">
            <p>Wyrok z 19 grudnia 1679 r. zobowiązujący <strong>Jakuba Plewnika</strong> pod zakładem <code>20 grzywien</code> do zaprzestania bicia żony Katarzyny i pasierbów (<code>#319</code>) oraz zeznania o bójce <strong>Józefa Babaczka</strong> z <strong>Andrzejem Wójcikiem</strong> na saniach w drodze z jarmarku w <strong>Urzędowie</strong> (<code>#320</code>) dokumentują interwencję sądu miejskiego w konflikty rodzinne i drogowe.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 13 (skany #301–#325, fol. 150v–163v)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>325 / 606</code> skanów jednostki; odnotowano brak klatek <code>fol. 157v</code> przed <code>#315</code> i <code>fol. 161r</code> przed <code>#321</code> oraz przeskok chronologiczny z końca <strong>1679 r.</strong> do <strong>1682 r.</strong> na <code>#322</code>), <code>956</code> unikalnych profili genealogicznych (<code>1996</code> wzmianek), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Górka [Górkowski?]</em>, <em>Wawrzyka [Wawrzyko?]</em>, <em>Zyzik [Żyzik?]</em>, <em>Bieszczadek [Bieszczad?]</em>, <em>Sadowska [Sulejowska?]</em>, <em>Posta [Pestka?]</em>, <em>Szulowski [Brulowski?]</em>, <em>Komica [Kmieć?]</em>, <em>Wiatrowic [Wiatrek?]</em>, <em>Korzanowski [Kaczorowski?]</em>, <em>Babaczek [Babak?]</em>, <em>Korecki [Kozłowski?]</em>, <em>Grymus [Grymuszka?]</em>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌾 53. Limitatio Causarum na Czas Żniw i Sądy Zastępcze 1682 r. (skany #334–#335)</h2>
          <div class="card-content">
            <p>Dekret wójta <strong>Walentego Janaszkowica</strong> odraczający wszystkie zwykłe sprawy sądowe na czas żniw do środy po św. Bartłomieju (<code>#334</code>) dokumentuje sezonowy rytm pracy kraśnickiego wymiaru sprawiedliwości, z wyłączeniem spraw gwałtownych i pilnych wizji granicznych (np. u młynarza <strong>Wojciecha Łacińskiego</strong>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⛪ 54. Kryzys Wizerunkowy Rajcy Marcina Sitarskiego: Czapka z Zakrystii i Oskarżenia o Czary (skany #343–#344, #346)</h2>
          <div class="card-content">
            <p>Zestawienie procesu o paserstwo/przechowanie skradzionej z zakrystii czapki ze srebrnymi krzyżykami (<code>#343, #346</code>) z manifestacją <strong>Wojciecha i Zofii Kominkowiców</strong> przeciwko <strong>Mariannie Sitarskiej</strong> o podawanie ich synowi ziół i korzeni (<code>#344</code>) ukazuje napięcia obyczajowe i religijne wokół rodziny jednego z rajców kraśnickich.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏡 55. Topografia Przedmieścia Podleśnego i Grunty Sporne: Błam oraz Łąka Grochowska (skany #337, #349)</h2>
          <div class="card-content">
            <p>Rezygnacja placu i ogrodu na <strong>Przedmieściu Podleśnym</strong> między drogą pospolitą Podleśną a miedzami <strong>Andrzeja Jaroszka</strong> i <strong>Wojciecha Prugiego</strong> za <code>50 złp</code> (<code>#337</code>), potrójny areszt na gruncie zwanym <em>Błam</em> P. Sikorskiego (<code>#337</code>) oraz spór o wypas bydła na łące <em>Grochowskiej</em> (<code>#349</code>) wzbogacają mapę mikrotoponimiczną Kraśnika.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 56. Konflikty Sąsiedzkie i Karczemne: Sprawa Kawrocki–Wardęga i Bójki u Żydów Mośka i Heliasza (skany #327–#328, #342, #348–#350)</h2>
          <div class="card-content">
            <p>Spór o konie oszacowane na <code>70 złp [?]</code> między <strong>Stanisławem Kawrockim</strong> a <strong>Jakubem Wardęgą</strong> ujawnia podział kompetencji między sądem miejskim a zamkowym (<code>#328</code>), zaś zeznania Żydów karczmarzy <strong>Heliasza</strong> (<code>#342</code>) i <strong>Mośka</strong> (<code>#331, #348–#350</code>) odsłaniają codzienną rolę karczm żydowskich jako miejsc spotkań i konfliktów mieszczan.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 57. Połączony Sąd Radziecko-Wójtowski i Wyrok Tortur na Andrzeja Macala (skany #360–#373)</h2>
          <div class="card-content">
            <p>W sprawie kradzieży z komory Żyda <strong>Xendra</strong> połączony sąd wójtowsko-radziecki przeprowadził pełną procedurę poszlakową: od oględzin śladów stóp i przesłuchania małoletniego syna <strong>Józefa Macala</strong> po pisemną obronę oskarżonego i dekret skazujący na <em>extraordinarias quaestiones</em> (tortury) przy udziale dwóch ławników i pisarza (<code>#372–#373</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕯️ 58. Bakałarz Kraśnicki Wawrzyniec Szafrański i Inkwizycja Cechowo-Sąsiedzka (skany #354, #371)</h2>
          <div class="card-content">
            <p>Zeznania bakałarza kraśnickiego <strong>Wawrzyńca Szafrańskiego</strong> jako czwartego świadka w inkwizycji przeciwko <strong>Andrzejowi Macalowi</strong> (<code>#371</code>) oraz wzmianka o zebraniu cechu w relacji <strong>Marcina Szulca</strong> z instancji Żyda <strong>Chaima</strong> (<code>#354</code>) pokazują udział nauczycieli szkolnych i organizacji cechowych w życiu codziennym i sądowym Kraśnika w 1682 r.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌾 59. Odszkodowanie Zbiorowe za Tatarkę i Kontumacje Szpitalne (skany #362, #375)</h2>
          <div class="card-content">
            <p>Dekret nakładający na pięciu gospodarzy zwrot dokładnie <code>110 snopów</code> (<code>2 kopy</code>) tatarki za szkodę wyrządzoną <strong>Jakubowi Rogalikowi</strong> (<code>#362</code>) oraz pozew prowizora szpitala przeciwko <strong>Grzegorzowi Polakowi</strong> o zaległy czynsz wyderkafowy (<code>#375</code>) ilustrują egzekwowanie odpowiedzialności zbiorowej za szkody polne i ochronę dochodów szpitalnych.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏠 60. Sieć Gospod Żydowskich i Zasięg Terytorialny Sądu: Wilkołaz, Biała, Wyżna, Rachów (skany #352, #354, #358, #366, #371)</h2>
          <div class="card-content">
            <p>Akta z jesieni <strong>1682 r.</strong> odnotowują kontakty mieszkańców Kraśnika z okolicznymi miejscowościami (<strong>Wilkołaz</strong>, <strong>Biała</strong> — jarmark świętomichalski, wieś <strong>Wyżna</strong>, <strong>Rachów pod Zawichostem</strong> oraz <strong>Lublin</strong> w poszukiwaniu patrona sądowego), a także rolę karczmy Żyda <strong>Mośka</strong> jako miejsca sporów z udziałem szlachty i mieszczan (<code>#354–#357</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⛓️ 61. Wytrzymanie Tortur przez Andrzeja Macala i Apelacja do Doroty Zamoyskiej (skany #382–#383, #390)</h2>
          <div class="card-content">
            <p>Unikatowy zapis procedury karnej: <strong>Andrzej Macal</strong> przetrwał <em>extraordinarias quaestiones</em> bez przyznania się do winy, co skutkowało jego uwolnieniem przez połączony sąd radziecko-wójtowski za poręką czterech mieszczan oraz dopuszczeniem apelacji Żyda <strong>Xendra</strong> do pani dożywotniej Kraśnika <strong>Doroty Zamoyskiej</strong> (<code>#382–#383</code>). Trzy tygodnie później Macal sprzedał swój plac przy ul. Lubelskiej Żydowi <strong>Berkowi Koplowiczowi</strong> za <code>60 złp</code> (<code>#390</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🚚 62. Dalekosiężne Kontakty Handlowe: Furmani we Wrocławiu i Żmigrodzie oraz Długi z Opola i Tarnogrodu (skany #389, #396–#398)</h2>
          <div class="card-content">
            <p>Zeznania w sprawie furmana <strong>Sobestiana Maślarczyka</strong> kursującego do <strong>Żmigrodu</strong> i <strong>Wrocławia</strong> na Śląsku (<code>#389</code>) oraz proces <strong>Macieja Dankiewica</strong> z <strong>Opola</strong> o <code>110 złp</code> po <strong>Wojciechu Furmanie</strong> z <strong>Tarnogrodu</strong> (<code>#396–#398</code>) potwierdzają udział kraśnickich przewoźników w ponadregionalnym handlu Rzeczypospolitej ze Śląskiem.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📜 63. Testament Marianny Szafrankowej i Topografia Rolna Podlesia (skany #384, #386, #388)</h2>
          <div class="card-content">
            <p>Testament wdowy <strong>Marianny Szafrankowej</strong> rozdzielający ćwierć roli między trzech synów i wyznaczający opiekuna (<code>#388</code>) oraz transakcje na niwie <em>Grzymałowskiej</em> (<code>50 złp</code>, <code>#384</code>), ogrodzie <em>Węgłowskim</em> (<code>100 złp</code>) i niwie <em>Łęczyńskiej</em> na Podlesiu (<code>36 złp</code>, <code>#386</code>) dostarczają cennych danych o strukturze własności i sieci rodzinnej przedmieść Kraśnika.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🛡️ 64. Egzekucja Cechowa u Garbarza W. Kogaya i Konflikt w Bramie Murowanej (skany #387, #393–#395, #400)</h2>
          <div class="card-content">
            <p>Sprawa pobicia wysłanników cechowych <strong>Wojciecha Borowskiego</strong> i <strong>Stanisława Soleckiego</strong> podczas egzekucji długu za skóry Żyda <strong>Heliasza</strong> u garbarza <strong>Wojciecha Kogaya</strong> (<code>#387, #393–#394, #400</code>) oraz bójka w <strong>Bramie Murowanej</strong> na jarmarku Trzech Króli 1683 r. (<code>#395–#396</code>) obrazują napięcia towarzyszące egzekucjom sądowym i handlowi jarmarcznemu.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📜 65. Podwójna Redakcja Testamentu Anny Dubielowej i Walka o Spadek (skany #410–#411, #415–#416)</h2>
          <div class="card-content">
            <p>Zestawienie dwóch wpisów testamentu wdowy po rajcy <strong>Michale Dubielu</strong> — pierwotnego z 23 lutego 1683 r. opatrzonego na marginesie notą <em>Nullitatis</em> (<code>#410</code>) oraz oficjalnego z 24 lutego (<code>#411</code>) — z protestacją pełnomocnika <strong>Wojciecha Pużyńskiego</strong> (<code>#415–#416</code>) ukazuje rygorystyczną kontrolę prawną nad rozrządzeniami ostatniej woli i zapisem <code>100 złp</code> dla <strong>Bractwa Różańca Świętego</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏡 66. Dekrety Działowe Biernatków i Peoników: Mechanizm Spłat Rodzinnych (skany #420–#421, #424–#425)</h2>
          <div class="card-content">
            <p>Szczegółowe wyroki działowe rodzin <strong>Biernatków</strong> (<code>30 złp</code> spłaty dla siostry <strong>Jadwigi Dańkowej</strong> i krowa/<code>18 złp</code>, <code>#420</code>) oraz <strong>Peoników</strong> (spłata po <code>40 złp</code> dla młodszych braci <strong>Stanisława i Wojciecha</strong> z drugiego małżeństwa ojca, <code>#424–#425</code>) dokumentują praktykę niepodzielności ćwierci roli przy jednoczesnym równoważeniu udziałów rodzeństwa.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⛪ 67. Sukcesja po Archidiakonie S. Wężykowskim i Transakcje Miejskie (skany #404–#405, #414, #416–#417)</h2>
          <div class="card-content">
            <p>Łacińskie wpisy w procesie ks. proboszcza <strong>Jana Rogalowskiego</strong> jako sukcesora śp. archidiakona kraśnickiego <strong>Sobestiana Wężykowskiego</strong> (<code>#414, #416–#417</code>) oraz przekreślona sprzedaż placu w Rynku przy ul. <strong>Żydowskiej</strong> przez wdowę szl. <strong>Barbarę Piotrowską</strong> zborowi żydowskiemu za <code>110 złp</code> za konsensem zamkowym (<code>#405</code>) oświetlają relacje majątkowe duchowieństwa, szlachty i gminy żydowskiej.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🧵 68. Mobilność Rzemieślnicza i Sieć Jarmarczna: Lublin, Goraj, Modliborzyce, Rzeczyca (skany #408–#409, #411–#413)</h2>
          <div class="card-content">
            <p>Akta z początku <strong>1683 r.</strong> potwierdzają powiązania gospodarcze i rodzinne Kraśnika z <strong>Lublinem</strong> (szewc <strong>Maciej Luboniecki</strong> z żoną <strong>Moniką Kościerzanką</strong>, <code>#408–#409</code>), <strong>Gorajem</strong> i jarmarkiem w <strong>Modliborzycach</strong> (dług <code>55 złp</code> za dwie kopy skór baranich, <code>#412</code>), <strong>Rzeczycą</strong> (wójt <strong>Korzeń</strong>, <code>#411</code>) oraz wsią <strong>Łany</strong> (<code>#413</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 69. Wyrok Stosu i Ścięcia Mieczem za Czary w Opolu oraz Apelacja do S. D. Borkowskiego (skany #449–#450)</h2>
          <div class="card-content">
            <p>Wpisany z datą 6 sierpnia <strong>1683 r.</strong> dekret sądu radziecko-wójtowskiego w <strong>Opolu</strong> skazujący <strong>Zofię Diakową</strong> na spalenie żywcem (mimo wytrzymania tortur i próby samobójstwa nożem) oraz <strong>Szymona Diaka</strong> na ścięcie mieczem za zgładzenie czarami szl. <strong>Andrzeja Skokowskiego</strong> ukazuje skrajną surowość procesów o czary i rolę apelacji do kasztelana <strong>Stanisława Dunina Borkowskiego</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⛓️ 70. Kara „Gąsiora na Ratuszu” i Kontrola Egzekucji Miejskich (skany #444–#445, #447)</h2>
          <div class="card-content">
            <p>Skazanie recydywisty <strong>Szymona Starybrata</strong> na siedzenie przez cały tydzień do południa w <em>gąsiorze na Ratuszu</em> za kradzież koła wozowego i żelaz płużnych (<code>#445</code>) oraz nałożenie aresztu na jatkę rzeźniczą wartości <code>50 złp</code> w <em>cechu rzeźników</em> (<code>#447</code>) dokumentują praktykę kar hańbiących i zabezpieczeń majątkowych w Kraśniku.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 71. Walka o Honor i Spadek: Infamia Marcina Sitarskiego i Przysięga Moniki Kościerzanki (skany #436–#443)</h2>
          <div class="card-content">
            <p>Zestawienie majowego wyroku kontumacyjnego ogłaszającego dawnego rajcę <strong>Marcina Sitarskiego</strong> infamisem (<code>#436</code>) z jego czerwcową kasacją (<code>#442</code>) oraz szczegółową procedurą przysięgi <strong>Moniki Kościerzanki</strong> na kolanach przed krucyfiksem w sprawie <code>40 złp</code> po <strong>Pawle Dzierżku</strong> (<code>#439–#441</code>) odsłania realia procesowe połączonych sądów kraśnickich.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🧬 72. Odkrycia Genealogiczne: Mikołaj Macek alias Mularz i Pochodzenie Szafranków z Modliborzyc (skany #427, #429, #432)</h2>
          <div class="card-content">
            <p>Akta wiosny <strong>1683 r.</strong> ujawniły pełne nazwisko zięcia Anny Dubielowej — <strong>Mikołaj Macek alias Mularz</strong> (<code>#427</code>), potwierdziły pochodzenie braci <strong>Tomasza i Macieja Szafranków</strong> z <strong>Modliborzyc</strong> (<code>#429</code>) oraz zidentyfikowały <strong>Mariannę Kowalikównę</strong> występującą zamiennie pod nazwiskiem <strong>Smolówna / Smokówna</strong> (<code>#432, #436–#437</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 73. Cytacje Justusa Lipsiusa w Dekrecie Sądu Złożonego i Obrona przed Represaliami (skany #466–#472)</h2>
          <div class="card-content">
            <p>Wyrok połączonego sądu radziecko-wójtowsko-ławniczego z 15 III <strong>1684 r.</strong> w sprawie aresztu <strong>Macieja Pilaszkowica</strong> w Chmielowie przez <strong>Zdankowica</strong> wyróżnia się wyjątkową erudycyjnością: powołuje wprost dzieło <strong>Justusa Lipsiusa</strong> (<em>Cent. IV, Obs. 9 i 16</em>), prawo koronne i magdeburskie, kierując protestację miasta Kraśnika aż do <strong>Trybunału Koronnego</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕯️ 74. Zakończenie Procesu o Czary z Opola: Śmierć Zofii Diakowej i Przysięga Szymona Diaka (skany #451–#454)</h2>
          <div class="card-content">
            <p>Po odesłaniu skazanych przez kasztelana <strong>Stanisława Dunina Borkowskiego</strong> do Kraśnika <strong>Zofia Diakowa</strong> zmarła w więzieniu przed egzekucją, natomiast <strong>Szymon Diak</strong> 17 VIII <strong>1683 r.</strong> uzyskał uwolnienie po odstąpieniu <strong>Elżbiety Skokowskiej</strong> oraz złożeniu przysięgi oczyszczającej i kaucjonalnej <em>de non laedendo</em> przed krucyfiksem.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">💔 75. Powrót z Niewoli po Kilkunastu Latach: Sprawa Małżeńska Wojciecha Nawoyskiego (skany #456–#457)</h2>
          <div class="card-content">
            <p>Wyjątkowy wpis obyczajowy z 18 VIII <strong>1683 r.</strong> dokumentuje powrót poddanego <strong>Wojciecha Nawoyskiego</strong> ze wsi <em>Sienadowska [Strzadowska?]</em> po kilkunastu latach służby i niewoli oraz wyrok sądu miejskiego nakazujący jego żonie opuszczenie <strong>Mikołaja Kuczmańskiego</strong> i powrót do pierwszego ślubnego męża.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏛️ 76. Konflikt na Szczytach Władzy Kraśnika i Rzemieślnicy z Modliborzyc (skany #472–#475)</h2>
          <div class="card-content">
            <p>Sesja z 15 III <strong>1684 r.</strong> odsłania ostry spór między burmistrzem <strong>Maciejem Pilaszkowicem</strong> a dawnym rajcą <strong>Stanisławem Nawrockim</strong> (wzajemne zarzuty zniewag, rozebrania domu i kosztowania miasta na <code>1200 złp</code>) oraz kontakty budowlane mularza kraśnickiego <strong>Mikołaja Mauckrowicza</strong> z mularzem <strong>Wojciechem Antonim Krakowczykiem</strong> z <strong>Modliborzyc</strong> (<code>#472–#473</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌊 77. Dziewięć Miedzów Wodnych na Przedmieściu Piasek (17 III 1684, skany #476, #480–#483)</h2>
          <div class="card-content">
            <p>Unikatowy protokół siedmioosobowej deputacji miejsko-przedmiejskiej (z udziałem podwojcigo <strong>P. Konkowskiego</strong> i wójtów przedmiejskich) wyznaczył dokładnie <strong>9 wspólnych miedzów</strong> odpływu wody na przedmieściu <strong>Piasek</strong> między osiemnastoma sąsiadującymi gruntami pod karą <code>10 grzywien toties quoties</code>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕎 78. Świadkowie Żydowscy Przysięgający w Bóżnicy w Sporze Chrześcijańskich Rajców (skany #478–#479, #481–#482)</h2>
          <div class="card-content">
            <p>W głośnym sporze burmistrza <strong>M. Pilaszkowica</strong> ze <strong>St. Nawrockim</strong> zeznawali pod przysięgą w bóżnicy obywatele żydowscy <strong>Felix Juda</strong> i <strong>Icyk</strong>, zaś w budynku Pilaszkowica odnotowano żydowskich lokatorów <strong>Moszkowicza</strong> i <strong>Herszka</strong>, co ukazuje ścisłe sąsiedztwo i wiarygodność procesową Żydów w Kraśniku w <strong>1684 r.</strong></p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">👞 79. Środowisko Szewców i Ślusarzy Kraśnickich w Zeznaniach i Wyrokach (skany #477–#478, #484, #486–#487)</h2>
          <div class="card-content">
            <p>Akta marca <strong>1684 r.</strong> dokumentują cały krąg rzemieślników kraśnickich: towarzysza szewskiego <strong>Błażeja Stachowicza</strong>, szewców <strong>Wojciecha Nogaja</strong>, <strong>Sebastiana Koreckiego</strong>, <strong>Wojciecha Kominkowica</strong> i <strong>Tomasza Koczanowskiego</strong> oraz ślusarza <strong>Stanisława Kaczorkowicza</strong> (<code>#484</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌳 80. Spadek Działowy Sadzików, Sprawa o Jabłonkę i Żyd Ablik vs Sitarski (skany #489–#495, #498)</h2>
          <div class="card-content">
            <p>Sesje lipcowe <strong>1684 r.</strong> przynoszą m.in. spór <strong>Niewiernego Ablika</strong> z <strong>M. Sitarskim</strong> o <code>40 złp</code> dla <strong>Piotra Poniatowskiego</strong> (<code>#489–#490</code>), proces sióstr <strong>Pławnikowej i Łyskowej</strong> z bratem <strong>G. Sadzikiem</strong> o wykupioną łąkę ojcowską (<code>#492–#494</code>) oraz wyrok o zagarnięcie <code>3 łokci</code> ogrodu z jabłonką (<code>#498</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📜 81. Wszyta Oryginalna Cedula Przysięgi Marcina Sitarskiego (k. 259, skany #505, #514)</h2>
          <div class="card-content">
            <p>Pomiędzy <code>fol. 258v</code> a <code>260r</code> zachowała się wszyta oryginalna karteczka (<code>k. 259</code>) z brudnopisem roty przysięgi <strong>Marcina Sitarskiego</strong> w sprawie z <strong>Ablikiem Żydem</strong> o <code>40 złp</code> za woły wójta urzędowskiego <strong>Piotra Poniatowskiego</strong> — rzadki zabytek warsztatu kancelarii kraśnickiej z <strong>1684 r.</strong></p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 82. Inkwizycja o Podpalenie Młyna Grzebiennego i Gwałt w Bóżnicy Kraśnickiej (skany #519, #521)</h2>
          <div class="card-content">
            <p>Wrześniowe akta <strong>1684 r.</strong> dokumentują dwa poważne incydenty bezpieczeństwa publicznego: śledztwo pod przysięgą na krucyfiks w sprawie podpalenia <strong>młyna grzebiennego</strong> (zeznanie <strong>Wojciecha Rzepki</strong>, <code>#519</code>) oraz protestację Żydów kraśnickich z płaczem o nocne wtargnięcie do bóżnicy i zniszczenie świecy oraz lichtarzy (<code>#521</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🤝 83. Wielka Komplanacja Pilaszkowica z Nawrockim i Egzekucja na Dobrach Grudniewiczów (skany #502–#503, #509, #522, #525)</h2>
          <div class="card-content">
            <p>Po wyroku z 9 VIII <strong>1684 r.</strong> obciążającym solidarnych rękojemców <strong>Jana Grudniewicza</strong> i intromisji w jego dobra (<code>#522</code>), burmistrz <strong>Maciej Pilaszkowic</strong> i <strong>Stanisław Nawrocki</strong> zawarli 21 VIII formalną ugodę pod vadium <code>50 grzywien</code> (<code>#509</code>), która już 27 IX wywołała protestację o niewypłacone <code>30 złp</code> (<code>#525</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 84. Ochrona Autorytetu Woźnego Miejskiego i Kary Kłodowe / Hańbiące (skany #508, #518, #523–#524)</h2>
          <div class="card-content">
            <p>Wyrok z 21 VIII nakazał złodziejowi żyta <strong>Sz. Chmielarczykowi</strong> siedzieć w kunie z zawieszonymi nad głową snopkami (<code>#508</code>), zaś pobicie i oplucie woźnego <strong>Jana Dębnickiego</strong> przez <strong>Magierowskiego</strong> i jego córkę spotkało się z karą <code>25 grzywien</code> łącznych, więzieniem na skarbnicy i przeprosinami z udziałem <strong>6 mężów</strong> (<code>#523–#524</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕰️ 85. Odkrycie Kodykologiczne: Zachowana Składka z Roku 1662 (fol. 268r–277v, skany #531–#550)</h2>
          <div class="card-content">
            <p>Między wpisami z <strong>1684 r.</strong> (<code>#530</code>) a powrotem do roku <strong>1683</strong> (<code>#550</code>) w księdze J21 zachowała się 19-kartowa składka ze stycznia–marca <strong>1662 r.</strong> (<code>#531–#549</code>), dokumentująca ustrój Kraśnika i jego mieszkańców o ponad dwie dekady wcześniej niż główny zrąb woluminu.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏛️ 86. Kompletny Skład Władz Miejskich i Pięciu Cechów Kraśnika w 1662 r. (skan #531)</h2>
          <div class="card-content">
            <p>Protokół elekcji z 10 I <strong>1662 r.</strong> z ramienia wojewody <strong>Jana Zamoyskiego</strong> i tenutariusza <strong>B. Sarmułtowskiego</strong> wymienia pełną obsadę rady (<strong>W. Szafrankowic</strong>, <strong>W. Thazka</strong>, <strong>B. Kołodziejczyk</strong>, <strong>M. Sitarski</strong>), wójta (<strong>W. Janaszkowic</strong>), ławy (m.in. <strong>St. Nawrocki</strong> i <strong>G. Fox</strong>) oraz starszyzny pięciu cechów (kuśnierze, szewcy, krawcy, kowale, tkacze).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">👧 87. Sprawa Zaginionej 5-letniej Sieroty Maryny Szynglówny (3 III 1662, skany #545–#546)</h2>
          <div class="card-content">
            <p>Wyjątkowy dekret opiekuńczy w sporze <strong>Zofii Orłowej [Ortowej?]</strong> przeciw <strong>Szymonowi Szynglowi</strong> o zaginięcie 5-letniej bratanicy po przejęciu jej majątku: sąd zobowiązał pozwanego do czynnego poszukiwania dziecka po wsiach i miastach z obowiązkiem przynoszenia pisemnych atestacji oraz ścisłego rozliczenia dóbr sierocych.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚔️ 88. Konflikty Podatkowe ze Społecznością Żydowską i Cytacja Speculum Saxonum (skany #534–#535, #539–#540, #549)</h2>
          <div class="card-content">
            <p>Składka z <strong>1662 r.</strong> przynosi obdukcję trzech sług miejskich pobitych przy egzekucji podatków u Żydów <strong>Icka Łobody</strong> i <strong>Dawida Rzeźnika</strong> (<code>#535</code>), zajście przy poborze u <strong>Żyda Lejby</strong> (<code>#549</code>) oraz sprawę pobicia w karczmie żydowskiej w <strong>Budzyniu</strong> z bezpośrednim powołaniem na <em>Speculum Saxonum Lib. 2 Artic. 13</em> (<code>#539–#540</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 89. Sąd Złożony, Kompromis Wójta we Gdańsku i Apelacja do Pani Dziedziczki (skany #552–#555, #559–#563)</h2>
          <div class="card-content">
            <p>Proces <strong>Stanisława Nawrockiego</strong> z <strong>Jakubem Wardęgą</strong> (5–12 V <strong>1683</strong>) ukazuje działanie szerokiego sądu złożonego z udziałem trzech wójtów przedmiejskich (<strong>K. Troycaka</strong>, <strong>P. Macieja</strong>, <strong>M. Lisa</strong>) oraz pospólstwa, który skasował kompromis spisany pod nieobecność wójta <strong>Jana Młodowskiego</strong> przebywającego we <strong>Gdańsku</strong> i przyjął apelację do <strong>Doroty Zamoyskiej</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 90. Świadectwo Wielkiego Pożaru Miasta w Oblatach Marcina Rymarczyka (skany #569–#573)</h2>
          <div class="card-content">
            <p>Dnia 19 V <strong>1683 r.</strong> przedmieszczanin <strong>Marcin Rymarczyk</strong> oblatował trzy dokumenty z <strong>1675 r.</strong> i <strong>1681 r.</strong> (kupno półćwierci na <strong>Zarzeczu</strong> od <strong>J. i A. Wiatrków</strong>, ogrodu na <strong>Podzamczu</strong> od <strong>A. Karbeckiej [Harbeckiej?]</strong> i kwitację <strong>W. Butki</strong>), poświadczając zniszczenie swoich ekstraktów w pożarze całego miasta.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🧤 91. Protestacja Młodszych Braci Cechu Kuśnierskiego Przeciw Cechmistrzowi (skan #556)</h2>
          <div class="card-content">
            <p>Dnia 7 V <strong>1683 r.</strong> czterej młodsi bracia cechu kuśnierskiego (<strong>B. Gnidmowicz [Gnidmiewicz?]</strong>, <strong>W. Rata [Rafa?]</strong>, <strong>J. Gnidmowicz</strong>, <strong>S. Lęskowic [Łęskowic?]</strong>) wnieśli do księgi oficjalny protest przeciw cechmistrzowi <strong>Tomaszowi Paszkowicowi</strong>, oskarżając go o zadłużenie cechu na kilkaset złotych.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕰️ 92. Pamięć Zarazy „po Kozakach” i 40-letnie Przedawnienie (skany #565–#567)</h2>
          <div class="card-content">
            <p>W sporze spadkowym <strong>Maryny Smokówny [Kowalikówny]</strong> z <strong>Andrzejem Kowalikiem</strong> z Urzędowa zeznanie leciwej wdowy <strong>Zuzanny Kowalikowej</strong> przywołało czasy wielkiego powietrza „po Kozakach” i losy braci <strong>Grzegorza i Wojciecha Kowalików</strong>, stanowiąc podstawę do orzeczenia 40-letniego przedawnienia.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚔️ 93. Wyrok Śmierci przez Ścięcie za Zakatowanie 15-letniego Czeladnika (3 XI 1684, skany #598–#601)</h2>
          <div class="card-content">
            <p>Unikatowa dokumentacja procesu karnego od protestacji matki <strong>Maryny Szotkowej</strong>, przez obdukcję <strong>dwóch cyrulików</strong> i podwojskiego, zgon pobitego <strong>Jakuba Gruszki</strong> piątego dnia, aż po aprobatę <strong>Jaśnie Wielmożnego Państwa</strong> i ostateczny wyrok <strong>ścięcia mieczem</strong> na <strong>Jakubie Łysie</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏛️ 94. Gwałt w Domu Wójta i 100 Plag dla Kuśnierza Stanisława Cestkowica (23 XII 1683, skany #593–#595)</h2>
          <div class="card-content">
            <p>Pijacka napaść na dom Żyda <strong>Marka Chai</strong> i ściganie poszkodowanego aż do mieszkania wójta kraśnickiego zakończyły się surowym wyrokiem za pogwałcenie uprzywilejowanego domu miejskiego: <strong>100 plag</strong> w ratach, 4 tygodnie o chlebie i wodzie oraz roczny zakaz picia gorzałki.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📜 95. Koniec Sprawy Moniki Kościerzanki i Kontrakt S. Siedonkiewicza (skany #584–#590)</h2>
          <div class="card-content">
            <p>Po przedłożeniu dekretów z <strong>1658</strong> i <strong>1659 r.</strong> oraz kontraktu pisarza <strong>Stanisława Siedonkiewicza</strong> sąd złożony uwolnił <strong>Marcina Sitarskiego</strong> od roszczeń o <code>60 złp</code>, a <strong>Monika Kościerzanka</strong> i jej mąż <strong>Maciej Lubowiecki</strong> odstąpili od apelacji do <strong>Doroty Zamoyskiej</strong> (17 XII <strong>1683</strong>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏁 96. Epilog 1685 r. i Pełne Domknięcie Jednostki 21 (606 / 606 Skanów, skany #602–#606)</h2>
          <div class="card-content">
            <p>Ostatnia składka z 12 V <strong>1685 r.</strong> zamyka spór <strong>St. Nawrockiego</strong> z <strong>J. Wardęgą</strong> (wzmianka o rekwizycji koni przez żołnierzy Ordynata), a karta metryki mikrofilmu nr <strong>110402</strong> z 4 XI <strong>1959 r.</strong> (<code>#606</code>) wieńczy 100% opracowanie całej księgi J21.</p>
          </div>
        </article>'''
main_data_json = json.dumps(main_data, ensure_ascii=False)
gen_data_json = json.dumps(gen_data, ensure_ascii=False)

total_mentions = sum(p.get('liczba_wystapien', len(p.get('wystapienia', []))) for p in gen_data)

html_template = ("""__HEAD_PART__
</head>
<body>

  <!-- TOP NAV -->
  <div class="top-nav">
    <a href="index.html" class="portal-back-link">← Powrót do Portalu Głównego Kompendiów</a>
    <div style="font-family:'JetBrains Mono', monospace; font-size:0.85rem; color:#94a3b8;">
      AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/21 (dawna sygn. 10 / mikr. 110402) [1662–1685]
    </div>
  </div>

  <!-- HERO HEADER -->
  <header class="hero">
    <h1>Akta Miasta Kraśnika – Księga Wójtowsko-Ławnicza i Burmistrzowsko-Radziecka</h1>
    <div class="subtitle">Księga Wójtowsko-Ławnicza i Burmistrzowsko-Radziecka (1662–1685) • Partie 1–24 (100% ukończenia: 606 / 606 skanów) • Sygn. 35/40/0/1/21</div>
  </header>

  <!-- PŁASKI PASEK GŁÓWNYCH ZAKŁADEK (DOKŁADNIE 4 ZAKŁADKI) -->
  <nav class="tabs-nav">
    <button class="tab-btn active" onclick="switchTab('main-tab', this)">
      <span>📊 Tabela Indeksowa Skanów</span>
      <span class="tab-badge" id="mainTabBadge">__MAIN_COUNT__</span>
    </button>
    <button class="tab-btn gold-tab" onclick="switchTab('genealogy-tab', this)">
      <span>👥 Słownik Genealogiczny Mieszkańców</span>
      <span class="tab-badge" id="genTabBadge">__GEN_COUNT__</span>
    </button>
    <button class="tab-btn cyan-tab" onclick="switchTab('monograph-tab', this)">
      <span>📜 Monografia Historyczna i Kancelaria</span>
      <span class="tab-badge">Rozdziały I–IV</span>
    </button>
    <button class="tab-btn purple-tab" onclick="switchTab('analytics-tab', this)">
      <span>💡 Karty Analityczne i Odkrycia</span>
      <span class="tab-badge">Karty 1–4</span>
    </button>
  </nav>

  <main class="container">

    <!-- SEKCJA 1: TABELA GŁÓWNA SKANÓW -->
    <section id="main-tab" class="tab-content active">
      <div class="stats-grid">
        <div class="stat-card primary">
          <div class="stat-title">Postęp Indeksacji Jednostki 20</div>
          <div class="stat-value" id="kpiMainCount">__MAIN_COUNT__</div>
          <div class="stat-desc">Całość Jednostki: 606 / 606 skanów (fol. 1r–305v + metryki) • AP Lublin</div>
        </div>
        <div class="stat-card gold">
          <div class="stat-title">Zindeksowani Mieszkańcy</div>
          <div class="stat-value" id="kpiGenCount">__GEN_COUNT__</div>
          <div class="stat-desc">Wariant 2 • 0 duplikatów tożsamości</div>
        </div>
        <div class="stat-card success">
          <div class="stat-title">Transkrypcje In Extenso</div>
          <div class="stat-value">100% PASS</div>
          <div class="stat-desc">Pełny odczyt całych kart, dublety mikrofilmowe, warianty [?]</div>
        </div>
        <div class="stat-card purple">
          <div class="stat-title">Ramy Chronologiczne Jednostki</div>
          <div class="stat-value">1656–1700 r.</div>
          <div class="stat-desc">4 karty analityczne • 4 rozdziały syntezy</div>
        </div>
      </div>

      <div class="controls-panel">
        <div class="control-group wide">
          <label for="mainSearchInput">Szukaj w rejestrze czynności sądowych:</label>
          <input type="text" id="mainSearchInput" placeholder="Szukaj osoby, paginy, kategorii, opisu sprawy, kwoty lub fragmentu transkrypcji..." oninput="filterMainData()">
        </div>
        <div class="control-group">
          <label for="mainCategoryFilter">Kategoria:</label>
          <select id="mainCategoryFilter" onchange="filterMainData()">
            <option value="">Wszystkie kategorie akt</option>
          </select>
        </div>
        <div class="control-group">
          <label for="mainCenturyFilter">Okres / Rok:</label>
          <select id="mainCenturyFilter" onchange="filterMainData()">
            <option value="">Wszystkie lata / okresy</option>
            <option value="1656">Rok 1656</option>
            <option value="1657">Rok 1657</option>
            <option value="1658">Rok 1658</option>
            <option value="1664">Rok 1664</option>
            <option value="1668">Rok 1668</option>
            <option value="1683">Rok 1683</option>
            <option value="1686">Rok 1686</option>
            <option value="1695">Rok 1695</option>
            <option value="1697">Lata 1697–1700</option>
          </select>
        </div>
        <div class="control-group" style="flex:0 0 auto; display:flex; flex-direction:row; gap:0.5rem; align-items:flex-end;">
          <button class="btn" onclick="resetMainFilters()">Resetuj filtry</button>
          <button class="btn btn-gold" onclick="exportMainCSV()" style="white-space:nowrap;">📥 Eksportuj Indeks CSV</button>
        </div>
      </div>

      <!-- PAGINACJA GÓRNA DLA REJESTRU -->
      <div class="pagination-bar">
        <div class="pagination-info" id="mainPaginationInfo">Pokazywanie pozycji...</div>
        <div class="pagination-controls">
          <button class="page-btn" id="mainPrevBtn" onclick="prevMainPage()">‹ Poprzednia</button>
          <span class="page-indicator" id="mainPageIndicator">1 / 1</span>
          <button class="page-btn" id="mainNextBtn" onclick="nextMainPage()">Następna ›</button>
          <div class="page-jump">
            <span>Skocz do:</span>
            <input type="number" id="mainJumpInput" min="1" value="1" onchange="jumpMainPage(this.value)">
            <button class="page-btn" onclick="jumpMainPage()">Idź</button>
          </div>
        </div>
      </div>

      <!-- TABELA GŁÓWNA (DOKŁADNIE 7 KOLUMN KANONU J40) -->
      <div class="table-wrapper">
        <table id="mainTable">
          <thead>
            <tr>
              <th onclick="sortMainTable('nr_skanu')" style="width: 7%;">Skan ↕</th>
              <th onclick="sortMainTable('strona_pagina')" style="width: 13%;">Pagina ↕</th>
              <th onclick="sortMainTable('data_rok')" style="width: 10%;">Rok ↕</th>
              <th style="width: 24%;">Osoby i Podmioty</th>
              <th onclick="sortMainTable('kategoria')" style="width: 14%;">Kategoria ↕</th>
              <th style="width: 22%;">Opis Sprawy / Treść Aktu</th>
              <th style="width: 10%;">Kwoty / Podatki</th>
            </tr>
          </thead>
          <tbody id="mainTableBody">
            <!-- Renderowane dynamicznie przez JS -->
          </tbody>
        </table>
      </div>

      <!-- PAGINACJA DOLNA DLA REJESTRU -->
      <div class="pagination-bar" style="margin-top: 1rem;">
        <div class="pagination-info" id="mainPaginationInfoBot">Pokazywanie pozycji...</div>
        <div class="pagination-controls">
          <button class="page-btn" id="mainPrevBtnBot" onclick="prevMainPage()">‹ Poprzednia</button>
          <span class="page-indicator" id="mainPageIndicatorBot">1 / 1</span>
          <button class="page-btn" id="mainNextBtnBot" onclick="nextMainPage()">Następna ›</button>
          <div class="page-jump">
            <span>Skocz do:</span>
            <input type="number" id="mainJumpInputBot" min="1" value="1" onchange="jumpMainPage(this.value)">
            <button class="page-btn" onclick="jumpMainPage()">Idź</button>
          </div>
        </div>
      </div>
    </section>

    <!-- SEKCJA 2: SŁOWNIK GENEALOGICZNY -->
    <section id="genealogy-tab" class="tab-content">
      <div class="stats-grid">
        <div class="stat-card gold">
          <div class="stat-title">Mieszkańcy Kraśnika (unikalne profile)</div>
          <div class="stat-value" id="genStatCount">__GEN_COUNT__</div>
          <div class="stat-desc">Wariant 2 • 0 duplikatów tożsamości</div>
        </div>
        <div class="stat-card purple">
          <div class="stat-title">Łączna Liczba Wzmianek</div>
          <div class="stat-value" id="genMentionsCount">__TOTAL_MENTIONS__</div>
          <div class="stat-desc">Zeznania, dekrety, transakcje, asysty</div>
        </div>
        <div class="stat-card cyan">
          <div class="stat-title">De-duplikacja Tożsamości</div>
          <div class="stat-value">100%</div>
          <div class="stat-desc">1 osoba fizyczna = 1 rekord</div>
        </div>
        <div class="stat-card success">
          <div class="stat-title">Format Danych</div>
          <div class="stat-value">CSV + HTML</div>
          <div class="stat-desc">Eksport UTF-8-SIG • 9 kolumn relacyjnych</div>
        </div>
      </div>

      <div class="controls-panel">
        <div class="control-group wide">
          <label for="genSearchInput">Szukaj mieszkańca (nazwisko, imię, wariant, przedmieście, rola):</label>
          <input type="text" id="genSearchInput" placeholder="Szukaj po nazwisku, imieniu, roli, wariancie, numerze skanu..." oninput="filterGenData()">
        </div>
        <div class="control-group">
          <label for="genRoleFilter">Funkcja / Rola:</label>
          <select id="genRoleFilter" onchange="filterGenData()">
            <option value="">Wszystkie role i urzędy</option>
          </select>
        </div>
        <div class="control-group">
          <label for="genDistrictFilter">Miejsce:</label>
          <select id="genDistrictFilter" onchange="filterGenData()">
            <option value="">Wszystkie dzielnice / przedmieścia</option>
          </select>
        </div>
        <div class="control-group" style="flex:0 0 auto; display:flex; flex-direction:row; gap:0.5rem; align-items:flex-end;">
          <button class="btn" onclick="resetGenFilters()">Resetuj filtry</button>
          <button class="btn btn-gold" onclick="exportGenCSV()" style="white-space:nowrap;">📥 Eksportuj Słownik CSV</button>
        </div>
      </div>

      <!-- PAGINACJA GÓRNA DLA GENEALOGII -->
      <div class="pagination-bar">
        <div class="pagination-info" id="genPaginationInfo">Pokazywanie profili...</div>
        <div class="pagination-controls">
          <button class="page-btn" id="genPrevBtn" onclick="prevGenPage()">‹ Poprzednia</button>
          <span class="page-indicator" id="genPageIndicator">1 / 1</span>
          <button class="page-btn" id="genNextBtn" onclick="nextGenPage()">Następna ›</button>
          <div class="page-jump">
            <span>Skocz do:</span>
            <input type="number" id="genJumpInput" min="1" value="1" onchange="jumpGenPage(this.value)">
            <button class="page-btn" onclick="jumpGenPage()">Idź</button>
          </div>
        </div>
      </div>

      <!-- TABELA GENEALOGICZNA (DOKŁADNIE 7 KOLUMN) -->
      <div class="table-wrapper">
        <table id="genTable">
          <thead>
            <tr>
              <th onclick="sortGenTable('lp')" style="width: 5%;">Lp. ↕</th>
              <th onclick="sortGenTable('nazwisko')" style="width: 18%;">Nazwisko ↕</th>
              <th onclick="sortGenTable('imie')" style="width: 15%;">Imię ↕</th>
              <th onclick="sortGenTable('miejsce')" style="width: 18%;">Miejsce zamieszkania ↕</th>
              <th onclick="sortGenTable('funkcja')" style="width: 16%;">Funkcja społeczna ↕</th>
              <th style="width: 16%;">Roboczo: Nr skanów ↕</th>
              <th onclick="sortGenTable('zakres_lat')" style="width: 12%;">Zakres lat ↕</th>
            </tr>
          </thead>
          <tbody id="genTableBody">
            <!-- Renderowane dynamicznie przez JS -->
          </tbody>
        </table>
      </div>

      <!-- PAGINACJA DOLNA DLA GENEALOGII -->
      <div class="pagination-bar" style="margin-top: 1rem;">
        <div class="pagination-info" id="genPaginationInfoBot">Pokazywanie profili...</div>
        <div class="pagination-controls">
          <button class="page-btn" id="genPrevBtnBot" onclick="prevGenPage()">‹ Poprzednia</button>
          <span class="page-indicator" id="genPageIndicatorBot">1 / 1</span>
          <button class="page-btn" id="genNextBtnBot" onclick="nextGenPage()">Następna ›</button>
          <div class="page-jump">
            <span>Skocz do:</span>
            <input type="number" id="genJumpInputBot" min="1" value="1" onchange="jumpGenPage(this.value)">
            <button class="page-btn" onclick="jumpGenPage()">Idź</button>
          </div>
        </div>
      </div>
    </section>

    <!-- SEKCJA 3: PEŁNA SYNTEZA MONOGRAFICZNA -->
    <section id="monograph-tab" class="tab-content">
      <div class="monograph-content">
__MONOGRAPH_HTML__
      </div>
    </section>

    <!-- SEKCJA 4: KLUCZOWE ODKRYCIA I PRZEŁOMY -->
    <section id="analytics-tab" class="tab-content">
      <div class="analytics-content">
__ANALYTICS_HTML__
      </div>
    </section>

  </main>

  <!-- MODAL SZCZEGÓŁÓW (3 ZAKŁADKI KANONU J40 DLA SKANU / MODAL DLA GENEALOGII) -->
  <div id="detailModal" class="modal">
    <div class="modal-content">
      <div class="modal-header">
        <h3 id="modalTitle">SZCZEGÓŁY</h3>
        <button class="modal-close" onclick="closeModal()">×</button>
      </div>

      <!-- Pasek 3 zakładek modalu skanu (ukrywany w modalu osoby) -->
      <div id="modalTabsBar" class="modal-tabs-bar" style="display: none;">
        <button class="modal-tab-btn active" id="tabBtnMeta" onclick="switchModalTab('meta')">📋 Opis i metadane</button>
        <button class="modal-tab-btn" id="tabBtnTrans" onclick="switchModalTab('trans')">📜 Transkrypcja</button>
        <button class="modal-tab-btn" id="tabBtnLink" onclick="switchModalTab('link')">🔗 Link do oryginału</button>
      </div>

      <div class="modal-body" id="modalBody">
        <!-- Zawartość wstrzykiwana przez JS -->
      </div>
    </div>
  </div>

  <script>
    // DANE ŹRÓDŁOWE J19
    const mainData = __MAIN_DATA_JSON__;
    const genData = __GEN_DATA_JSON__;

    let filteredMain = [...mainData];
    let filteredGen = [...genData];

    let mainCurrentPage = 1;
    const mainPageSize = 25;
    let mainSortCol = 'nr_skanu';
    let mainSortAsc = true;

    let genCurrentPage = 1;
    const genPageSize = 25;
    let genSortCol = 'lp';
    let genSortAsc = true;

    let currentModalScan = null;

    function escapeHtml(text) {
      if (text === null || text === undefined) return '';
      return String(text)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#039;');
    }

    function switchTab(tabId, btn) {
      document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
      document.querySelectorAll('.tab-btn').forEach(el => el.classList.remove('active'));
      const target = document.getElementById(tabId);
      if (target) target.classList.add('active');
      if (btn) btn.classList.add('active');
      if (tabId === 'main-tab') renderMainTable();
      if (tabId === 'genealogy-tab') renderGenTable();
      if (typeof window.scrollTo === 'function') window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    // FILTROWANIE I RENDEROWANIE TABELI GŁÓWNEJ
    function filterMainData() {
      const q = (document.getElementById('mainSearchInput').value || '').toLowerCase().trim();
      const cat = document.getElementById('mainCategoryFilter').value;
      const cent = document.getElementById('mainCenturyFilter').value;

      filteredMain = mainData.filter(d => {
        if (cat && d.kategoria !== cat) return false;
        if (cent && (!d.data_rok || !d.data_rok.includes(cent))) return false;
        if (!q) return true;
        const opis = d.opis_pozycji || d.opis_sprawy || '';
        const kwoty = d.kwoty_miary || d.kwoty_podatki || '';
        return (
          String(d.nr_skanu).includes(q) ||
          (d.strona_pagina && d.strona_pagina.toLowerCase().includes(q)) ||
          (d.data_rok && d.data_rok.toLowerCase().includes(q)) ||
          (d.osoby_podmioty && d.osoby_podmioty.toLowerCase().includes(q)) ||
          (d.kategoria && d.kategoria.toLowerCase().includes(q)) ||
          opis.toLowerCase().includes(q) ||
          kwoty.toLowerCase().includes(q) ||
          (d.transkrypcja && d.transkrypcja.toLowerCase().includes(q))
        );
      });

      mainCurrentPage = 1;
      renderMainTable();
    }

    function resetMainFilters() {
      document.getElementById('mainSearchInput').value = '';
      document.getElementById('mainCategoryFilter').value = '';
      document.getElementById('mainCenturyFilter').value = '';
      filteredMain = [...mainData];
      mainCurrentPage = 1;
      renderMainTable();
    }

    function sortMainTable(col) {
      if (mainSortCol === col) {
        mainSortAsc = !mainSortAsc;
      } else {
        mainSortCol = col;
        mainSortAsc = true;
      }
      filteredMain.sort((a, b) => {
        let vA = a[col], vB = b[col];
        if (col === 'nr_skanu') {
          vA = parseInt(vA) || 0;
          vB = parseInt(vB) || 0;
        } else {
          vA = String(vA || '').toLowerCase();
          vB = String(vB || '').toLowerCase();
        }
        if (vA < vB) return mainSortAsc ? -1 : 1;
        if (vA > vB) return mainSortAsc ? 1 : -1;
        return 0;
      });
      renderMainTable();
    }

    function renderMainTable() {
      const tbody = document.getElementById('mainTableBody');
      if (!tbody) return;
      const total = filteredMain.length;
      const totalPages = Math.ceil(total / mainPageSize) || 1;
      if (mainCurrentPage > totalPages) mainCurrentPage = totalPages;

      const start = (mainCurrentPage - 1) * mainPageSize;
      const end = Math.min(start + mainPageSize, total);
      const pageData = filteredMain.slice(start, end);

      const infoText = total > 0
        ? `Wyświetlanie ${start + 1}–${end} z ${total} wpisów (Strona ${mainCurrentPage} z ${totalPages})`
        : 'Brak wyników wyszukiwania';
      const pageText = `${mainCurrentPage} / ${totalPages}`;

      ['mainPaginationInfo', 'mainPaginationInfoBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.innerText = infoText;
      });
      ['mainPageIndicator', 'mainPageIndicatorBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.innerText = pageText;
      });
      ['mainJumpInput', 'mainJumpInputBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) { el.max = totalPages; el.value = mainCurrentPage; }
      });
      ['mainPrevBtn', 'mainPrevBtnBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.disabled = (mainCurrentPage <= 1);
      });
      ['mainNextBtn', 'mainNextBtnBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.disabled = (mainCurrentPage >= totalPages);
      });

      if (pageData.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" style="text-align:center; padding:2rem; color:var(--text-muted);">Brak wyników spełniających kryteria.</td></tr>';
        return;
      }

      let html = '';
      pageData.forEach(r => {
        const opis = r.opis_pozycji || r.opis_sprawy || '';
        const kwoty = r.kwoty_miary || r.kwoty_podatki || '—';
        html += `
          <tr onclick="openMainModal(${r.nr_skanu})">
            <td><span class="badge-scan">#${r.nr_skanu}</span></td>
            <td>${escapeHtml(r.strona_pagina)}</td>
            <td><span class="badge-years">${escapeHtml(r.data_rok)}</span></td>
            <td>${escapeHtml(r.osoby_podmioty || '—')}</td>
            <td><span class="badge-role">${escapeHtml(r.kategoria)}</span></td>
            <td>${escapeHtml(opis)}</td>
            <td style="font-family:'JetBrains Mono', monospace; font-size:0.85rem; color:var(--gold-primary);">${escapeHtml(kwoty)}</td>
          </tr>
        `;
      });
      tbody.innerHTML = html;
    }

    function prevMainPage() { if (mainCurrentPage > 1) { mainCurrentPage--; renderMainTable(); } }
    function nextMainPage() { const totalPages = Math.ceil(filteredMain.length / mainPageSize) || 1; if (mainCurrentPage < totalPages) { mainCurrentPage++; renderMainTable(); } }
    function jumpMainPage(val) {
      let p = parseInt(val, 10);
      if (isNaN(p)) {
        const el = document.getElementById('mainJumpInput') || document.getElementById('mainJumpInputBot');
        if (el) p = parseInt(el.value, 10);
      }
      const totalPages = Math.ceil(filteredMain.length / mainPageSize) || 1;
      if (p >= 1 && p <= totalPages) {
        mainCurrentPage = p;
        renderMainTable();
      }
    }

    // FILTROWANIE I RENDEROWANIE TABELI GENEALOGICZNEJ
    function filterGenData() {
      const q = (document.getElementById('genSearchInput').value || '').toLowerCase().trim();
      const role = document.getElementById('genRoleFilter').value;
      const dist = document.getElementById('genDistrictFilter').value;

      filteredGen = genData.filter(d => {
        if (role && (!d.funkcja || !d.funkcja.includes(role))) return false;
        if (dist && (!d.miejsce || !d.miejsce.includes(dist))) return false;
        if (!q) return true;
        return (
          (d.nazwisko && d.nazwisko.toLowerCase().includes(q)) ||
          (d.imie && d.imie.toLowerCase().includes(q)) ||
          (d.wariant_nazwiska && d.wariant_nazwiska.toLowerCase().includes(q)) ||
          (d.miejsce && d.miejsce.toLowerCase().includes(q)) ||
          (d.funkcja && d.funkcja.toLowerCase().includes(q)) ||
          (d.skany_roboczo && d.skany_roboczo.toLowerCase().includes(q))
        );
      });

      genCurrentPage = 1;
      renderGenTable();
    }

    function resetGenFilters() {
      document.getElementById('genSearchInput').value = '';
      document.getElementById('genRoleFilter').value = '';
      document.getElementById('genDistrictFilter').value = '';
      filteredGen = [...genData];
      genCurrentPage = 1;
      renderGenTable();
    }

    function sortGenTable(col) {
      if (genSortCol === col) {
        genSortAsc = !genSortAsc;
      } else {
        genSortCol = col;
        genSortAsc = true;
      }
      filteredGen.sort((a, b) => {
        let vA = a[col], vB = b[col];
        if (col === 'lp') {
          vA = parseInt(vA) || 0;
          vB = parseInt(vB) || 0;
        } else {
          vA = String(vA || '').toLowerCase();
          vB = String(vB || '').toLowerCase();
        }
        if (vA < vB) return genSortAsc ? -1 : 1;
        if (vA > vB) return genSortAsc ? 1 : -1;
        return 0;
      });
      renderGenTable();
    }

    function renderGenTable() {
      const tbody = document.getElementById('genTableBody');
      if (!tbody) return;
      const total = filteredGen.length;
      const totalPages = Math.ceil(total / genPageSize) || 1;
      if (genCurrentPage > totalPages) genCurrentPage = totalPages;

      const start = (genCurrentPage - 1) * genPageSize;
      const end = Math.min(start + genPageSize, total);
      const pageData = filteredGen.slice(start, end);

      const infoText = total > 0
        ? `Wyświetlanie ${start + 1}–${end} z ${total} profili (Strona ${genCurrentPage} z ${totalPages})`
        : 'Brak wyników w słowniku';
      const pageText = `${genCurrentPage} / ${totalPages}`;

      ['genPaginationInfo', 'genPaginationInfoBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.innerText = infoText;
      });
      ['genPageIndicator', 'genPageIndicatorBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.innerText = pageText;
      });
      ['genJumpInput', 'genJumpInputBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) { el.max = totalPages; el.value = genCurrentPage; }
      });
      ['genPrevBtn', 'genPrevBtnBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.disabled = (genCurrentPage <= 1);
      });
      ['genNextBtn', 'genNextBtnBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.disabled = (genCurrentPage >= totalPages);
      });

      if (pageData.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" style="text-align:center; padding:2rem; color:var(--text-muted);">Brak wyników spełniających kryteria.</td></tr>';
        return;
      }

      let html = '';
      pageData.forEach(p => {
        let surnameDisplay = `<strong>${escapeHtml(p.nazwisko)}</strong>`;
        if (p.wariant_nazwiska) {
          surnameDisplay += `<br/><span class="badge-variant">wariant: ${escapeHtml(p.wariant_nazwiska)}</span>`;
        }

        html += `
          <tr onclick="openGenModal(${p.lp})">
            <td style="font-family:'JetBrains Mono', monospace; color:var(--text-muted);">${p.lp}</td>
            <td>${surnameDisplay}</td>
            <td>${escapeHtml(p.imie || '—')}</td>
            <td><span class="badge-district">${escapeHtml(p.miejsce || 'Kraśnik')}</span></td>
            <td>${escapeHtml(p.funkcja || 'Mieszkaniec')}</td>
            <td><span class="badge-scan">${escapeHtml(p.skany_roboczo)}</span></td>
            <td style="font-family:'JetBrains Mono', monospace;">${escapeHtml(p.zakres_lat || '')}</td>
          </tr>
        `;
      });
      tbody.innerHTML = html;
    }

    function prevGenPage() { if (genCurrentPage > 1) { genCurrentPage--; renderGenTable(); } }
    function nextGenPage() { const totalPages = Math.ceil(filteredGen.length / genPageSize) || 1; if (genCurrentPage < totalPages) { genCurrentPage++; renderGenTable(); } }
    function jumpGenPage(val) {
      let p = parseInt(val, 10);
      if (isNaN(p)) {
        const el = document.getElementById('genJumpInput') || document.getElementById('genJumpInputBot');
        if (el) p = parseInt(el.value, 10);
      }
      const totalPages = Math.ceil(filteredGen.length / genPageSize) || 1;
      if (p >= 1 && p <= totalPages) {
        genCurrentPage = p;
        renderGenTable();
      }
    }

    // MODAL SKANU (3 ZAKŁADKI KANONU J40 — IDENTYCZNY Z J16)
    function openMainModal(scanNr) {
      const item = mainData.find(d => parseInt(d.nr_skanu) === parseInt(scanNr));
      if (!item) return;

      currentModalScan = item;
      document.getElementById('modalTitle').innerText = `SKAN #${item.nr_skanu} (${item.strona_pagina || ''}) – ${item.data_rok || ''}`.toUpperCase();

      const tabsBar = document.getElementById('modalTabsBar');
      if (tabsBar) tabsBar.style.display = 'flex';

      const transFormatted = item.transkrypcja
        ? escapeHtml(item.transkrypcja)
        : '<em style="color:#94a3b8;">Brak transkrypcji tekstowej dla tego skanu.</em>';
      const opis = item.opis_pozycji || item.opis_sprawy || '—';
      const kwoty = item.kwoty_miary || item.kwoty_podatki || 'Brak danych finansowych';
      const linkUrl = item.link_swa || item.link_archiwum || 'https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934';

      document.getElementById('modalBody').innerHTML = `
        <div id="modalTabContentMeta" class="modal-tab-content">
          <div class="modal-section">
            <div class="modal-section-title">Identyfikacja archiwalna i kodykologiczna</div>
            <div><strong>Jednostka:</strong> AP Lublin, Akta miasta Kraśnika, sygn. 35/40/0/1/20 (dawny Tom 9 / mikr. 110358)</div>
            <div><strong>Oznaczenie skanu:</strong> Skan #${item.nr_skanu} &nbsp;|&nbsp; <strong>Paginacja oryginalna:</strong> ${escapeHtml(item.strona_pagina)}</div>
            <div><strong>Datacja zapisu:</strong> <span class="badge-years">${escapeHtml(item.data_rok)}</span> &nbsp;|&nbsp; <strong>Kategoria:</strong> <span class="badge-role">${escapeHtml(item.kategoria)}</span></div>
          </div>

          <div class="modal-section">
            <div class="modal-section-title">Regest i opis historyczno-dyplomatyczny</div>
            <div style="font-size:0.95rem; line-height:1.6; color:#e2e8f0; background:#0f172a; padding:0.85rem; border-radius:6px; border:1px solid var(--border);">
              ${escapeHtml(opis)}
            </div>
          </div>

          <div class="modal-section">
            <div class="modal-section-title">Występujące osoby, instytucje i urzędy</div>
            <div style="font-size:0.9rem; line-height:1.6; color:#cbd5e1;">
              ${escapeHtml(item.osoby_podmioty || 'Brak danych')}
            </div>
          </div>

          <div class="modal-section">
            <div class="modal-section-title">Wymiary finansowe, taksy i jednostki monetarne</div>
            <div style="font-family:'JetBrains Mono', monospace; font-size:0.9rem; color:var(--gold-primary);">
              ${escapeHtml(kwoty)}
            </div>
          </div>
        </div>

        <div id="modalTabContentTrans" class="modal-tab-content" style="display:none;">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.75rem;">
            <span style="font-size:0.85rem; color:var(--text-muted);">Transkrypcja dyplomatyczna in extenso z aparatem krytycznym i kodykologicznym</span>
            ${item.transkrypcja ? '<button class="btn-copy-trans" onclick="copyTranscription()">📋 Kopiuj transkrypcję</button>' : ''}
          </div>
          <div class="transcription-box" id="transcriptionText">${transFormatted}</div>
        </div>

        <div id="modalTabContentLink" class="modal-tab-content" style="display:none;">
          <div class="modal-section">
            <div class="modal-section-title">Dostęp do skanu cyfrowego w zasobie Archiwum Państwowego</div>
            <p style="color:#cbd5e1; font-size:0.9rem; margin-bottom:1rem;">
              Oryginalny skan w pełnej rozdzielczości dostępny jest w państwowym portalu <strong>SzukajwArchiwach.gov.pl</strong> w zespole <em>35/40/0 Akta miasta Kraśnika</em>.
            </p>
            <div style="background:#0f172a; padding:1rem; border-radius:6px; border:1px solid var(--border); word-break:break-all; font-family:'JetBrains Mono', monospace; font-size:0.85rem; margin-bottom:1rem; font-weight:700; color:#f8fafc;">
              ${escapeHtml(linkUrl)}
            </div>
            <p style="color:#94a3b8; font-size:0.85rem; margin-bottom:1rem;">
              Instrukcja: Aby wyświetlić skan #${item.nr_skanu}, kliknij poniższy przycisk, przejdź do zakładki <strong>„Skany”</strong> w serwisie archiwalnym i wybierz skan numer <strong>${item.nr_skanu}</strong>.
            </p>
            <div style="display:flex; gap:10px; flex-wrap:wrap;">
              <a href="${escapeHtml(linkUrl)}" target="_blank" rel="noopener" class="btn btn-gold" style="display:inline-flex; align-items:center; gap:0.5rem; text-decoration:none; padding:0.65rem 1.25rem; font-weight:700;">
                🌐 Otwórz Skan #${item.nr_skanu} w Szukaj w Archiwach
              </a>
              <a href="https://www.szukajwarchiwach.gov.pl/zespol/-/zespol/1890" target="_blank" rel="noopener" class="btn" style="display:inline-flex; align-items:center; gap:0.5rem; text-decoration:none; padding:0.65rem 1.1rem; background:rgba(255,255,255,0.05); border:1px solid var(--border); color:#e2e8f0;">
                📁 Zespół 35/40/0 (Akta m. Kraśnika)
              </a>
            </div>
          </div>
        </div>
      `;

      switchModalTab('meta');
      document.getElementById('detailModal').style.display = 'block';
    }

    // MODAL GENEALOGICZNY (PROFIL MIESZKAŃCA — IDENTYCZNY Z J16)
    function openGenModal(lp) {
      currentModalScan = null;
      const tabsBar = document.getElementById('modalTabsBar');
      if (tabsBar) tabsBar.style.display = 'none';

      const p = genData.find(d => parseInt(d.lp) === parseInt(lp));
      if (!p) return;

      const imieStr = p.imie || '';
      const funkcjaStr = p.funkcja || 'Mieszkaniec';
      const isWidow = imieStr.endsWith('owa') || imieStr.includes('Wdowa') || funkcjaStr.toLowerCase().includes('wdowa');
      const mentions = p.liczba_wystapien || (p.wystapienia ? p.wystapienia.length : 1);

      let occsHtml = '';
      if (p.wystapienia && p.wystapienia.length > 0) {
        occsHtml = `
          <table class="occs-table">
            <thead>
              <tr>
                <th style="width:14%;">Skan</th>
                <th style="width:16%;">Rok</th>
                <th style="width:34%;">Zapis w rękopisie</th>
                <th style="width:36%;">Podatek / Rola / Kontekst</th>
              </tr>
            </thead>
            <tbody>
              ${p.wystapienia.map(o => `
                <tr>
                  <td style="font-family:'JetBrains Mono', monospace; font-weight:700; color:var(--gold-primary);"><a href="javascript:void(0)" onclick="closeModal(); setTimeout(() => openMainModal(${parseInt(o.skan)}), 150);" class="badge-scan" style="text-decoration:none; cursor:pointer;">#${o.skan}</a></td>
                  <td style="font-family:'JetBrains Mono', monospace;">${escapeHtml(o.rok)}</td>
                  <td style="font-style:italic;"><strong>${escapeHtml(o.zapis_oryginalny || (imieStr + ' ' + p.nazwisko))}</strong></td>
                  <td>${escapeHtml(o.kwota_ctx || o.rola || '—')}</td>
                </tr>
              `).join('')}
            </tbody>
          </table>
        `;
      }

      document.getElementById('modalTitle').innerText = `${imieStr} ${p.nazwisko} (${p.miejsce || 'Kraśnik'})`.toUpperCase();
      document.getElementById('modalBody').innerHTML = `
        <div class="modal-section">
          <div class="modal-section-title">Dane biograficzne i status społeczno-prawny</div>
          <div style="font-size:1.05rem; margin-bottom:0.5rem;">
            <strong>${escapeHtml(imieStr)} ${escapeHtml(p.nazwisko)}</strong>
            &nbsp;•&nbsp; <span class="badge-district">${escapeHtml(p.miejsce || 'Kraśnik')}</span>
            &nbsp;•&nbsp; <span class="badge-role ${isWidow ? 'badge-widow' : ''}">${escapeHtml(funkcjaStr)}</span>
          </div>
          <div style="font-size:0.88rem; color:var(--text-muted);">
            Zakres poświadczeń w księdze: <strong>${escapeHtml(p.zakres_lat || '—')}</strong> &nbsp;|&nbsp; Łączna liczba wzmianek źródłowych: <strong>${mentions}</strong>
          </div>
          ${p.wariant_nazwiska ? `
            <div style="background:#1e293b; border-left:3px solid var(--gold-primary); padding:0.6rem 0.85rem; border-radius:4px; margin-top:0.75rem; font-size:0.88rem; color:#e2e8f0;">
              <strong style="color:var(--gold-primary);">💡 Lekcje i warianty zapisu w rękopisie:</strong> ${escapeHtml(p.wariant_nazwiska)}
              <div style="font-size:0.78rem; color:#94a3b8; margin-top:3px;">Wpisanie dowolnej z tych form w wyszukiwarce natychmiast filtruje ten profil (zasada 1 osoba = 1 rekord).</div>
            </div>
          ` : ''}
        </div>

        ${p.notatka_biograficzna ? `
          <div class="modal-section">
            <div class="modal-section-title">Notatka biograficzna i rola historyczna</div>
            <div style="font-size:0.92rem; line-height:1.6; color:#e2e8f0; background:#0f172a; padding:0.85rem; border-radius:6px; border:1px solid var(--border);">
              ${escapeHtml(p.notatka_biograficzna)}
            </div>
          </div>
        ` : ''}

        <div class="modal-section">
          <div class="modal-section-title">Poświadczenia źródłowe w jednostce (kliknij skan aby otworzyć)</div>
          ${occsHtml}
        </div>
      `;

      document.getElementById('detailModal').style.display = 'block';
    }

    function switchModalTab(tabKey) {
      const tabs = ['meta', 'trans', 'link'];
      tabs.forEach(t => {
        const btn = document.getElementById('tabBtn' + t.charAt(0).toUpperCase() + t.slice(1));
        const pane = document.getElementById('modalTabContent' + t.charAt(0).toUpperCase() + t.slice(1));
        if (btn) btn.classList.toggle('active', t === tabKey);
        if (pane) pane.style.display = (t === tabKey) ? 'block' : 'none';
      });
    }

    function closeModal() {
      document.getElementById('detailModal').style.display = 'none';
      currentModalScan = null;
    }

    window.onclick = function(event) {
      const modal = document.getElementById('detailModal');
      if (event.target === modal) {
        closeModal();
      }
    };

    function copyTranscription() {
      if (!currentModalScan || !currentModalScan.transkrypcja) return;
      navigator.clipboard.writeText(currentModalScan.transkrypcja).then(() => {
        const btn = document.querySelector('.btn-copy-trans');
        if (btn) {
          const orig = btn.innerText;
          btn.innerText = '✅ Skopiowano do schowka!';
          setTimeout(() => { btn.innerText = orig; }, 2000);
        }
      }).catch(err => {
        console.error('Błąd kopiowania:', err);
      });
    }

    function downloadBlob(content, filename, contentType) {
      const blob = new Blob([content], { type: contentType });
      const url = URL.createObjectURL(blob);
      const pom = document.createElement('a');
      pom.href = url;
      pom.setAttribute('download', filename);
      pom.click();
      URL.revokeObjectURL(url);
    }

    function exportMainCSV() {
      const headers = ['Nr skanu', 'Paginacja', 'Datacja', 'Kategoria', 'Opis / Regest', 'Osoby / Podmioty', 'Kwoty / Miary'];
      let csv = "\\ufeff" + headers.join(';') + "\\r\\n";
      filteredMain.forEach(r => {
        const opis = r.opis_pozycji || r.opis_sprawy || '';
        const kwoty = r.kwoty_miary || r.kwoty_podatki || '';
        const row = [r.nr_skanu, r.strona_pagina, r.data_rok, r.kategoria, opis, r.osoby_podmioty, kwoty]
          .map(val => `"${String(val || '').replace(/"/g, '""')}"`)
          .join(';');
        csv += row + "\\r\\n";
      });
      downloadBlob(csv, 'krasnik_j18_indeks_skanow.csv', 'text/csv;charset=utf-8;');
    }

    function exportGenCSV() {
      const headers = ['Lp', 'Nazwisko', 'Imię', 'Miejsce', 'Funkcja społeczna / zawód', 'Skany źródłowe', 'Zakres lat', 'Liczba wzmianek', 'Warianty nazwiska'];
      let csv = "\\ufeff" + headers.join(';') + "\\r\\n";
      filteredGen.forEach(p => {
        const row = [
          p.lp,
          p.nazwisko,
          p.imie,
          p.miejsce,
          p.funkcja || '',
          p.skany_roboczo || '',
          p.zakres_lat,
          p.liczba_wystapien || 1,
          p.wariant_nazwiska || ''
        ].map(val => `"${String(val || '').replace(/"/g, '""')}"`)
          .join(';');
        csv += row + "\\r\\n";
      });
      downloadBlob(csv, 'krasnik_j18_slownik_genealogiczny.csv', 'text/csv;charset=utf-8;');
    }

    // DYNAMIC COUNTERS & INITIAL RENDER
    if (document.getElementById('mainTabBadge')) document.getElementById('mainTabBadge').innerText = mainData.length;
    if (document.getElementById('kpiMainCount')) document.getElementById('kpiMainCount').innerText = mainData.length;
    if (document.getElementById('genTabBadge')) document.getElementById('genTabBadge').innerText = genData.length;
    if (document.getElementById('kpiGenCount')) document.getElementById('kpiGenCount').innerText = genData.length;
    if (document.getElementById('genStatCount')) document.getElementById('genStatCount').innerText = genData.length;
    const totalMentionsCalc = genData.reduce((acc, p) => acc + (p.liczba_wystapien || (p.wystapienia ? p.wystapienia.length : 1)), 0);
    if (document.getElementById('genMentionsCount')) document.getElementById('genMentionsCount').innerText = totalMentionsCalc;

    const catSelect = document.getElementById('mainCategoryFilter');
    if (catSelect) {
      const categories = [...new Set(mainData.map(d => d.kategoria))].filter(Boolean).sort();
      categories.forEach(cat => {
        const opt = document.createElement('option');
        opt.value = cat;
        opt.innerText = cat;
        catSelect.appendChild(opt);
      });
    }

    const roleSelect = document.getElementById('genRoleFilter');
    if (roleSelect) {
      const roles = [...new Set(genData.map(d => d.funkcja))].filter(Boolean).sort();
      roles.forEach(role => {
        const opt = document.createElement('option');
        opt.value = role;
        opt.innerText = role;
        roleSelect.appendChild(opt);
      });
    }

    const distSelect = document.getElementById('genDistrictFilter');
    if (distSelect) {
      const dists = [...new Set(genData.map(d => d.miejsce))].filter(Boolean).sort();
      dists.forEach(d => {
        const opt = document.createElement('option');
        opt.value = d;
        opt.innerText = d;
        distSelect.appendChild(opt);
      });
    }

    renderMainTable();
    renderGenTable();
  </script>
</body>
</html>
"""
    .replace("__HEAD_PART__", head_part)
    .replace("__MAIN_COUNT__", str(len(main_data)))
    .replace("__GEN_COUNT__", str(len(gen_data)))
    .replace("__TOTAL_MENTIONS__", str(total_mentions))
    .replace("__MONOGRAPH_HTML__", monograph_html)
    .replace("__ANALYTICS_HTML__", analytics_html)
    .replace("__MAIN_DATA_JSON__", main_data_json)
    .replace("__GEN_DATA_JSON__", gen_data_json)
)

output_path = '/home/ubuntu/workspace/Gen/krasnik_j21_kompendium_calosc.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_template)

print(f"Generated {output_path} successfully ({len(html_template)} bytes).")
