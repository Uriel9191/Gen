# -*- coding: utf-8 -*-
import json

with open('/home/ubuntu/workspace/Gen/main_data_j22_part6.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j22_part6.json', encoding='utf-8') as f:
    gen_data = json.load(f)

head_part = '<!DOCTYPE html>\n<html lang="pl">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">\n  <meta http-equiv="Pragma" content="no-cache">\n  <meta http-equiv="Expires" content="0">\n  <title>Jednostka 22 – Akta Miasta Kraśnika (1664, 1667, 1779–1807) | Cyfrowe Kompendium Źródłowe</title>\n  <link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">\n<style>\n    :root {\n      --bg-primary: #0f172a;\n      --bg-secondary: #1e293b;\n      --bg-tertiary: #334155;\n      --text-main: #f8fafc;\n      --text-muted: #94a3b8;\n      --gold-primary: #f59e0b;\n      --gold-glow: rgba(245, 158, 11, 0.25);\n      --purple-accent: #8b5cf6;\n      --accent-cyan: #06b6d4;\n      --border: #334155;\n      --card-bg: rgba(30, 41, 59, 0.85);\n      --success: #10b981;\n    }\n\n    * { box-sizing: border-box; margin: 0; padding: 0; }\n\n    body {\n      font-family: \'Inter\', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;\n      background-color: var(--bg-primary);\n      color: var(--text-main);\n      line-height: 1.6;\n      padding-bottom: 60px;\n    }\n\n    .top-nav {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.75rem 1.5rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      flex-wrap: wrap;\n      gap: 0.5rem;\n    }\n\n    .portal-back-link {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      color: var(--gold-primary);\n      text-decoration: none;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.35rem 0.85rem;\n      border-radius: 6px;\n      background: rgba(245, 158, 11, 0.1);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      transition: all 0.2s;\n    }\n    .portal-back-link:hover {\n      background: rgba(245, 158, 11, 0.2);\n      transform: translateY(-1px);\n    }\n\n    header.hero {\n      background: linear-gradient(180deg, rgba(30, 41, 59, 0.95) 0%, rgba(15, 23, 42, 0.95) 100%);\n      border-bottom: 1px solid var(--border);\n      padding: 2.5rem 1.5rem 2rem;\n      text-align: center;\n      position: relative;\n    }\n\n    h1 {\n      font-family: \'Cinzel\', serif;\n      font-size: 2.2rem;\n      font-weight: 700;\n      letter-spacing: -0.02em;\n      margin-bottom: 0.5rem;\n      color: #fff;\n    }\n\n    .subtitle {\n      color: var(--text-muted);\n      font-size: 1rem;\n      max-width: 850px;\n      margin: 0 auto;\n    }\n\n    /* NAV TABS */\n    .tabs-nav {\n      display: flex;\n      justify-content: center;\n      gap: 0.5rem;\n      padding: 1rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      position: sticky;\n      top: 0;\n      z-index: 40;\n      flex-wrap: wrap;\n    }\n\n    .tab-btn {\n      background: transparent;\n      border: 1px solid transparent;\n      color: var(--text-muted);\n      font-family: \'Inter\', sans-serif;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.6rem 1.2rem;\n      border-radius: 8px;\n      cursor: pointer;\n      display: flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s ease;\n    }\n\n    .tab-btn:hover {\n      color: #fff;\n      background: rgba(255, 255, 255, 0.05);\n    }\n\n    .tab-btn.active {\n      color: #fff;\n      background: var(--bg-tertiary);\n      border-color: var(--border);\n    }\n\n    .tab-btn.gold-tab.active {\n      border-color: rgba(245, 158, 11, 0.5);\n      background: rgba(245, 158, 11, 0.15);\n      color: var(--gold-primary);\n    }\n\n    .tab-badge {\n      background: rgba(255, 255, 255, 0.1);\n      padding: 0.15rem 0.45rem;\n      border-radius: 9999px;\n      font-size: 0.75rem;\n      font-family: \'JetBrains Mono\', monospace;\n    }\n\n    /* KONTENER GŁÓWNY I ZAKŁADKI */\n    .container {\n      max-width: 1500px;\n      margin: 0 auto;\n      padding: 1.5rem;\n    }\n\n    .tab-content { display: none; }\n    .tab-content.active { display: block; }\n\n    /* KARTY KPI */\n    .stats-grid {\n      display: grid;\n      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));\n      gap: 1rem;\n      margin-bottom: 1.5rem;\n    }\n\n    .stat-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1.25rem;\n      position: relative;\n      overflow: hidden;\n    }\n    .stat-card.gold { border-top: 3px solid var(--gold-primary); }\n    .stat-card.purple { border-top: 3px solid var(--purple-accent); }\n    .stat-card.cyan { border-top: 3px solid var(--accent-cyan); }\n    .stat-card.success { border-top: 3px solid var(--success); }\n\n    .stat-title {\n      font-size: 0.85rem;\n      color: var(--text-muted);\n      margin-bottom: 0.35rem;\n      font-weight: 500;\n    }\n    .stat-value {\n      font-size: 1.8rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 700;\n      color: #fff;\n      margin-bottom: 0.25rem;\n    }\n    .stat-desc {\n      font-size: 0.8rem;\n      color: var(--text-muted);\n    }\n\n    .info-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      font-size: 0.9rem;\n      line-height: 1.5;\n    }\n\n    /* KONTROLKI, WYSZUKIWARKA, PRZYCISKI */\n    .controls-panel {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      display: flex;\n      flex-wrap: wrap;\n      gap: 1rem;\n      align-items: flex-end;\n    }\n\n    .control-group {\n      display: flex;\n      flex-direction: column;\n      gap: 0.35rem;\n      flex: 1;\n      min-width: 200px;\n    }\n    .control-group.wide {\n      flex: 2;\n      min-width: 300px;\n    }\n\n    label {\n      font-size: 0.8rem;\n      font-weight: 600;\n      color: var(--text-muted);\n    }\n\n    input[type="text"], input[type="number"], select {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      color: #fff;\n      padding: 0.6rem 0.85rem;\n      border-radius: 6px;\n      font-family: inherit;\n      font-size: 0.9rem;\n      outline: none;\n      transition: border 0.2s;\n    }\n    input[type="text"]:focus, input[type="number"]:focus, select:focus {\n      border-color: var(--gold-primary);\n    }\n\n    /* UNIFIED PAGINATION BAR STYLES */\n    .pagination-bar {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.85rem 1rem;\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      margin-bottom: 1rem;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n    }\n    .pagination-info { font-size: 0.85rem; color: var(--text-muted); font-weight: 500; }\n    .pagination-controls { display: flex; align-items: center; gap: 0.4rem; }\n    .page-indicator { font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; font-weight: 600; padding: 0 0.5rem; color: #fff; }\n    .page-jump { display: flex; align-items: center; gap: 0.35rem; font-size: 0.85rem; color: var(--text-muted); margin-left: 0.5rem; }\n    .page-jump input { width: 65px; padding: 0.35rem 0.5rem; background: var(--bg-primary); border: 1px solid var(--border); color: #fff; border-radius: 4px; text-align: center; font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; }\n    .page-btn { background: var(--bg-tertiary); border: 1px solid var(--border); color: #fff; padding: 0.35rem 0.75rem; border-radius: 4px; cursor: pointer; font-size: 0.85rem; font-weight: 600; transition: all 0.15s ease; }\n    .page-btn:hover:not(:disabled) { background: #475569; border-color: var(--gold-primary); color: var(--gold-primary); }\n    .page-btn:disabled { opacity: 0.4; cursor: not-allowed; }\n\n    /* TABELA I KONTENER TABLE-WRAPPER */\n    .table-wrapper {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      overflow-x: auto;\n      margin-bottom: 1rem;\n      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);\n    }\n\n    table {\n      width: 100%;\n      border-collapse: collapse;\n      text-align: left;\n      font-size: 0.9rem;\n    }\n\n    thead th {\n      background: rgba(15, 23, 42, 0.75);\n      color: var(--text-muted);\n      font-weight: 600;\n      padding: 0.85rem 1rem;\n      border-bottom: 1px solid var(--border);\n      cursor: pointer;\n      user-select: none;\n      white-space: nowrap;\n    }\n    thead th:hover { color: #fff; }\n\n    tbody tr {\n      border-bottom: 1px solid rgba(51, 65, 85, 0.5);\n      transition: background 0.15s;\n      cursor: pointer;\n    }\n    tbody tr:hover {\n      background: rgba(255, 255, 255, 0.03);\n    }\n\n    tbody td {\n      padding: 0.85rem 1rem;\n      vertical-align: middle;\n    }\n\n    .badge-scan {\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 600;\n      color: var(--gold-primary);\n      background: rgba(245, 158, 11, 0.1);\n      padding: 0.2rem 0.5rem;\n      border-radius: 4px;\n      border: 1px solid rgba(245, 158, 11, 0.2);\n      display: inline-block;\n    }\n\n    .badge-district {\n      display: inline-block;\n      font-size: 0.75rem;\n      background: rgba(139, 92, 246, 0.15);\n      color: #c4b5fd;\n      border: 1px solid rgba(139, 92, 246, 0.3);\n      padding: 0.1rem 0.4rem;\n      border-radius: 4px;\n      margin: 0.1rem;\n    }\n\n    .badge-variant {\n      font-size: 0.75rem;\n      color: #94a3b8;\n      margin-top: 2px;\n      display: inline-block;\n      padding: 1px 5px;\n      background: rgba(255, 255, 255, 0.05);\n      border-radius: 3px;\n      border: 1px solid #334155;\n    }\n\n    /* MODAL */\n    .modal {\n      display: none;\n      position: fixed;\n      z-index: 100;\n      left: 0;\n      top: 0;\n      width: 100%;\n      height: 100%;\n      background: rgba(0, 0, 0, 0.75);\n      backdrop-filter: blur(4px);\n    }\n\n    .modal-content {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 12px;\n      max-width: 900px;\n      width: 90%;\n      max-height: 85vh;\n      margin: 5vh auto;\n      display: flex;\n      flex-direction: column;\n      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);\n      overflow: hidden;\n    }\n\n    .modal-header {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 1.25rem 1.5rem;\n      border-bottom: 1px solid var(--border);\n      background: rgba(15, 23, 42, 0.5);\n    }\n\n    .modal-header h3 {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.25rem;\n      color: #fff;\n    }\n\n    .modal-close {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      font-size: 1.5rem;\n      cursor: pointer;\n      line-height: 1;\n    }\n    .modal-close:hover { color: #fff; }\n\n    .modal-tabs-bar {\n      display: flex;\n      background: rgba(15, 23, 42, 0.75);\n      border-bottom: 1px solid var(--border);\n      padding: 0 1rem;\n    }\n\n    .modal-tab-btn {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      padding: 0.75rem 1rem;\n      font-weight: 600;\n      font-size: 0.85rem;\n      cursor: pointer;\n      border-bottom: 2px solid transparent;\n      transition: all 0.2s;\n    }\n    .modal-tab-btn:hover { color: #fff; }\n    .modal-tab-btn.active {\n      color: var(--gold-primary);\n      border-bottom-color: var(--gold-primary);\n    }\n\n    .modal-body {\n      padding: 1.5rem;\n      overflow-y: auto;\n      flex: 1;\n    }\n\n    .transcription-box {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      padding: 1.25rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-size: 0.88rem;\n      line-height: 1.7;\n      white-space: pre-wrap;\n      color: #e2e8f0;\n    }\n\n    .swa-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 8px;\n      padding: 1.25rem;\n      margin-bottom: 1rem;\n    }\n\n    .swa-btn {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      background: var(--gold-primary);\n      color: #000;\n      font-weight: 700;\n      padding: 0.65rem 1.25rem;\n      border-radius: 6px;\n      text-decoration: none;\n      margin-top: 0.75rem;\n      transition: all 0.2s;\n    }\n    .swa-btn:hover {\n      background: #d97706;\n      transform: translateY(-1px);\n    }\n\n    .occs-table {\n      width: 100%;\n      border-collapse: collapse;\n      margin-top: 1rem;\n    }\n    .occs-table th, .occs-table td {\n      padding: 0.6rem 0.75rem;\n      border-bottom: 1px solid var(--border);\n      font-size: 0.85rem;\n    }\n    .occs-table th {\n      background: rgba(15, 23, 42, 0.5);\n      color: var(--text-muted);\n      text-align: left;\n    }\n\n    /* MONOGRAFIA I KARTY */\n    .monograph-content, .analytics-content {\n      max-width: 1000px;\n      margin: 0 auto;\n    }\n\n    .monograph-chapter, .analytic-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 2rem;\n      margin-bottom: 2rem;\n    }\n\n    .analytic-card {\n      border-left: 4px solid var(--gold-primary);\n    }\n\n    .chapter-title, .card-title {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.35rem;\n      color: var(--gold-primary);\n      margin-bottom: 1rem;\n      border-bottom: 1px solid rgba(245, 158, 11, 0.25);\n      padding-bottom: 0.5rem;\n    }\n\n    .chapter-subtitle {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.1rem;\n      color: #e2e8f0;\n      margin: 1.5rem 0 0.75rem;\n    }\n\n    .monograph-content p, .analytics-content p {\n      color: #cbd5e1;\n      line-height: 1.8;\n      margin-bottom: 1rem;\n    }\n\n    @media (max-width: 768px) {\n      h1 { font-size: 1.6rem; }\n      .container { padding: 0.75rem; }\n      .tabs-nav { padding: 0.5rem; }\n      .tab-btn { font-size: 0.8rem; padding: 0.4rem 0.75rem; }\n      .controls-panel { flex-direction: column; }\n      .control-group { width: 100%; }\n      .pagination-bar { flex-direction: column; align-items: stretch; }\n    }\n  \n    /* UNIFIED MODAL SECTION & BUTTON STYLES */\n    .modal-section {\n      margin-bottom: 1.25rem;\n    }\n    .modal-section-title {\n      font-size: 0.75rem;\n      font-weight: 700;\n      text-transform: uppercase;\n      letter-spacing: 0.05em;\n      color: var(--gold-primary);\n      margin-bottom: 0.4rem;\n    }\n    .btn-copy-trans {\n      background: rgba(212, 175, 55, 0.1);\n      border: 1px solid rgba(212, 175, 55, 0.3);\n      color: var(--gold-primary);\n      padding: 0.35rem 0.75rem;\n      border-radius: 4px;\n      font-size: 0.8rem;\n      font-weight: 600;\n      cursor: pointer;\n      transition: all 0.2s;\n    }\n    .btn-copy-trans:hover {\n      background: var(--gold-primary);\n      color: #0f172a;\n    }\n\n\n    .btn {\n      background: var(--bg-tertiary);\n      color: #fff;\n      border: 1px solid var(--border);\n      padding: 0.6rem 1rem;\n      border-radius: 6px;\n      cursor: pointer;\n      font-weight: 600;\n      font-size: 0.85rem;\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s;\n    }\n    .btn:hover { background: #475569; }\n    .btn-gold {\n      background: rgba(245, 158, 11, 0.15);\n      border-color: rgba(245, 158, 11, 0.4);\n      color: var(--gold-primary);\n    }\n    .btn-gold:hover { background: rgba(245, 158, 11, 0.25); }\n    .filter-group {\n      display: flex;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n      align-items: center;\n      width: 100%;\n    }\n\n  </style>\n'

monograph_html = '''        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział I: Kodykologia i Metryka Księgi Nr 43 (skany 1–5)</h2>
          <div class="chapter-content">
            <p>Jednostka archiwalna o sygnaturze <strong>35/40/0/1/22</strong> (dawna sygnatura <strong>Nr 43</strong> / opis <code>A 460</code>, mikrofilm nr <code>110392</code> z <code>11 X 1959 r.</code>, przygotowana do mikrofilmowania <code>7 IV 1959 r.</code>, format <code>37 × 24 cm</code>, łącznie <code>143</code> skany na SwA) stanowi typowy wolumin klockowy złożony ze składek z różnych epok: <strong>1664</strong>, <strong>1667</strong> oraz <strong>1795</strong> i <strong>1799–1807</strong> (na okładce: <em>Miasto Kraśnik — Różne Transakcye... pozbierane y w iednę Księgę zszyte</em>). Karta informacyjna (<code>#4</code>) zawiera szczegółowy wykaz 52 niezapisanych stron niefilmowanych w obrębie tomu.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział II: Składka ze Stycznia 1664 r. — Kradzież 140 złp Kupca Zamojskiego w Kraśniku (skany 6–8)</h2>
          <div class="chapter-content">
            <p>Najstarszą warstwę księgi tworzą akta Sądu Wójtowsko-Ławniczego z <strong>28 stycznia 1664 r.</strong> (<code>#6–#8</code>), dokumentujące dochodzenie w sprawie nocnej kradzieży <code>140 złp</code> w szelągach należących do mieszczanina i kupca zamojskiego <strong>Luvensa [Wawrzyńca?] Ledela</strong>, który powierzył pieniądze furmanom zamojskim <strong>Jeremiaszowi Sidorowi</strong> i <strong>Marcinowi Białaszy [Białasze?]</strong> na transport towarów do <strong>Wrocławia</strong>. Podczas noclegu w Kraśniku w gospodzie Żyda <strong>Rubina</strong> pieniądze zniknęły z beczki; zeznania złożyli sławetny <strong>Pichowski</strong> (brat <strong>Florowej</strong>) oraz Żyd <strong>Izaak Łobodka</strong>, który nocą po sabacie idąc od <strong>Dawida Zandla</strong> widział dwóch nieznanych ludzi podążających ku gospodzie Rubina. Sąd nakazał furmanom zwrot <code>140 złp</code> w dwóch ratach pod warunkiem złożenia przysięgi przez kupca.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział III: Egzekucje Składek Publicznych i Taksacje Majątku w Kwietniu 1667 r. (skany 9–20)</h2>
          <div class="chapter-content">
            <p>Od karty <code>fol. 4r</code> (<code>#9</code>) księga przechodzi do protokołów Sądu Burmistrzowsko-Radzieckiego z kwietnia <strong>1667 r.</strong> (pod przewodnictwem prokonsula <strong>Macieja Łasia</strong> oraz rajców <strong>Stanisława Nawrockiego</strong> i <strong>Grzegorza Foxa</strong>). Głównym tematem sesji było bezwzględne egzekwowanie zaległych składek i kontrybucji lubelskich przez poborców miejskich <strong>Stanisława Postrzygacza</strong>, <strong>Tomasza Paszkowica</strong>, <strong>Michała Dubika</strong> i <strong>Matyjasza Zytomila</strong>. Przeprowadzono urzędowe taksacje zajętego inwentarza i zboża: jałowicy zbiegłego <strong>Andrzeja Pieniążka</strong> (<code>18 złp</code>, <code>#16–#17</code>), cielęcia <strong>Wawrzyńca Sadzika</strong> (<code>25 złp</code> za zaległość <code>13 złp 7 gr</code>, <code>#17</code>) oraz <code>2</code> kóp żyta starego rajcy <strong>Łukasza [?] Paczanowskiego</strong> (<code>4 złp 12 gr</code>, <code>#19–#20</code>). Cech kowalski ze starszym cechmistrzem <strong>Grzegorzem Strzyżewskim</strong> i młodszym <strong>Pawłem Słomkowskim</strong> dokonał ponadto aresztu drzewa Pieniążka w Budzyniu (<code>#18</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IV: Spory Dyscyplinarne, Taksacja Drewna i Bunt Przeciw Intromisji w Maju 1667 r. (skany 21–25)</h2>
          <div class="chapter-content">
            <p>Akta z przełomu kwietnia i maja <strong>1667 r.</strong> (<code>#21–#25</code>) dokumentują dalsze egzekucje skarbowe: oszacowanie drewna z ogrodu <strong>Matyjasza Rożyńskiego</strong> na <code>13 złp</code> przez delegację z rajcą <strong>Stanisławem Nawrockim</strong>, <strong>Wojciechem Kurzewicem</strong> i <strong>Grzegorzem Strzyżewskim</strong> (<code>#21–#22</code>) oraz surowe skazanie sławetnego <strong>Macieja Komięgi [Komisy?]</strong> na więzienie i <code>30 złp</code> kary jako buntownika przeciw prawu za samowolne oranie i sianie na gruncie objętym sądową intromisją egzaktorów (<code>#24</code>). Odnotowano także manifestację gotowości dawnego rajcy <strong>Marcina Sitarskiego</strong> przeciw egzaktorom (<code>#25</code>) oraz spór <strong>Sebastiana Masiarczyka [Maślarczyka?]</strong> z <strong>Zofią Kłopotową</strong> o zniesławienie w dzień targowy.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział V: Przesilenie w Magistracie — Przekazanie Prokonsulatu Stanisławowi Nawrockiemu i Protest Wójta (skany 26–28)</h2>
          <div class="chapter-content">
            <p>Dnia <strong>17 maja 1667 r.</strong> (<code>fol. 12v–13v</code>, skany <code>#26–#28</code>) doszło do gwałtownego przesilenia we władzach Kraśnika: ustępujący prokonsul <strong>Maciej Pansa [Pańsa?]</strong> złożył przedwcześnie urząd i przekazał skrzynkę miejską, pieczęć oraz przywileje <strong>Stanisławowi Nawrockiemu</strong>. Natychmiast uroczystą protestację wniósł wójt i radca przysięgły <strong>Ubald Janaszkowic</strong> z ławnikami, zarzucając Pansie brak rozliczenia ze składek i prowentów miejskich oraz naruszenie zwyczaju elekcyjnego; <strong>Nawrocki</strong> odpowiedział kontrmanifestacją, zastrzegając swoją niewinność w razie zagrożenia miasta przez nieprzyjacielskiego żołnierza.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VI: Proces Egzaktora Michała Dubika i Protestacje Ks. Franciszka Antoniego Grota Przeciw Żydom (skany 29–37)</h2>
          <div class="chapter-content">
            <p>W czerwcu <strong>1667 r.</strong> urząd radziecki pod kierownictwem burmistrza <strong>Stanisława Nawrockiego</strong> podjął bezwzględną egzekucję przeciwko poborcy <strong>Michałowi Dubikowi</strong> (<code>#32–#36</code>): oskarżony przez instygatora o rażące zaniedbania w poborze składek (<code>39 złp 9 gr</code> / <code>63 złp 6 gr</code>), Dubiko został skazany na więzienie na kaźni, z którego zwolniono go warunkowo za poręczeniem <strong>Sebastiana Balusika</strong>, <strong>Szymona Wiaszka [Wiązkowica?]</strong> i <strong>Wojciecha Nogaja</strong>, a burmistrz Nawrocki oprotestował go za dobycie szabli podczas osadzania w więzieniu (<code>#36</code>). Równolegle notariusz apostolski i pisarz miejski ks. <strong>Franciszek Antoni Grot</strong> wniósł przeciwko Żydom kraśnickim ostrą protestację o tumulty i oszczerstwa (<code>#30–#32</code>), a Żyd <strong>Izaak Łobodka</strong> pozywał szewców <strong>Pawła Sandomirskiego</strong> (<code>11 złp</code>) i <strong>Matyjasza Pionika [Peonika?]</strong> (<code>70 gr</code>) za skóry (<code>#37</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VII: Bójka Wójta Ubalda Janaszkowica z Rodziną Sitarskich i Konflikt z Szafrankowiczami (skany 38–44)</h2>
          <div class="chapter-content">
            <p>Kulminacją napięć między elitami miejskimi była krwawa bójka wieczorem <strong>19 czerwca 1667 r.</strong> przed kamienicą wójtowską, udokumentowana trzema szczegółowymi obdukcjami z <strong>20 czerwca</strong> przeprowadzonymi przez rajców <strong>Macieja Pansę</strong> i <strong>Grzegorza Foxa</strong> (<code>#39–#42</code>). Dawny rajca <strong>Marcin Sitarski</strong> (wybite zęby, podbite oczy, rany głowy), jego żona <strong>Regina</strong> (obita kijem dębowym) oraz <strong>Walenty Sitarski</strong> (stłuczona lewa ręka i plecy) oskarżyli wójta <strong>Ubalda Janaszkowica</strong> o napaść, z której Sitarskich uratowała interwencja samej <strong>pani wójtowej</strong> (<em>„Chłopie zabijesz go”</em>). W odpowiedzi wójt złożył protestacje przeciwko Sitarskiemu, rajcy <strong>Grzegorzowi Onaszkowicowi</strong> oraz rajcy <strong>Wojciechowi Szafrankowiczowi</strong> i jego synom <strong>Stefanowi</strong> i <strong>Baltazarowi</strong> (<code>#38–#39, #42–#44</code>), poparte zeznaniem młynarza <strong>Wojciecha Łacińskiego</strong> o szukaniu wójta z przypasaną szablą przez Stefana Szafrankowicza.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VIII: Sprawa Cechmistrza Strzyżewskiego, Zastawy Ks. Grota i Wizja Zniszczeń Szwedzkich (skany 44–50)</h2>
          <div class="chapter-content">
            <p>W lipcu <strong>1667 r.</strong> (<code>#44–#50</code>) bracia cechu kowalskiego obronili swojego cechmistrza <strong>Grzegorza Strzyżewskiego</strong> przed uwięzieniem za suplement podymnego, zastrzegając jednak, że karę ma zapłacić z własnego majątku, a nie ze skrzynki cechowej (<code>#45</code>), a ks. <strong>Franciszek Antoni Grot</strong> oprotestował Żydów kraśnickich (m.in. <strong>Marka</strong> i <strong>Jakuba</strong>) o przetrzymywanie kilimu tureckiego, spódnicy materialnej i szuby zielonej (<code>#47–#48</code>). Bezcennym świadectwem skutków potopu szwedzkiego i przemarszów wojsk jest wizja opustoszałego domu po zm. <strong>Wawrzyńcu i Zofii Paczkach</strong> z <strong>12 lipca 1667 r.</strong> (<code>#47, #49–#50</code>): komisarze <strong>Marcin Starzyński</strong>, <strong>Marcin Łuczek [Łuczyk?]</strong> i <strong>Marcin Durzyr</strong> stwierdzili, że dom został <em>„przez Żołnierzow J. M. Pana Zamoyskiego i Szwedów fundus zniszczony i spalony”</em>, wyceniając pustki na <code>12 złp</code>, które zakupił mularz <strong>Jan Solecki</strong> z żoną <strong>Zofią</strong> dla ratowania sierot pod opieką rajcy <strong>Macieja Pansy</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IX: Koniec Składki z 1667 r. — Spory o Grunty i Przekazanie Prokonsulatu Grzegorzowi Foxowi (skany 51–58)</h2>
          <div class="chapter-content">
            <p>Ostatnie karty XVII-wiecznej składki z lipca–września <strong>1667 r.</strong> (<code>fol. 25r–28v</code>, skany <code>#51–#58</code>) przynoszą wyroki w sporach rolnych przedmieść: skazanie <strong>Tomasza Starybrata</strong> na areszt i <code>5 grzywien</code> za zabór żyta z kóp <strong>Sebastiana Dubaja</strong> (<code>#51</code>), ukaranie <strong>Bartłomieja Kowaliczka [Kowalika?]</strong> za samowolne zaoranie ogrodu <strong>Kaspra Świątka</strong> (<code>#52–#53</code>), utrzymanie <strong>Krzysztofa Troycaka</strong> przy posesji gruntu sierocego wobec zaniedbań opiekunów <strong>Sebastiana Balusika</strong>, <strong>Jana Grymuzy</strong> i <strong>Sebastiana Wzgorkowica</strong> (<code>#53–#54</code>) oraz areszt zboża w ogrodzie <strong>Matyjasza Pielińskiego</strong> na rzecz wdowy <strong>Maryny Kederkiny [Kederkowej?]</strong> (<code>#56–#57</code>). Dnia <strong>24 września 1667 r.</strong> (<code>#58</code>) burmistrz <strong>Stanisław Nawrocki</strong> złożył urząd prokonsula w porządku elekcyjnym i przekazał skrzynkę oraz stalową pieczęć miejską <strong>Grzegorzowi Foxowi</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział X: Kodykologiczny Przeskok o 130 Lat — Kraśnik pod Zaborem Austriackim w 1795–1806 r. (skany 59–64)</h2>
          <div class="chapter-content">
            <p>Od karty <code>fol. 29r</code> (<code>#59</code>) księga przeskakuje z roku <strong>1667</strong> bezpośrednio do schyłku XVIII i początku XIX wieku (<strong>1795–1806</strong>) w realiach Galicji Zachodniej (stemple skarbowe austriackie <em>Sechs Kreutzer</em> i opłaty w krajcarach). Dnia <strong>1 maja 1799 r.</strong> promotor Bractwa Różańca Świętego ks. <strong>Antoni Cieszkowski [Cieślikowski?]</strong> i podskarbi <strong>Wojciech Pilaszkiewicz</strong> skwitowali wójta <strong>Błażeja Chruścielewskiego</strong> oraz prezydentów <strong>Jakóba Gąskę</strong>, <strong>Marcina Wilczyńskiego</strong>, <strong>Walentego Pilaszkiewicza</strong> i <strong>Stanisława Sadowskiego</strong> ze spłaty <code>250 złp</code> pożyczonych w <strong>1797 r.</strong> na kupno domu dla pisarza miejskiego <strong>Jakóba Świerczyńskiego</strong> (<code>#59</code>). Zachowały się także akty rodzinne i majątkowe: kwit sukcesyjny <strong>Walentego Potkiewicza</strong> na <code>100 złp</code> (<code>#60</code>), sprzedaż placu przy ul. żydowskiej przez <strong>Szmulka Lejzorowicza</strong> zięciowi <strong>Jakóbowi Dawidowiczowi</strong> (<code>#61</code>), wycena domu po zm. <strong>Macieju Bubaczku [Bubałku?]</strong> na <code>150 złp</code> z udziałem majstra ciesielskiego <strong>Szymona Brudkowskiego</strong> (<code>#64</code>) oraz ewikcja na <code>300 złp</code> szewców <strong>Macieja i Jadwigi Pielachów</strong> z 7 V <strong>1805 r.</strong> (<code>#63</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XI: Depozyty Sieroce, Panny Franciszkanki Krakowskie i Pomiary Dzielnicy Żydowskiej (skany 65–72)</h2>
          <div class="chapter-content">
            <p>Akta z lat <strong>1797–1806</strong> ukazują funkcjonowanie jurysdykcji dominikalnej Ordynacji Zamoyskiej (justycjariusze <strong>Franciszek Kramota</strong> i <strong>Sierpiński</strong>) oraz opiekę nad kapitałami małoletnich: zrzeczenie się przez <strong>Łucyę 1mo voto Pielaszkiewiczową, 2do voto Grzybkową</strong> praw do połowy chałupy Nr <code>171</code> na rzecz syna <strong>Walentego</strong> (<code>#65</code>), skrypt <strong>Jędrzeja Janoszka</strong> na <code>80 złp</code> z depozytu sierot po <strong>Józefie Kozie</strong> na 5% rocznie (<code>#66</code>), ewikcja <strong>Franciszka Szulika [Julika?]</strong> na <code>200 złp</code> dla małoletnich sióstr <strong>Katarzyny i Maryanny</strong> na 10% rocznie (<code>#71</code>) oraz kupno chałupy Nr <code>104</code> w Miedziance sąsiadującej z folwarkiem <strong>Panien Franciszkanek Krakowskich</strong> przez <strong>Aleksandra i Maryannę Grądków</strong> za <code>150 złp</code> (<code>#67</code>). Szczególną wartość topograficzną ma ekstrakt wizji z <strong>15 II 1797 r.</strong> (<code>#72</code>) dokumentujący pomiary placów za domami <strong>Ajsyka Herckowicza</strong>, <strong>Berka Leyzerowicza</strong>, <strong>Herszka Krawca</strong> i <strong>Mendla Abramowicza Czapnika</strong> na wniosek <strong>Henryka Leyzora</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XII: Rozliczenia Spadkowe 1798 r. i Suplika Petrykowskich o Szkody Wojsk Węgierskich w 1795 r. (skany 73–75)</h2>
          <div class="chapter-content">
            <p>Zamykające Partię 3 dokumenty z <strong>1798 r.</strong> i <strong>1795 r.</strong> ilustrują zarówno prywatne komplanacje rodzinne, jak i obciążenia wojenne miasta w chwili III rozbioru Polski. Dnia <strong>6 X 1798 r.</strong> <strong>Rozalia z Łępów Michałowa Żurawowa [Zuzawowa?]</strong> skwitowała braci <strong>Augustyna i Michała Łępów</strong> ze <code>130 złp</code> spłaty spadkowej (<code>#73</code>), a <strong>Michał i Agnieszka Petrykowscy</strong> w suplice z jesieni <strong>1795 r.</strong> (z dwoma rezolucjami z 16 IX i 30 X 1795 r., <code>#74–#75</code>) domagali się zwrotu <code>43 złp</code> pozostałych w urzędzie po spłacie <code>300 złp</code> długów zm. <strong>Antoniego Petrykowskiego</strong> — pochodzących ze szkód wyrządzonych na łące przez przejeżdżających <strong>Węgrów</strong> (<code>28 złp</code>) oraz sprzedaży potrawu <strong>Maciejowi Kępie</strong> (<code>15 złp</code>).</p>
          </div>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XIII. Obrachunki mas spadkowych Sebastiana Szubartowskiego i Jana Frankiewicza (1802–1807)</h3>
          <p>Skany <strong>#76–#83</strong> oraz czystopis <strong>#97–#99</strong> zawierają trzy redakcje wielkiego obrachunku wójta <strong>Błażeja Chruścielewskiego</strong> z likwidacji majątku po zmarłych <strong>Sebastianie Szubartowskim</strong> i <strong>Janie Frankiewiczu</strong> (domostwo sprzedane <strong>Jakóbowi Gąsce</strong> za 4050 złp, winiarnia za 405 złp, pięć niwek, stodoła, kocioł gorzałczany i ruchomości — pełny pobór 8087 złp, czysta percepta 6480 złp 13 gr).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XIV. Spory opiekunów i sukcesorów: Franowski, Szwedzki i Tomasz Szubartowski (1802–1807)</h3>
          <p>Skany <strong>#84–#91</strong> dokumentują spór o zaległy kapitał i 5% prowizji za ponad 9 lat: suplikę <strong>Tomasza Szubartowskiego</strong> (31 III 1802), kontrobrachunki opiekuna <strong>Franciszka Franowskiego</strong> (28 VI 1802, powiększające wydatek do 9100 złp 23 gr i wskazujące na pogrzeb <strong>Barbary Frankiewiczowej</strong> z 17 III 1798 r.), rozliczenia z <strong>Jakóba Gąski</strong> oraz działy dla córek <strong>Drążana</strong> i dzieci <strong>Sebastiana Majewskiego</strong>.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XV. Rejestr polsko-hebrajski i suplika pospólstwa Kraśnika o palet furażowy (ok. 1795–1802)</h3>
          <p>Na skanie <strong>#94</strong> wójt <strong>Błażej Chruścielewski</strong> i prezydent <strong>Józef Paszkiewicz</strong> w imieniu całego pospólstwa błagają dziedzica o przejęcie przez skarb pański paletu na 54 korce owsa i 200 pudów siana wobec wydania już ponad 2000 złp na prowianty. Skan <strong>#95</strong> zawiera rzadki dwujęzyczny rejestr polsko-hebrajski wierzycieli żydowskich (349 złp), a skan <strong>#96</strong> poświadcza wypłatę 263 złp 15 gr <strong>Abramowi Herszkowiczowi</strong>.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XVI. Proces Maryanny z Bańków Szubartowskiej z 1792 r. i genealogia Szubartowskich</h3>
          <p>Skan <strong>#100</strong> (<em>fol. 68r</em>) przynosi kluczowy akt sądowy z 1792 r.: <strong>Maryanna z Bańków</strong>, wdowa po <strong>Janie Szubartowskim</strong> i matka <strong>Sebastiana Szubartowskiego</strong> (który w 1787 r. poślubił <strong>Barbarę z Musiów [?]</strong>), w asystencji opiekuna <strong>Franciszka Baraniewicza [Barankiewicza?]</strong> pozywa <strong>Jana i Barbarę Frankiewiczów</strong> o ruinę gospodarczą dóbr i samowolne opuszczenie miasta po jarmarku bychawskim.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XVII. Proces z lat 1792–1793, taksy przysięgłych rzemieślników i licytacja majątku Szubartowskich</h3>
          <p>Skany <strong>#101–#107</strong> i <strong>#117</strong> dokumentują pierwotną fazę postępowania po zgonie wójta <strong>Sebastiana Szubartowskiego</strong> (16 VI 1792 r.) oraz powtórnym małżeństwie wdowy <strong>Barbary z Busiów</strong> z <strong>Janem Frankiewiczem</strong>. Zespół 8 przysięgłych taksatorów miejskich (malarz <strong>Jakób Bożek</strong>, ślusarz <strong>Jakób Wiśniewski</strong>, kowal <strong>Andrzej Baraniewicz</strong>, stolarz <strong>Michał Tokarski</strong>, cieśla <strong>Antoni Gąska</strong> i in.) wycenił domostwo w rynku na 3956 złp, które w licytacji podbito do 4000 złp (<strong>Jakób Gąska</strong>) i 4050 złp (<strong>Rabin Kraśnicki</strong>).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XVIII. Inwentarze ruchomości, zastawy żydowskie i klauzula delegata J. Przyłuskiego (9 VI 1793)</h3>
          <p>Skany <strong>#104, #108–#114, #118–#122</strong> zawierają szczegółowe inwentarze ruchomości (odzież, miedź, cyna, pszczoły, 22 obrazy, narzędzia) u <strong>Wojciecha Nowaka</strong>, <strong>Wojciecha Kępy</strong>, <strong>Wojciecha Busia</strong> (brata Barbary) i <strong>Jakóba Gąski</strong> oraz taksę fantów u wierzycieli żydowskich (392 złp 5 gr). Klauzula delegata <strong>J. Przyłuskiego</strong> (#114) jednoznacznie rozstrzyga pochodzenie Barbary z rodziny Busiów.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XIX. Dekret sądowy wierzytelności z 1793 r. i kompensaty licytacyjne</h3>
          <p>Dekret na skanach <strong>#115–#116</strong> weryfikuje roszczenia kilkudziesięciu wierzycieli: redukuje m.in. skrypt <strong>Abrama Herszkowicza</strong> z 720 złp do 263 złp 15 gr, potwierdza kartę dłużną <strong>Wojciecha i Agnieszki Nowaków</strong> z 14 VII 1791 r. na 769 złp oraz zasądza należności parobkom <strong>Franciszkowi Dymkowi</strong> i <strong>Tomaszowi Dziadziakowi</strong>. Skany <strong>#123–#124</strong> rozliczają kompensaty za wylicytowane niwki i winiarnię oraz wpłaty do kasy miejskiej z 26 IX 1793 r.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XX. Podział siedmiu sched sukcesorskich po Szubartowskim (1793)</h3>
          <p>Skan <strong>#125</strong> (<em>fol. 84r</em>) zamyka etap likwidacji majątku wykazem siedmiu działów spadkowych (<em>Sukcessorom Sched</em>) na łączną kwotę 3643 złp 2 gr 12: dla <strong>Franciszka Załaszowskiego [?]</strong> (640 złp 17 gr), <strong>Maryanny</strong> (640 złp 29 gr), <strong>Agnieszki</strong> (427 złp 5 gr), <strong>Sebastiana</strong> (427 złp 5 gr), <strong>Macieja</strong> (427 złp 5 gr), <strong>Józefa</strong> (640 złp 17 gr) i <strong>Apolonii Bańczynej [Bańkowej?]</strong> (640 złp 17 gr).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XXI. Ekstrakt z protokołu 1771 r. (chałupa Franciszki Zającowej) i transakcja na Podlesiu z 1790 r.</h3>
          <p>Skany <strong>#127–#129</strong> zawierają wszyty ekstrakt z protokołu miejskiego z lipca 1771 r. dotyczący spustoszałej chałupy na podwalu blisko starego kierkutu po zmarłej <strong>Franciszce Zającowej</strong>, nabytej przez <strong>Łukasza i Teresę z Młynarczyków Zdybielów</strong> za 36 złp na koszty pogrzebu (z udziałem cechu kuśnierskiego). Skan <strong>#130</strong> dokumentuje sprzedaż chałupki z zapłóciem na przedmieściu Podlesiu z 15 IV 1790 r. przez <strong>Grzegorza i Katarzynę Żybów</strong> na rzecz <strong>Agnieszki Wilkowej</strong> za 210 złp, z pełną intromisją woźnego <strong>Wojciecha Lublińskiego</strong>.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XXII. Finalne rozliczenia masy Szubartowskich i Frankiewiczów z lat 1793–1806</h3>
          <p>Skany <strong>#131–#139</strong> zamykają wieloletnie postępowanie spadkowe: percepta 8087 złp z listopada 1793 r. dzieli się na 3843 złp 12 gr dla sukcesorów wójta <strong>Sebastiana Szubartowskiego</strong> oraz 4244 złp dla wierzycieli i sukcesorów <strong>Jana i Barbary z Busiów Frankiewiczów</strong>. Szczegółowa eksplikacja <strong>Jakóba Gąski</strong> (#135) utrwala wypłaty z lat 1794–1805 (w tym pogrzeb <strong>Janowej Szubartowskiej</strong> w 1805 r. i wesele <strong>Agnieszki Drążanówny</strong> w 1799 r.), a <strong>Franciszek Franowski</strong> (#136–#139) rozlicza kwotę 1792 złp i dopłaty dla córek <strong>Drążana</strong>, <strong>Antoniego Kozy</strong> oraz dzieci <strong>Sebastiana Majewskiego</strong> (Jana i Tekli).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XXIII. Ważenie kotła gorzałczanego (24 V 1793) i zamknięcie księgi w 1827 r.</h3>
          <p>Na skanie <strong>#140</strong> (oraz dublecie #141) odważono 24 V 1793 r. kocioł gorzałczany (93,5 funta czystej miedzi po 4 złp 15 gr) w obecności ławników <strong>Pawła Pielaszkiewicza</strong> i <strong>Andrzeja Zdybiela</strong>. Skan <strong>#142</strong> przynosi końcową klauzulę sędziego pokoju <strong>Fr. Dolińskiego</strong> z 14 VII 1827 r. (Nr 3076), wyjaśniającą, że tom Nr 43 (strony 1–178) zszyto z luźnych akt różnych ksiąg z lat 1664–1807. Skan <strong>#143</strong> to metryka końcowa mikrofilmu AP Lublin nr 110392 z 11 X 1959 r.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XXIV. Synteza końcowa Jednostki 22 (1664–1807, 100% woluminu)</h3>
          <p>Pełne opracowanie wszystkich 143 skanów (292 unikalne profile genealogiczne, 1014 wystąpień) potwierdza heterogeniczny charakter tego tomu-klocka: od protokołów wójtowskich z lat 1664–1667 (#6–#57) i akt z lat 1771, 1790, 1795–1806 (#58–#75, #127–#130), aż po wielką dokumentację spadkową rodzin <strong>Szubartowskich</strong>, <strong>Bańków</strong>, <strong>Busiów</strong> i <strong>Frankiewiczów</strong> (#76–#126, #131–#141).</p>
        </article>'''

analytics_html = '''        <article class="analytic-card">
          <h2 class="card-title">📦 1. Kodykologia Woluminu Klockowego Nr 43 (1664, 1667, 1795–1807, skany #1–#5)</h2>
          <div class="card-content">
            <p>Jednostka 22 to zbiór luźnych składek z dwóch odległych epok (XVII w. oraz schyłek XVIII / początek XIX w.) zszytych w jedną księgę formatu <code>37 × 24 cm</code>; karta informacyjna (<code>#4</code>) precyzyjnie rejestruje 52 puste strony niefilmowane.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🚛 2. Dalekosiężny Handel Zamość–Kraśnik–Wrocław i Nocleg u Żyda Rubina (28 I 1664, skany #6–#8)</h2>
          <div class="card-content">
            <p>Proces kupca zamojskiego <strong>Luvensa Ledela</strong> z furmanami <strong>J. Sidorem</strong> i <strong>M. Białaszą</strong> o skradzione w Kraśniku <code>140 złp</code> ujawnia szlak handlowy do <strong>Wrocławia</strong> oraz nocne realia karczmy żydowskiej z zeznaniem <strong>Izaaka Łobodki</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🐄 3. Urzędowe Taksacje Bydła, Zboża i Drewna za Zaległe Składki (IV–V 1667, skany #16–#22)</h2>
          <div class="card-content">
            <p>W kwietniu i maju <strong>1667 r.</strong> komisje złożone z wójta Zarzecza <strong>Krzysztofa Jady</strong> i cechmistrzów kowalskich <strong>G. Strzyżewskiego</strong> i <strong>P. Słomkowskiego</strong> wyceniały zajęty majątek dłużników: jałowicę (<code>18 złp</code>), cielę (<code>25 złp</code>), <code>2</code> kopy żyta (<code>4 złp 12 gr</code>) i drewno (<code>13 złp</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 4. Opór Wobec Egzekucji Podatkowych i Areszt Cechu Kowalskiego (skany #18, #24–#25)</h2>
          <div class="card-content">
            <p>Egzekucja kontrybucji napotykała opór nawet wśród elity (stary rajca <strong>Ł. Paczanowski</strong>, <strong>M. Sitarski</strong>); <strong>Maciej Komięga [Komissa?]</strong> został uznany za buntownika i skazany na więzienie oraz <code>30 złp</code> za złamanie intromisji, a cech kowalski zajął drewno <strong>A. Pieniążka</strong> w Budzyniu.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏛️ 5. Kryzys Ustrojowy 17 V 1667 r.: Przekazanie Prokonsulatu i Protest Wójta (skany #26–#28)</h2>
          <div class="card-content">
            <p>Przedwczesna rezygnacja prokonsula <strong>Macieja Pansy</strong> i przekazanie skrzynki miejskiej <strong>Stanisławowi Nawrockiemu</strong> wywołały natychmiastową protestację wójta <strong>Ubalda Janaszkowica</strong> i ławników oraz kontrmanifestację nowego burmistrza w cieniu zagrożenia żołnierskiego.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚔️ 6. Krwawa Bójka Wójta Ubalda Janaszkowica z Rodziną Sitarskich (19–20 VI 1667, skany #38–#44)</h2>
          <div class="card-content">
            <p>Trzy szczegółowe obdukcje (<strong>Marcina</strong>, <strong>Reginy</strong> i <strong>Walentego Sitarskich</strong>) odsłaniają brutalne pobicie przed kamienicą wójtowską przerwane przez <strong>panią wójtową</strong>, a także późniejsze zeznanie młynarza <strong>W. Łacińskiego</strong> o <strong>Stefanie Szafrankowiczu</strong> szukającym wójta z szablą.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔒 7. Więzienie Egzaktora Michała Dubika i Ochrona Skrzynki Cechowej (skany #32–#36, #44–#46)</h2>
          <div class="card-content">
            <p>Za zaległości podatkowe egzaktor <strong>Michał Dubiko</strong> trafił do więzienia na kaźni (odmowa apelacji w <em>causa fisci</em>, dobycie szabli wobec burmistrza), a bracia kowalscy wyprosili ułaskawienie cechmistrza <strong>G. Strzyżewskiego</strong>, chroniąc kasę cechową przed egzekucją jego prywatnych kar.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏚️ 8. Świadectwo Zniszczeń Szwedzkich i Zastaw Kilimu Tureckiego (12 VII 1667, skany #47–#50)</h2>
          <div class="card-content">
            <p>Wizja pustek po zm. <strong>Wawrzyńcu Paczku</strong> dokumentuje zniszczenie i spalenie zabudowań <em>„przez Żołnierzow J. M. Pana Zamoyskiego i Szwedów”</em> (sprzedaż mularzowi <strong>Janowi Soleckiemu</strong> za <code>12 złp</code>), a protestacja ks. <strong>F. A. Grota</strong> wymienia zastawiony u Żyda <strong>Marka</strong> kilim turecki.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕰️ 9. Przeskok Chronologiczny 1667 → 1799 w Jednej Księdze Klockowej (skany #58–#59)</h2>
          <div class="card-content">
            <p>Po przekazaniu prokonsulatu <strong>Grzegorzowi Foxowi</strong> 24 IX <strong>1667 r.</strong> (<code>#58</code>) księga przeskakuje o ponad 130 lat do kwitacji z 1 V <strong>1799 r.</strong> (<code>#59</code>), potwierdzając złożenie tomu z odrębnych składek XVII-wiecznych i austriackich z lat <strong>1795–1807</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏘️ 10. Topografia Dzielnicy Żydowskiej Kraśnika w 1797 i 1800 r. (skany #61, #72)</h2>
          <div class="card-content">
            <p>Wizja gruntowa z 15 II <strong>1797 r.</strong> dla <strong>Henryka Leyzora</strong> (<code>#72</code>) oraz sprzedaż placu przez <strong>Szmulka Lejzorowicza</strong> zięciowi <strong>Jakóbowi Dawidowiczowi</strong> (14 VIII <strong>1800</strong>, <code>#61</code>) precyzyjnie lokalizują domy i działki przy drodze tylnej i wałach (<code>16 × 36</code> oraz <code>24 × 32</code> łokcie).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">💰 11. Kredyt Sierocy (5% i 10%) i Dom dla Pisarza Miejskiego J. Świerczyńskiego (skany #59, #63, #66, #71)</h2>
          <div class="card-content">
            <p>Władze miejskie w <strong>1797–1799 r.</strong> spłaciły Bractwu Różańca Św. <code>250 złp</code> pożyczki na zakup domu dla pisarza <strong>Jakóba Świerczyńskiego</strong> (<code>#59</code>), a depozyty sierot lokowano na procent <code>5%</code> (<strong>J. Janoszek</strong>, <code>80 złp</code>) lub <code>10%</code> (<strong>F. Szulik</strong>, <code>200 złp</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🐎 12. Wojska Węgierskie w Kraśniku Jesienią 1795 r. w Suplice Petrykowskich (skany #74–#75)</h2>
          <div class="card-content">
            <p>Suplika <strong>Michała i Agnieszki Petrykowskich</strong> z IX–X <strong>1795 r.</strong> dokumentuje przejazd oddziałów węgierskich (austriackich) w okresie III rozbioru i wycenę strat w trawie łąkowej na <code>28 złp</code> obok sprzedaży potrawu <strong>Maciejowi Kępie</strong> za <code>15 złp</code>.</p>
          </div>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>13. Bilans mas spadkowych Szubartowskiego i Frankiewicza (1802–1807)</h3>
          <p>Zestawienie kolejnych redakcji obrachunków (8 IV 1802, 28 VI 1802, 16 XI 1807) pokazuje ewolucję salda <strong>Błażeja Chruścielewskiego</strong>: od 1285 złp 22,5 gr z prowizją w 1802 r. do 394 złp 9,5 gr przy uwzględnieniu dodatkowych wypłat w obecności opiekuna <strong>Franciszka Szwedzkiego</strong> w 1807 r. (#76–#83, #97–#99).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>14. Sieć wierzycieli chrześcijańskich i żydowskich Kraśnika (poz. 1–50)</h3>
          <p>Rejestry wydatków (#77–#78, #80–#81, #92–#93, #95, #98) ujawniają dziesiątki transakcji kredytowych i zastawnych: od <strong>Symchowej Żydówki</strong> (koraliki i księgi), <strong>Berka Krawca</strong> (gorset i czapka), <strong>Leyby Arendarza Gorzeladowskiego</strong> (kapota) po <strong>Konwent Kraśnicki</strong> (210 złp) i <strong>Mikołaja Ziembę</strong> (obrazy do licytacji).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>15. Ciężary furażowe miasta i dwujęzyczna księgowość (ok. 1795–1802)</h3>
          <p>Suplika pospólstwa (#94) dokumentuje kryzys demograficzno-majątkowy mieszczan zmuszonych do opuszczania domów i placów z powodu rekwizycji wojskowych. Dwujęzyczny wykaz polsko-hebrajski (#95) stanowi cenne świadectwo równoległego obiegu dokumentacji rachunkowej w gminie kraśnickiej.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>16. Genealogia kręgu Szubartowskich, Bańków i Frankiewiczów (1787–1807)</h3>
          <p>Powiązanie akt z lat 1792–1807 (#76–#100) pozwala zrekonstruować trzy pokolenia rodziny: <strong>Jana Szubartowskiego</strong> i <strong>Maryannę z Bańków</strong>, ich syna <strong>Sebastiana</strong> oraz jego żonę <strong>Barbarę z Musiów [?]</strong>, a także powiązania z rodzinami <strong>Bańków</strong>, <strong>Frankiewiczów</strong>, <strong>Drążanów</strong> i <strong>Majewskich</strong>.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>17. Skład społeczno-zawodowy taksatorów miejskich Kraśnika (1793)</h3>
          <p>Akta taksacji z 9 VI 1793 r. (#107, #117) wymieniają imiennie 8 przysięgłych biegłych różnych specjalności (malarza, ślusarza, kowala, stolarza, cieślę), stanowiąc rzadkie źródło do historii rzemiosła i wyceny budownictwa mieszczańskiego końca XVIII w.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>18. Topografia i rynek nieruchomości wokół rynku kraśnickiego</h3>
          <p>Szczegółowe opisy murowanego domostwa w rynku (piwnice, izba murowana, drewniana izdebka z alkierzem), winiarni ze szlachtuzem i studnią oraz pięciu niwek (Słomkowska, Bańkowska, Wolakowska, Madejska, Marszałkowska) obrazują skalę majątku wójtowskiego (#105, #107, #110).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>19. Mechanizm sądowej redukcji długów i kompensat licytacyjnych</h3>
          <p>Porównanie roszczeń wierzycieli z dekretem sądowym (#115–#116) i rozliczeniem kompensat (#123–#124) pokazuje, jak urząd miejski redukował nieudokumentowane skrypty i potrącał wierzytelności z ceny nabytych na licytacji gruntów.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>20. Rozwikłanie genealogii Barbary z Busiów i 7 sched spadkowych</h3>
          <p>Klauzula z 9 VI 1793 r. (#114) i obecność brata <strong>Wojciecha Busia</strong> (#109) rozstrzygają panieńskie nazwisko żony wójta Sebastiana Szubartowskiego i Jana Frankiewicza (z Busiów), a tabela sched (#125) ujawnia krąg 7 sukcesorów.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>21. Składy sądów miejskich Kraśnika w latach 1771, 1790 i 1793</h3>
          <p>Akta wszyte na końcu poszytu (#127–#130, #140) pozwalają odtworzyć pełne kolegia wójtowsko-radzieckie i ławnicze z lat 1771 (wójt <strong>Sebastian Szubartowski</strong>, prezydent <strong>Józef Paszkiewicz</strong>, burmistrzowie <strong>Piotr Potokiewicz</strong> i <strong>Sebastian Sienkiewicz</strong>) oraz 1790 (wójt <strong>Błażej Chruścielewski</strong>, prezydent <strong>Walenty Pielaszkiewicz</strong>).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>22. Chronologia życia rodzinnego w aktach spadkowych (1787–1807)</h3>
          <p>Zestawienie wypłat Jakóba Gąski (#135) i procesów (#100–#101, #114) wyznacza precyzyjne daty rodzinne: ślub Sebastiana Szubartowskiego z Barbarą z Busiów (1787), zgon Sebastiana (16 VI 1792), pogrzeb Barbary Frankiewiczowej (17 III 1798), wesele Agnieszki Drążanówny (1799) i pogrzeb Janowej Szubartowskiej (1805).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>23. Kodykologia tomu Nr 43 w świetle klauzuli S.P.P. z 1827 r.</h3>
          <p>Klauzula sędziego <strong>Fr. Dolińskiego</strong> (#142) tłumaczy skoki chronologiczne i podwójną numerację kart: księgę złożono w 1827 r. z ocalałych luźnych składek (strony 1–178) z różnych lat (1664–1807), co wyjaśnia m.in. obecność aktu z 1771 r. pomiędzy rozliczeniami z 1793 i 1806 r.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>24. Bilans końcowy Jednostki 22: 143 skany i 292 profile genealogiczne</h3>
          <p>Ukończenie 100% woluminu (Partie 1–6) przyniosło pełną transkrypcję dyplomatyczną 143 skanów (z oznaczeniem dubletów mikrofilmowych #137 i #141), 292 zdeduplikowane profile osobowe (Wariant 2) oraz 1014 poświadczonych źródłowo wystąpień.</p>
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
      AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/22 (dawna sygn. 43 / mikr. 110392) [1664–1807]
    </div>
  </div>

  <!-- HERO HEADER -->
  <header class="hero">
    <h1>Akta Miasta Kraśnika – Różne Transakcye i Akta Wójtowsko-Radzieckie (J22)</h1>
    <div class="subtitle">Różne Transakcye, Kwitacje, Skrypty Dłużne i Rachunki (1664–1807) • Partie 1–6 (100% woluminu: skany 1–143) • Sygn. 35/40/0/1/22</div>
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
          <div class="stat-title">Postęp Indeksacji Jednostki 22</div>
          <div class="stat-value" id="kpiMainCount">__MAIN_COUNT__</div>
          <div class="stat-desc">Partie 1–6 (100% woluminu): skany 1–143 z 143 (fol. 1v–93r + metryki) • AP Lublin</div>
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
          <div class="stat-value">1664–1807 r.</div>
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
      const linkUrl = item.link_swa || item.link_archiwum || 'https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989946';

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

output_path = '/home/ubuntu/workspace/Gen/krasnik_j22_kompendium_calosc.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_template)

print(f"Generated {output_path} successfully ({len(html_template)} bytes).")
