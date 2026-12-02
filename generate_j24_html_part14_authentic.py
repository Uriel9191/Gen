# -*- coding: utf-8 -*-
import json

with open('/home/ubuntu/workspace/Gen/main_data_j24_part14.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j24_part14.json', encoding='utf-8') as f:
    gen_data = json.load(f)

head_part = '<!DOCTYPE html>\n<html lang="pl">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">\n  <meta http-equiv="Pragma" content="no-cache">\n  <meta http-equiv="Expires" content="0">\n  <title>Jednostka 24 – Akta Miasta Kraśnika (1682–1760) | Cyfrowe Kompendium Źródłowe</title>\n  <link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">\n<style>\n    :root {\n      --bg-primary: #0f172a;\n      --bg-secondary: #1e293b;\n      --bg-tertiary: #334155;\n      --text-main: #f8fafc;\n      --text-muted: #94a3b8;\n      --gold-primary: #f59e0b;\n      --gold-glow: rgba(245, 158, 11, 0.25);\n      --purple-accent: #8b5cf6;\n      --accent-cyan: #06b6d4;\n      --border: #334155;\n      --card-bg: rgba(30, 41, 59, 0.85);\n      --success: #10b981;\n    }\n\n    * { box-sizing: border-box; margin: 0; padding: 0; }\n\n    body {\n      font-family: \'Inter\', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;\n      background-color: var(--bg-primary);\n      color: var(--text-main);\n      line-height: 1.6;\n      padding-bottom: 60px;\n    }\n\n    .top-nav {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.75rem 1.5rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      flex-wrap: wrap;\n      gap: 0.5rem;\n    }\n\n    .portal-back-link {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      color: var(--gold-primary);\n      text-decoration: none;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.35rem 0.85rem;\n      border-radius: 6px;\n      background: rgba(245, 158, 11, 0.1);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      transition: all 0.2s;\n    }\n    .portal-back-link:hover {\n      background: rgba(245, 158, 11, 0.2);\n      transform: translateY(-1px);\n    }\n\n    header.hero {\n      background: linear-gradient(180deg, rgba(30, 41, 59, 0.95) 0%, rgba(15, 23, 42, 0.95) 100%);\n      border-bottom: 1px solid var(--border);\n      padding: 2.5rem 1.5rem 2rem;\n      text-align: center;\n      position: relative;\n    }\n\n    h1 {\n      font-family: \'Cinzel\', serif;\n      font-size: 2.2rem;\n      font-weight: 700;\n      letter-spacing: -0.02em;\n      margin-bottom: 0.5rem;\n      color: #fff;\n    }\n\n    .subtitle {\n      color: var(--text-muted);\n      font-size: 1rem;\n      max-width: 850px;\n      margin: 0 auto;\n    }\n\n    /* NAV TABS */\n    .tabs-nav {\n      display: flex;\n      justify-content: center;\n      gap: 0.5rem;\n      padding: 1rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      position: sticky;\n      top: 0;\n      z-index: 40;\n      flex-wrap: wrap;\n    }\n\n    .tab-btn {\n      background: transparent;\n      border: 1px solid transparent;\n      color: var(--text-muted);\n      font-family: \'Inter\', sans-serif;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.6rem 1.2rem;\n      border-radius: 8px;\n      cursor: pointer;\n      display: flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s ease;\n    }\n\n    .tab-btn:hover {\n      color: #fff;\n      background: rgba(255, 255, 255, 0.05);\n    }\n\n    .tab-btn.active {\n      color: #fff;\n      background: var(--bg-tertiary);\n      border-color: var(--border);\n    }\n\n    .tab-btn.gold-tab.active {\n      border-color: rgba(245, 158, 11, 0.5);\n      background: rgba(245, 158, 11, 0.15);\n      color: var(--gold-primary);\n    }\n\n    .tab-badge {\n      background: rgba(255, 255, 255, 0.1);\n      padding: 0.15rem 0.45rem;\n      border-radius: 9999px;\n      font-size: 0.75rem;\n      font-family: \'JetBrains Mono\', monospace;\n    }\n\n    /* KONTENER GŁÓWNY I ZAKŁADKI */\n    .container {\n      max-width: 1500px;\n      margin: 0 auto;\n      padding: 1.5rem;\n    }\n\n    .tab-content { display: none; }\n    .tab-content.active { display: block; }\n\n    /* KARTY KPI */\n    .stats-grid {\n      display: grid;\n      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));\n      gap: 1rem;\n      margin-bottom: 1.5rem;\n    }\n\n    .stat-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1.25rem;\n      position: relative;\n      overflow: hidden;\n    }\n    .stat-card.gold { border-top: 3px solid var(--gold-primary); }\n    .stat-card.purple { border-top: 3px solid var(--purple-accent); }\n    .stat-card.cyan { border-top: 3px solid var(--accent-cyan); }\n    .stat-card.success { border-top: 3px solid var(--success); }\n\n    .stat-title {\n      font-size: 0.85rem;\n      color: var(--text-muted);\n      margin-bottom: 0.35rem;\n      font-weight: 500;\n    }\n    .stat-value {\n      font-size: 1.8rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 700;\n      color: #fff;\n      margin-bottom: 0.25rem;\n    }\n    .stat-desc {\n      font-size: 0.8rem;\n      color: var(--text-muted);\n    }\n\n    .info-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      font-size: 0.9rem;\n      line-height: 1.5;\n    }\n\n    /* KONTROLKI, WYSZUKIWARKA, PRZYCISKI */\n    .controls-panel {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      display: flex;\n      flex-wrap: wrap;\n      gap: 1rem;\n      align-items: flex-end;\n    }\n\n    .control-group {\n      display: flex;\n      flex-direction: column;\n      gap: 0.35rem;\n      flex: 1;\n      min-width: 200px;\n    }\n    .control-group.wide {\n      flex: 2;\n      min-width: 300px;\n    }\n\n    label {\n      font-size: 0.8rem;\n      font-weight: 600;\n      color: var(--text-muted);\n    }\n\n    input[type="text"], input[type="number"], select {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      color: #fff;\n      padding: 0.6rem 0.85rem;\n      border-radius: 6px;\n      font-family: inherit;\n      font-size: 0.9rem;\n      outline: none;\n      transition: border 0.2s;\n    }\n    input[type="text"]:focus, input[type="number"]:focus, select:focus {\n      border-color: var(--gold-primary);\n    }\n\n    /* UNIFIED PAGINATION BAR STYLES */\n    .pagination-bar {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.85rem 1rem;\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      margin-bottom: 1rem;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n    }\n    .pagination-info { font-size: 0.85rem; color: var(--text-muted); font-weight: 500; }\n    .pagination-controls { display: flex; align-items: center; gap: 0.4rem; }\n    .page-indicator { font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; font-weight: 600; padding: 0 0.5rem; color: #fff; }\n    .page-jump { display: flex; align-items: center; gap: 0.35rem; font-size: 0.85rem; color: var(--text-muted); margin-left: 0.5rem; }\n    .page-jump input { width: 65px; padding: 0.35rem 0.5rem; background: var(--bg-primary); border: 1px solid var(--border); color: #fff; border-radius: 4px; text-align: center; font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; }\n    .page-btn { background: var(--bg-tertiary); border: 1px solid var(--border); color: #fff; padding: 0.35rem 0.75rem; border-radius: 4px; cursor: pointer; font-size: 0.85rem; font-weight: 600; transition: all 0.15s ease; }\n    .page-btn:hover:not(:disabled) { background: #475569; border-color: var(--gold-primary); color: var(--gold-primary); }\n    .page-btn:disabled { opacity: 0.4; cursor: not-allowed; }\n\n    /* TABELA I KONTENER TABLE-WRAPPER */\n    .table-wrapper {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      overflow-x: auto;\n      margin-bottom: 1rem;\n      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);\n    }\n\n    table {\n      width: 100%;\n      border-collapse: collapse;\n      text-align: left;\n      font-size: 0.9rem;\n    }\n\n    thead th {\n      background: rgba(15, 23, 42, 0.75);\n      color: var(--text-muted);\n      font-weight: 600;\n      padding: 0.85rem 1rem;\n      border-bottom: 1px solid var(--border);\n      cursor: pointer;\n      user-select: none;\n      white-space: nowrap;\n    }\n    thead th:hover { color: #fff; }\n\n    tbody tr {\n      border-bottom: 1px solid rgba(51, 65, 85, 0.5);\n      transition: background 0.15s;\n      cursor: pointer;\n    }\n    tbody tr:hover {\n      background: rgba(255, 255, 255, 0.03);\n    }\n\n    tbody td {\n      padding: 0.85rem 1rem;\n      vertical-align: middle;\n    }\n\n    .badge-scan {\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 600;\n      color: var(--gold-primary);\n      background: rgba(245, 158, 11, 0.1);\n      padding: 0.2rem 0.5rem;\n      border-radius: 4px;\n      border: 1px solid rgba(245, 158, 11, 0.2);\n      display: inline-block;\n    }\n\n    .badge-district {\n      display: inline-block;\n      font-size: 0.75rem;\n      background: rgba(139, 92, 246, 0.15);\n      color: #c4b5fd;\n      border: 1px solid rgba(139, 92, 246, 0.3);\n      padding: 0.1rem 0.4rem;\n      border-radius: 4px;\n      margin: 0.1rem;\n    }\n\n    .badge-variant {\n      font-size: 0.75rem;\n      color: #94a3b8;\n      margin-top: 2px;\n      display: inline-block;\n      padding: 1px 5px;\n      background: rgba(255, 255, 255, 0.05);\n      border-radius: 3px;\n      border: 1px solid #334155;\n    }\n\n    /* MODAL */\n    .modal {\n      display: none;\n      position: fixed;\n      z-index: 100;\n      left: 0;\n      top: 0;\n      width: 100%;\n      height: 100%;\n      background: rgba(0, 0, 0, 0.75);\n      backdrop-filter: blur(4px);\n    }\n\n    .modal-content {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 12px;\n      max-width: 900px;\n      width: 90%;\n      max-height: 85vh;\n      margin: 5vh auto;\n      display: flex;\n      flex-direction: column;\n      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);\n      overflow: hidden;\n    }\n\n    .modal-header {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 1.25rem 1.5rem;\n      border-bottom: 1px solid var(--border);\n      background: rgba(15, 23, 42, 0.5);\n    }\n\n    .modal-header h3 {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.25rem;\n      color: #fff;\n    }\n\n    .modal-close {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      font-size: 1.5rem;\n      cursor: pointer;\n      line-height: 1;\n    }\n    .modal-close:hover { color: #fff; }\n\n    .modal-tabs-bar {\n      display: flex;\n      background: rgba(15, 23, 42, 0.75);\n      border-bottom: 1px solid var(--border);\n      padding: 0 1rem;\n    }\n\n    .modal-tab-btn {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      padding: 0.75rem 1rem;\n      font-weight: 600;\n      font-size: 0.85rem;\n      cursor: pointer;\n      border-bottom: 2px solid transparent;\n      transition: all 0.2s;\n    }\n    .modal-tab-btn:hover { color: #fff; }\n    .modal-tab-btn.active {\n      color: var(--gold-primary);\n      border-bottom-color: var(--gold-primary);\n    }\n\n    .modal-body {\n      padding: 1.5rem;\n      overflow-y: auto;\n      flex: 1;\n    }\n\n    .transcription-box {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      padding: 1.25rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-size: 0.88rem;\n      line-height: 1.7;\n      white-space: pre-wrap;\n      color: #e2e8f0;\n    }\n\n    .swa-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 8px;\n      padding: 1.25rem;\n      margin-bottom: 1rem;\n    }\n\n    .swa-btn {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      background: var(--gold-primary);\n      color: #000;\n      font-weight: 700;\n      padding: 0.65rem 1.25rem;\n      border-radius: 6px;\n      text-decoration: none;\n      margin-top: 0.75rem;\n      transition: all 0.2s;\n    }\n    .swa-btn:hover {\n      background: #d97706;\n      transform: translateY(-1px);\n    }\n\n    .occs-table {\n      width: 100%;\n      border-collapse: collapse;\n      margin-top: 1rem;\n    }\n    .occs-table th, .occs-table td {\n      padding: 0.6rem 0.75rem;\n      border-bottom: 1px solid var(--border);\n      font-size: 0.85rem;\n    }\n    .occs-table th {\n      background: rgba(15, 23, 42, 0.5);\n      color: var(--text-muted);\n      text-align: left;\n    }\n\n    /* MONOGRAFIA I KARTY */\n    .monograph-content, .analytics-content {\n      max-width: 1000px;\n      margin: 0 auto;\n    }\n\n    .monograph-chapter, .analytic-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 2rem;\n      margin-bottom: 2rem;\n    }\n\n    .analytic-card {\n      border-left: 4px solid var(--gold-primary);\n    }\n\n    .chapter-title, .card-title {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.35rem;\n      color: var(--gold-primary);\n      margin-bottom: 1rem;\n      border-bottom: 1px solid rgba(245, 158, 11, 0.25);\n      padding-bottom: 0.5rem;\n    }\n\n    .chapter-subtitle {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.1rem;\n      color: #e2e8f0;\n      margin: 1.5rem 0 0.75rem;\n    }\n\n    .monograph-content p, .analytics-content p {\n      color: #cbd5e1;\n      line-height: 1.8;\n      margin-bottom: 1rem;\n    }\n\n    @media (max-width: 768px) {\n      h1 { font-size: 1.6rem; }\n      .container { padding: 0.75rem; }\n      .tabs-nav { padding: 0.5rem; }\n      .tab-btn { font-size: 0.8rem; padding: 0.4rem 0.75rem; }\n      .controls-panel { flex-direction: column; }\n      .control-group { width: 100%; }\n      .pagination-bar { flex-direction: column; align-items: stretch; }\n    }\n  \n    /* UNIFIED MODAL SECTION & BUTTON STYLES */\n    .modal-section {\n      margin-bottom: 1.25rem;\n    }\n    .modal-section-title {\n      font-size: 0.75rem;\n      font-weight: 700;\n      text-transform: uppercase;\n      letter-spacing: 0.05em;\n      color: var(--gold-primary);\n      margin-bottom: 0.4rem;\n    }\n    .btn-copy-trans {\n      background: rgba(212, 175, 55, 0.1);\n      border: 1px solid rgba(212, 175, 55, 0.3);\n      color: var(--gold-primary);\n      padding: 0.35rem 0.75rem;\n      border-radius: 4px;\n      font-size: 0.8rem;\n      font-weight: 600;\n      cursor: pointer;\n      transition: all 0.2s;\n    }\n    .btn-copy-trans:hover {\n      background: var(--gold-primary);\n      color: #0f172a;\n    }\n\n\n    .btn {\n      background: var(--bg-tertiary);\n      color: #fff;\n      border: 1px solid var(--border);\n      padding: 0.6rem 1rem;\n      border-radius: 6px;\n      cursor: pointer;\n      font-weight: 600;\n      font-size: 0.85rem;\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s;\n    }\n    .btn:hover { background: #475569; }\n    .btn-gold {\n      background: rgba(245, 158, 11, 0.15);\n      border-color: rgba(245, 158, 11, 0.4);\n      color: var(--gold-primary);\n    }\n    .btn-gold:hover { background: rgba(245, 158, 11, 0.25); }\n    .filter-group {\n      display: flex;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n      align-items: center;\n      width: 100%;\n    }\n\n  </style>\n'

monograph_html = '''        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział I: Kodykologia i Metryka Księgi Nr 11 (skany 1–5)</h2>
          <div class="chapter-content">
            <p>Jednostka archiwalna o sygnaturze <strong>35/40/0/1/24</strong> (dawna sygnatura <strong>Nr 11</strong>, mikrofilm AP Lublin nr <code>110403</code> z <code>30 X 1959 r.</code>, przygotowana do mikrofilmowania <code>11 IV 1959 r.</code>, format <code>33,5 × 21,5 cm</code>, łącznie <code>339</code> skanów) nosi tytuł archiwalny <em>[Księga wótowsko-ławnicza i sądu łączonego] (1682–1760)</em>, a na rękopiśmiennej okładce (#4) tytuł <em>Książka Aktów rożnych czynności cywilnych Miasta Kraśnika</em> z wykazem roczników (1682, 1735, 1749, 1755, 1757–1759, 1775–1776). Karta wyklejkowa (#5) zawiera wtórnie użyty druk XIX-wiecznej roty przysięgi świadków.</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział II: Spór spadkowy Katarzyny Parsiny i proces Żyda Feliksa z Jakubem Lisem (skany 6–13)</h2>
          <div class="chapter-content">
            <p>Pierwsze karty aktowe z <strong>1682 r.</strong> (<code>fol. 1r–4v</code>) otwiera kontynuacja głośnego sporu spadkowego wdowy po rajcy <strong>Macieju Parszy</strong> — <strong>Katarzyny Parsiny</strong> (wspieranej przez <strong>Jana Grudniewicza</strong>) przeciwko rajcy <strong>Marcinowi Sitarskiemu</strong> o majątek po zmarłej <strong>Marynie Susowskiej</strong> (#7–#8). Równolegle toczył się wielowątkowy proces Żyda <strong>Feliksa</strong> przeciwko <strong>Jakubowi Lisowi</strong> o wykup ćwierci roli po zmarłym <strong>Wojciechu Kieliance</strong> (z zeznaniami siedmiu świadków, w tym wójta gromadzkiego <strong>Macieja Cwikiełki</strong>, #9–#10). W skanach zidentyfikowano dublet mikrofilmowy karty <code>fol. 4v</code> (#12 i #13) z protestacją pracowitego <strong>Jana Kota</strong> z Dzierzkowic.</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział III: Dyscyplina cechowa i proces Konwentu o wyderkaf Wardęgów (skany 14–20)</h2>
          <div class="chapter-content">
            <p>Skany #14–#16 dokumentują sprawy z marca 1682 r., m.in. wyrok przeciwko <strong>Kazimierzowi Rosońskiemu</strong> za bezprawne wpisanie ucznia do cechu bez zgody cechmistrzów (#16) oraz zeznania w sporze rodzinnym <strong>Babrawskich</strong> (#14). Na skanach #17–#20 pojawia się warstwa z grudnia <strong>1683 r.</strong> — proces Wielebnych Kanoników Zakonnych Konwentu Kraśnickiego (reprezentowanych przez organistę i plenipotenta <strong>Jana Strzelowskiego</strong>) przeciwko braciom <strong>Jakubowi i Wojciechowi Wardęgom</strong> oraz <strong>Stanisławowi Magierowskiemu</strong> o zaległe czynsze wyderkafowe od sumy głównej <code>50 złp</code> (po <code>25 złp</code> na każdego z braci).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IV: Podlesie, Zarasów i cechy kraśnickie wiosną 1682 r. (skany 21–25)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 1 (#21–#25, <code>fol. 8r–10r</code>) przynosi cenne materiały majątkowe i topograficzne z marca 1682 r.: ugodę <strong>Grzegorza Wolaka</strong> z <strong>Maciejem Kowalikiem</strong> o grunt na Zarasowie za <code>12 złp</code> (#21), zeznanie 60-letniego świadka <strong>Kaspra Świstka</strong> o dawnym podziale ról na Podlesiu po <strong>Michale Bernaku</strong> i <strong>Wawrzyńcu Kowaliku</strong> (#24), protestację szewca <strong>Sebastiana Świderskiego</strong> przeciw <strong>Stanisławowi Pączkowi</strong> o pobicie w gospodzie szewskiej oraz sprzedaż chałupki z ogrodem na Podlesiu przez <strong>Grzegorza i Agnieszkę Szadzików</strong> na rzecz <strong>Andrzeja Jodłowskiego</strong> za <code>66 złp</code> (#25).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział V: Zamknięcie roku 1682 i inkwizycja propinacyjna z 1776 r. (skany 26–30)</h2>
          <div class="chapter-content">
            <p>Skany #26–#28 zamykają wiosenne protokoły z kwietnia 1682 r.: Żyd <strong>Judka Feliks</strong> z małżonką <strong>Mirel</strong> kwitują <strong>Jakuba i Katarzynę Lisów</strong> z <code>50 złp</code> za ćwierć roli Bałajowskiej (#26), a <strong>Dorota Jajczykowa</strong> składa szczegółowe zeznanie o dziejach ogrodu <strong>Kozłów</strong>, <strong>Wardęgów</strong> i <strong>Magierowskich</strong> (#27–#28). Od skanu #29 (<code>fol. 12r–12v</code>) następuje gwałtowny przeskok do <strong>16 maja 1776 r.</strong> — inkwizycji w sprawie propinacji kraśnickiej przeciwko <strong>Janowi Szubartowskiemu</strong> z zeznaniami Żydów <strong>Arona Cudykiewicza</strong> i <strong>Jury Winiarza</strong> oraz parobków i młynarczyka (#29–#30).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VI: Konstytucja Sejmowa z 1775 r. — „Podymne Generalne” (skany 31–36)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 13r–15v</code> (#31–#36) wpisano pełny tekst oblatowanej w grodzie warszawskim konstytucji Sejmu Rozbiorowego z <strong>13 kwietnia 1775 r.</strong> o podatku <em>Podymnego Generalnego</em> (wniesionej przez sekretarza konfederacji generalnej <strong>Floriana Junoszę Drewnowskiego</strong>). Dokument dzieli miasta na klasy powyżej i poniżej <code>300 kominów</code>, ustala stawki od <code>4 złp</code> w miasteczkach rolniczych do <code>16 złp</code> w Warszawie oraz zalicza województwo lubelskie do pierwszej klasy wsi (<code>7 złp</code> od komina/chałupy), zwalniając zakony żebrzące, browary i kuźnie.</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VII: Pobicie cieśli, najście na Zelmana Moskowicza i sprawa Pilaszkiewicza (skany 37–42)</h2>
          <div class="chapter-content">
            <p>Po pustych niefilmowanych stronach <code>fol. 16–16v</code> księga przechodzi do akt z lat <strong>1757–1758</strong> (#37–#42). W lutym 1757 r. <strong>Mikołaj Synow</strong> z synami <strong>Jana Łonarta</strong> napadli na dom arendowany przez Żyda <strong>Zelmana Moskowicza</strong>, bijąc cieśli <strong>Wojciecha Rutkowskiego</strong> (#37) i <strong>Macieja Karoka</strong> z Opatowa (#38) oraz rabując 4 półmiski i 4 garce cynowe (#38–#39). W lipcu 1758 r. urząd dokonał dramatycznej obdukcji rajcy <strong>Grzegorza Pilaszkiewicza</strong> pobitego i związanego powrozami przez własnych synów <strong>Tomasza, Stanisława i Wawrzyńca</strong> (#41), a w czerwcu 1758 r. skazano <strong>Aleksandrową Baiatską</strong> za pobicie <strong>Jędrzejowej Boguckiej</strong> i wyrwanie kołtuna (#42).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VIII: Malarze opatowscy, sitarz z Józefowa i apelacja ławnika Barankiewicza (skany 43–50)</h2>
          <div class="chapter-content">
            <p>Skany #43–#50 dokumentują spory rzemieślnicze z września <strong>1757 r.</strong>: ugodę mieszczanina opatowskiego, magistra kunsztu malarskiego <strong>Józefa Dereszowskiego</strong> i towarzysza <strong>Franciszka Sowińskiego</strong> z niepiśmiennym <strong>Szymonem Nowackim</strong> (autografy malarzy i znak krzyża Nowackiego, #45) oraz głośny proces sitarza z Józefowa <strong>Wawrzyńca Królikiewicza</strong> przeciwko ławnikowi <strong>Franciszkowi Barankiewiczowi</strong> o pobicie przed kościołem św. Ducha i bezprawne uwięzienie (#46–#49). Skazany na grzywny i wieżę Barankiewicz apelował do <strong>Trybunału Zamojskiego</strong> i zaprotestował przeciwko całemu składowi sądu (#49–#50).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IX: Konflikt cechu bednarskiego, chłosta i ugoda mularzy Pastuszków (skany 51–56)</h2>
          <div class="chapter-content">
            <p>Skany #51–#56 (<code>fol. 24r–26v</code>) dokumentują narastające napięcia w elicie Kraśnika we wrześniu <strong>1757 r.</strong>: starszy radca i cechmistrz bednarski <strong>Antoni Petrykowski</strong> z braćmi cechowymi <strong>Jędrzejem Marcinkiewiczem</strong> i <strong>Tomaszem Bednarzem</strong> zaprotestowali przeciw prezydentowi <strong>Łukaszowi Kruszowskiemu</strong> o zniesławienie cechu (#51–#52), a spór ławników <strong>Franciszka Barankiewicza</strong> i <strong>Szymona Kruszowskiego</strong> odesłano do Trybunału Zamojskiego (#53). Z 23–26 września 1757 r. pochodzą rękojmia niepiśmiennych <strong>Matyasza Frugi</strong> i <strong>Walentego Jorgiela</strong> (#54), wyrok chłosty miejskiej dla <strong>Wawrzyńca Posuniaka</strong> za zuchwałą kontumację (#55) oraz ugoda mularza <strong>Antoniego Pastuszka</strong> z ojcem <strong>Krzysztofem Pastuszkiem</strong> pod wadium <code>15 grzywien</code> (#56).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział X: Spory obyczajowe w ratuszu i sąsiedzka sprawa Pawłowskich (skany 57–63)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 27r–30r</code> (#57–#63) zapisano protestację <strong>Antoniego Piryka</strong> przeciw <strong>Pawłowi Bieńkowi</strong> o pobicie cepami i szkody w kapuście (#57–#58), gwałtowną remanifestację ławnika <strong>Jana Szubartowskiego</strong> przeciw burmistrzowi i pisarzowi <strong>Stanisławowi Pryszkiewiczowi</strong> o publiczne obelgi jego małżonki (#59–#60) oraz inkwizycje w sprawie kłótni w ogrodzie między teściową <strong>Krzysztofową Pawłowską</strong> a synową <strong>Antoniową Pawłowską</strong> o marchew i trawę dla krów (zeznania <strong>Józefa Czaplińskiego</strong>, <strong>Apolonii Kwiatkowskiej</strong> i <strong>Katarzyny Czaplińskiej</strong>, #61–#63).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XI: Sąd kahalny w sprawie dukatów z Włostowic i proces o roje pszczół (skany 64–70)</h2>
          <div class="chapter-content">
            <p>Wyjątkową wartość źródłową ma protestacja z października 1757 r. (#64–#65) złożona przez arendarzy żydowskich z dóbr ks. Czartoryskiego: <strong>Lewka Iruckowicza</strong> z Włostowic, <strong>Kalmana Ardana</strong> z Wólki Brzosteckiej i <strong>Josia Jurowicza</strong> przeciwko kraśniczaninowi <strong>Majerowi Chaponowiczowi</strong> o przechowywanie skradzionych <code>16 czerwonych złotych</code> — dokument poświadcza współdziałanie sądu <strong>Starszych Kahalnych Kraśnika</strong> z sądem miejskim. Skany #66–#70 przynoszą natomiast głośny proces <strong>Józefa Pyszki</strong> przeciw <strong>Antoniemu Wilczyńskiemu</strong> o dwa roje pszczół (z apelacją do Trybunału Zamojskiego i dubletem mikrofilmowym karty <code>fol. 33r</code> na skanach #69–#70).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XII: Kontrole przeciwpożarowe i pomówienie wójta o diabły (skany 71–75)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 3 (#71–#75, w tym dublet mikrofilmowy karty <code>fol. 33v</code> na #71–#72) obejmuje obdukcję małoletniego syna cechmistrza <strong>Antoniego Okonia</strong> pobitego kijem przez <strong>Jakuba Wróbla</strong> (#71), spory w cechu szewskim między <strong>Kazimierzem Młynarskim</strong> a <strong>Szymonem Kruszowskim</strong> (#71–#73), urzędowe wizje zdezelowanych i grożących pożarem domków po <strong>Janie Bogucie</strong> i <strong>Aleksandrze Bujarskim</strong> z 20 X 1757 r. (#74) oraz manifestację wójta <strong>Michała Krzywickiego</strong> przeciw burmistrzowi <strong>Szymonowi Kańkiewiczowi</strong> o pomówienie przed panem Chrzanowskim o „częstowanie diabłami” (#74–#75).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIII: Konflikty władzy wójtowskiej, fuzja Wierzbickiego i opieka Kempów (skany 76–81)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 4 (<code>fol. 35v–38r</code>, #76–#81) zamyka spór wójta <strong>Michała Krzywickiego</strong> z burmistrzem <strong>Szymonem Kańkiewiczem</strong> i P. <strong>Chrzanowskim</strong>, w którym interweniowali żydowscy Starsi Kahalni z <strong>Berkiem</strong> na czele (#76). Na kolejnych kartach zapisano manifestację <strong>Jakuba Kubickiego</strong> o bezprawne pozwanie do dworu (#77), zapis opieki młodego <strong>Andrzeja Kempy</strong> nad bratem <strong>Mikołajem</strong> z własnoręcznym podpisem wójta (#78) oraz wyrok w sprawie szlach. <strong>Antoniego Wierzbickiego</strong> przeciw <strong>Adamowi Szydłowi</strong> o fuzję (strzelbę) wartości <code>24 złp</code> (#79–#80) i apelację <strong>Macieja Włodka</strong> do Trybunału Zamojskiego (#81).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIV: Ćwierć Wardężyńska, sprawy rodzinne i obdukcja Chomentowskiej (skany 82–87)</h2>
          <div class="chapter-content">
            <p>Skany #82–#87 (<code>fol. 38v–41r</code>) dokumentują jesienne roki z października i listopada <strong>1757 r.</strong>: wizję ćwierci pola <em>Wardężyńska</em> z wykopanymi drzewkami owocowymi („świstki alias drzewina rodząca”, #82–#83), rozliczenia rodzinne <strong>Wawrzyńca Starego Brata</strong> ze szwagrem <strong>Wawrzyńcem Tokarzem</strong> (<code>30 złp</code>) i ojczymem <strong>Mikołajem Nowakiem</strong> (#84), obdukcję pobitej podróżnej <strong>Rozalii Chomentowskiej</strong> przeciw <strong>Antoniemu Dutkowskiemu</strong> (#85–#86), inkwizycję w Rzeczycy z udziałem poddanego Opata Koprzywnickiego <strong>Antoniego Kota</strong> (#87) oraz areszt rzeczy żydowskich założony przez <strong>Herszka Dawidowicza</strong> u <strong>Leyzora</strong> (#87).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XV: Środowisko malarskie Dereżowskiego i sprawa poddanego Łopaty (skany 88–93)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 41v–44r</code> (#88–#93) wybija się sprawa pracowni malarskiej mistrza <strong>Józefa Dereżowskiego</strong>, jego towarzysza urodzonego <strong>Franciszka Sowińskiego</strong> i ucznia <strong>Szymona Kostrzewskiego</strong> w zatargu z <strong>Nowackim</strong> i <strong>Pawłem Kaźmierzem Młynarskim</strong> (#89–#90). Równolegle toczyły się inkwizycje w sprawie <strong>Wawrzyńca Krutkiewicza</strong> i pobicia <strong>Litara</strong> (#90–#91), zeznania <strong>Marianny Czubakowej</strong> o najściu poddanego <strong>Łopaty</strong> ze wsi Rzeczyca (#91–#92), obdukcja <strong>Augustynowej</strong> (#92) oraz wizja pobitego <strong>Bartłomieja Kilianka</strong> w lutym 1757 r. (#93).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVI: Proces o zepsute mięso, ugoda Ogonkowicza i zawieszenie rady (skany 94–100)</h2>
          <div class="chapter-content">
            <p>Zamykająca Partię 4 sekwencja (#94–#100, <code>fol. 44v–47v</code>) łączy akty z różnych miesięcy 1756–1758 r.: inkwizycję <strong>Jana Lubartowskiego</strong> przeciw <strong>Marcinowi Morelowi</strong> o zepsute mięso w komorze (#94), kradzież rzepy i marchwi u <strong>Macieja Lubowickiego</strong> (#95), ugodę <strong>Antoniego Ogonkowicza</strong> z ławnikiem <strong>Szymonem Krzeszowskim</strong> na <code>30 złp</code> z 1756 r. (#96), listę siedmiu świadków przy zapisie <strong>Marianny Zdunikowej</strong> (#97), dramatyczne oświadczenie wójta o zawieszeniu rady miejskiej (<em>carebunt activitate</em>) z odwołaniem do <strong>Ordynacji Zamoyskiej</strong> (#99) oraz manifestację <strong>Matyasza Tokarczyka</strong> przeciw <strong>Grzegorzowi Jardakowi</strong> i rozliczenie <code>122 złp</code> za skóry (#100).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVII: Zastaw Posuniaka, donacja Zdybła na Podlesiu i poręka dla Suchodolskiego (skany 101–106)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 5 (<code>fol. 48v–50v</code>, #101–#106) przynosi dokumenty majątkowe z końca <strong>1758 r.</strong> i początku <strong>1759 r.</strong>: zastaw niwki na Podlesiu przez niepiśmiennego <strong>Adama Posuniaka</strong> na rzecz ławnika <strong>Szymona Krzeszowskiego</strong> za <code>32 złp</code> (#101), donację z ogrodem dla młodziana <strong>Sebastyana Zdybła</strong> na <code>50 złp</code> i zakup domku na Podlesiu od braci <strong>Antoniego i Jana Bogutów</strong> za <code>130 złp</code> (wraz z dubletem mikrofilmowym karty <code>fol. 49r</code> na #102–#103, #104), reces apelacji deputata <strong>Marcina Morela</strong> (#104) oraz asekurację pod wadium <code>100 złp</code> dla podstolego owruckiego <strong>Józefa Suchodolskiego</strong> z autografami wójta <strong>Michała Ignacego Krzywickiego</strong> i burmistrza <strong>Stanisława Bryszkiewicza</strong> (#105–#106).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVIII: Protest chłopa ze Stróży, wyrok z „żupanem” i targ o niwkę (skany 107–112)</h2>
          <div class="chapter-content">
            <p>Skany #107–#112 (<code>fol. 51r–53v</code>, luty <strong>1759 r.</strong>) dokumentują gwałtowny konflikt rodzinny pracowitego <strong>Andrzeja Flisa</strong> ze wsi Stróży przeciw mieszczaninowi <strong>Matyaszowi Frudze</strong> (#107–#108), manifestację deputata <strong>Marcina Morela</strong> przeciw dawnemu rajcy <strong>Wojciechowi Potokowiczowi</strong> (#108), wyrok więzienia „za kłódkę” dla <strong>Stanisława Węgrzyna</strong> (#109), oryginalny dekret nakazujący <strong>Antoniemu Okoniowi</strong> sprawienie pobitemu <strong>Marcinowi Skowrońskiemu</strong> nowego żupana (#109–#110) oraz zeznania rajcy <strong>Grzegorza Pilińskiego</strong> i ławnika <strong>Jana Szubartowskiego</strong> o niedoszłym kupnie niwki za <code>40–50 złp</code> i <code>2 tynfy</code> litkupu (#111–#112).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIX: Proces kryminalny o podpalenie Budzynia i „Dekret o Spalenie” z 1689 r. (skany 113–116)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 54r–55v</code> (#113–#116) zachowała się unikalna siedemnastowieczna warstwa kryminalna z <strong>1–17 marca 1689 r.</strong> Przed połączonym sądem zamkowym (administrator dóbr kraśnickich <strong>Jakub Michał Łebowski</strong>) i miejskim (wójt <strong>Maciej Janaszkowic</strong>, prokonsul <strong>Stanisław Szymański</strong>, rajca <strong>Szymon Kosiński</strong>, pisarz <strong>Franciszek Maran Opalski</strong>) poddani z Budzynia <strong>Wojciech Gajowczyk</strong> i <strong>Szymon Bartoszek</strong> oskarżyli <strong>Marynę Mazurową</strong> (secundo voto <strong>Wojciechową Tokarczykową</strong>) o umyślne podłożenie ognia w poniedziałek zapustny z zemsty za dawne wydanie jej pierwszego męża <strong>Stanisława Mazura</strong>. Wobec niepełnego dowodu (<em>semi-plena probatio</em>) sąd wydał <em>Dekret o Spalenie</em> skazujący obwinioną na tortury (<em>ad extraordinarias quaestiones</em>) z zastrzeżeniem łaski dla Pani Dobrodziejki (#116).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XX: Spory obyczajowe w winiarni, spadek Chmarowiczowej i ukrop w karczmie Dawida (skany 117–125)</h2>
          <div class="chapter-content">
            <p>Zamykająca Partię 5 sekwencja (#117–#125, <code>fol. 56r–60r</code>) obejmuje akta z lat <strong>1755–1756</strong>: inkwizycję mistrza malarskiego <strong>Józefa</strong> przeciw żonie <strong>Stanisława Bryszkiewicza</strong> z zeznaniami winiarza <strong>Tomasza Łukasika</strong> o bójce kobiet w winiarni (#117–#119), inkwizycję <strong>Marcina Morela</strong> przeciw wójtowi <strong>Szymonowi Marszałkowskiemu</strong> z udziałem rajcy <strong>Antoniego Petrykowskiego</strong> (#119–#120), zeznania <strong>Wawrzyńca Jardzyka</strong>, <strong>Mikołaja Bączyka</strong>, <strong>Grzegorza Pilaszkiewicza</strong> i <strong>Jakuba Rozmarynowskiego</strong> o ostatniej woli <strong>Marianny Chmarowiczowej</strong> przekazującej sad i chałupę Morelowi (#121–#122, #125) oraz głośną sprawę oparzenia wrzącym ukropem karczmarza żydowskiego <strong>Dawida Majerowicza</strong> przez <strong>Jana Raka</strong> z Budzynia przy pożyczce <code>6 groszy</code> na piwo dla młynarza grobelnego <strong>Jakuba Siedleckiego</strong> (#123–#124).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXI: Testament Słomkowskich i spór o sznur po wójcie Marszałkowskim (skany 126–130)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 6 (<code>fol. 60v–62v</code>, #126–#130) przynosi dokończenie sprawy spadkowej Chmarowiczowej i inkwizycję <strong>Marcina Budzyńskiego</strong> przeciw <strong>Tomaszowi Kawce</strong> (#126), a przede wszystkim wielowątkowy spór testamentowy z <strong>7 czerwca 1757 r.</strong> między wdową <strong>Teresą Słomkowską</strong> (wspieraną przez opiekuna ławnika <strong>Antoniego Pilaszkiewicza</strong>) a <strong>Antonim Petrykowskim</strong> i jego bratem przyrodnim <strong>Jędrzejem Marowiczem</strong> o testament niegdyś zmarłego <strong>Pawła</strong> i <strong>Kazimierza Słomkowskich</strong> oraz rozliczenia pogrzebowe (<code>50 złp</code>, <code>40 złp</code>, <code>20 złp 18 gr</code>, #127–#130). Na tych samych kartach burmistrz <strong>Łukasz Krzeszowski</strong> i ławnik <strong>Jan Szubartowski</strong> toczyli spór o areszt niwki i „pierwszy sznur na pogrzeb” po zmarłym wójcie <strong>Szymonie Marszałkowskim</strong> (#129–#130).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXII: Pieniądze Leśniowskiej, pobicie Kilianka i sprawa szlachcica Kosteckiego (skany 131–137)</h2>
          <div class="chapter-content">
            <p>Skany #131–#137 (<code>fol. 63r–65v</code>, styczeń–grudzień <strong>1757 r.</strong>) zawierają bogate inkwizycje obyczajowe i majątkowe: sprawę <strong>Macieja Leśniowskiego</strong> przeciw <strong>Tomaszowi Mazurowi</strong> o zniknięcie <code>3 złp 15 gr</code> z chustki <strong>Katarzyny Leśniowskiej</strong> (#131–#132), zeznania w sprawie wieprza <strong>Jana Lubartowskiego</strong> (#132) i nocnego pobicia <strong>Bartłomieja Kilianka</strong> przez <strong>Jędrzeja Jasiona</strong> i <strong>Wojciecha Ćwieka</strong> (#132–#133), upadek <strong>Adama Posuniaka</strong> na saniach (#134), a także gorszącą sprawę szlachcica <strong>Samuela Kosteckiego</strong> w domu <strong>Macieja Frugi</strong> wobec panny <strong>Katarzyny Leśniowskiej</strong> (wraz z dubletem mikrofilmowym karty <code>fol. 65v</code> na #136–#137).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIII: Dług u Wechny Aronowiczowej, Mendel Turowicz i „worek papierów” Ćwików (skany 138–144)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 66r–69r</code> (#138–#144) zapisano rozliczenie <code>8 złp</code> długu u Żydówki <strong>Wechny Aronowiczowej</strong> (#138), bójkę w gospodzie u <strong>Stouskiej</strong> między <strong>Wojciechem Marszałkowskim</strong> a <strong>Antonim Okoniem</strong> (#138–#139), świadectwo starozakonnego <strong>Mendla Turowicza</strong> w zatargu żon <strong>Stanisława Bryszkiewicza</strong> i <strong>Jana Szubartowskiego</strong> (#139), manifestację braci <strong>Antoniego i Matyasza Wilczyńskich</strong> na opieszałość kancelarii pisarza Bryszkiewicza (#140), przysięgę <strong>Antoniego Kottona</strong> o <code>15 złp</code> (#141), humanitarne rozłożenie długu <code>6 złp</code> wdowie <strong>Adamowej</strong> „jako sierocie” na rzecz <strong>Szymona Berusia</strong> (#142) oraz proces <strong>Jana Pyszki</strong> przeciw <strong>Marcinowej Ćwikowej</strong> i <strong>Wojciechowi Ćwiekowi</strong> o porwany worek dokumentów ze stodoły (#143–#144).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIV: Ćwierć Luszkowska, kramnica Herszka za 16 dukatów i kahał Leyzorowicza (skany 145–150)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 6 (#145–#150, <code>fol. 69v–72r</code>) obejmuje sprawę <strong>Mikołaja Nowaka</strong> przeciw <strong>Wojciechowi Pałce</strong> o groźbę podpalenia (#145), kupno ćwierci roli <em>Luszkowskiej</em> przez <strong>Wawrzyńca Starobrata</strong> od <strong>Antoniego Trypraka</strong> (#146), ostry list protestacyjny do Magistratu przeciw pisarzowi <strong>Stanisławowi Bryszkiewiczowi</strong> (#147), manifestację przeciw żydowskiemu mistrzowi ciesielskiemu <strong>Haimowi</strong> oraz intromisję Żyda <strong>Herszka</strong> z żoną <strong>Chawą</strong> w kramnicę na rynku nabytą od wdowy <strong>Haymkowej</strong> za <code>16 czerwonych złotych</code> (#148–#149), odesłanie sporu o <code>35 złp</code> przez starszego kahalnego <strong>Leyzorowicza</strong> do sądu wójtowskiego (#149), a także obdukcję <strong>Wojciecha Ćwieka</strong> pobitego przez <strong>Pełków</strong> i areszt synów <strong>Tomasza i Wawrzyńca Pilaszkiewiczów</strong> przeciw ojcu <strong>Grzegorzowi</strong> (#150).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXV: Konflikt Nowaka i Ćwieka z Pełkami oraz proces Majera Lewkowicza (skany 151–157)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 7 (<code>fol. 72v–75v</code>, #151–#157) zamyka spór rodzinny <strong>Grzegorza Pilaszkiewicza</strong> z synami <strong>Tomaszem i Wawrzyńcem</strong> (#151) oraz dokumentuje wielowątkową bójkę między <strong>Mikołajem Nowakiem</strong> i <strong>Wojciechem Ćwiekiem</strong> a braćmi <strong>Łukaszem i Wojciechem Pełkami</strong> (#151–#153, #157). Na tych samych kartach zapisano sprawę starozakonnego <strong>Majera Lewkowicza</strong> przeciw <strong>Matyaszowi Syce</strong> o wybicie okna i naczyń glinianych (#152–#153), kondemnatę z prawa magdeburskiego na <strong>Antoniego Panka</strong> (<code>7+7 grzywien</code>, #155), areszt pieniędzy za wołu od poddanego <strong>Jakuba Wyrzyckiego</strong> oraz obdukcję ran <strong>Sebestyana Szweda</strong> ze wsi Urzędowa (#156–#157).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVI: Napaść Posuniaków na cechmistrza Młynarskiego i donacje Ćwików (skany 158–165)</h2>
          <div class="chapter-content">
            <p>Skany #158–#165 (<code>fol. 76r–79v</code>) łączą protokoły z <strong>1756–1759 r.</strong>: inkwizycję <strong>Marcina Morela</strong> przeciw <strong>Walentemu Rachoniowi</strong> o wołu (#158), barwną relację o napaści <strong>Adama, Wawrzyńca i Michała Posuniaków</strong> na cechmistrza <strong>Kazimierza Młynarskiego</strong> w gospodzie i rozdarciu futra (#159, #161), donację placu <strong>Bartłomieja Łatki</strong> przy okopie kupca <strong>Haima Jakubowicza</strong> za <code>60 złp</code> (#162), sprzedaż niwki przez wdowę <strong>Zofię Ćwikową</strong> i jej dzieci na rzecz <strong>Marcina Jajczyka</strong> za <code>100 złp</code> (#162–#163) oraz spór <strong>Sebestyana Piątkowskiego</strong> z <strong>Józefem Kozą</strong> o sznur roli na stawisku (#164–#165).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVII: Bójka z udziałem chłopów ze Stróży i Rzeczycy oraz kustosz ks. Wirner (skany 166–171)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 80r–82v</code> (#166–#171) zapisano akty z <strong>1760 r.</strong>: głośną sprawę pobicia obywatela <strong>Andrzeja Bratkowskiego</strong> przez <strong>Stefana Biegaja</strong> i <strong>Szymona Franka</strong> przy tumulcie chłopów ze Stróży i Rzeczycy (#166, #171), interrogatoria kustosza Kanoników Regularnych Laterańskich ks. <strong>Smirza Wirnera</strong> oraz młodziana <strong>Jana Tokarza</strong> w sprawie <code>20 złp</code> długu po nieboszczyku Janie Tokarzu na chacie Wolakowskiej (#167–#169), spór sąsiedzki <strong>Michała Posuniaka</strong> z <strong>Szymonem Nowackim</strong> o rzucanie kamieniami (#168–#169) oraz zeznania w sprawie tenutariusza OO. Franciszkanów <strong>Walentego Zakrzewskiego</strong> (#170).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVIII: Sukcesja lubelska oraz testament Łucji Sobeckiej i dekret Trybunału (skany 172–175)</h2>
          <div class="chapter-content">
            <p>Zamykająca Partię 7 sekwencja (#172–#175, <code>fol. 83r–85r</code>) dokumentuje sprawę sukcesyjną siostrzenicy z Lublina i pochówek <strong>Pastuszki</strong> (#172), obdukcję <strong>Macieja Reychty</strong> syna <strong>Jadwigi Dutkowskiej</strong> (#172) oraz kluczowy proces o testament zmarłej <strong>Łucji Kazimierzowej Sobeckiej</strong> (#173–#175). Sąd przywołał dawny dekret Trybunału Koronnego zakazujący mieszczanom nieuprawnionych zapisów dóbr podległych kościołowi farnemu, a z powodu braku akceptacji testamentu przez zwierzchność (<strong>Rzewuskiego</strong>) opiekę nad ciałem i długiem pogrzebowym <code>40 złp</code> wobec <strong>Wojciecha Busia</strong> przejęły siostra zmarłej <strong>Jadwiga Potokowiczowa</strong> i <strong>Szymon Szajowski</strong> (#174–#175).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIX: Kłótnia ławników w gospodzie, Pisarz Krasnostawski i ugody wadium (skany 176–183)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 8 (<code>fol. 85v–88v</code>, #176–#183) ukazuje konflikt wewnątrz ławy miejskiej z <strong>22 XI 1758 r.</strong>: zeznania rajcy <strong>Łukasza Krzeszowskiego</strong> i ławnika <strong>Jana Szubartowskiego</strong> opisują uderzenie ławnika <strong>Adama Zadeta</strong> przez ławnika <strong>Marcina Morela</strong> podczas poczęstunku miodem i gorzałką (#176). W aktach z lutego i maja <strong>1759 r.</strong> zapisano wyroki przeciw <strong>Mikołajowi Nowakowi</strong> i <strong>Łukaszowi Pełce</strong> (#177), zwrot kapusty i skrzyni po <strong>Sobeckiej</strong> (#178), obdukcję pobicia szablą przez szlachetnie urodzonego <strong>Pisarza Krasnostawskiego</strong> (dublet mikrofilmowy karty <code>fol. 87r</code> na #179–#180) oraz dwie ugody z wadium <code>14 grzywien</code> (#182–#183).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXX: Intromisje Nowackiego i spór o niwkę Koszykowską za 50 złp (skany 184–190)</h2>
          <div class="chapter-content">
            <p>Skany #184–#190 (<code>fol. 89r–91v</code>, maj <strong>1759 r.</strong>) dokumentują zakupy nieruchomości nad stawiskiem przez <strong>Szymona Nowackiego</strong> (ogródek od <strong>Antoniego Suliczyńskiego</strong> za <code>30 złp</code> i plac od wdowy <strong>Wawrzyńcowej Posuniakowej</strong> za <code>20 złp</code>, #184–#186), manifestację cechmistrza <strong>Kazimierza Młynarskiego</strong> i towarzysza <strong>Jakuba Pawłowskiego</strong> przeciw <strong>Piotrowej Potokowiczowej</strong> (#185) oraz głośny spór między ławnikiem <strong>Antonim Suliczyńskim</strong> a dawnym rajcą <strong>Wojciechem Potokowiczem</strong> o sprzedaż niwki <em>Koszykowskiej</em> za <code>50 złp</code> (wraz z dubletem mikrofilmowym karty <code>fol. 91r</code> na #188–#189 i finałową intromisją z 25 V 1759 r., #190).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXI: Wielki kredyt Irzaka Wydorowicza (1500 złp) i list gończy Kasztelana Kryńskiego (skany 191–195)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 92r–94r</code> (#191–#195) zachowało się świadectwo z <strong>6 maja 1754 r.</strong> potwierdzające spłatę przez starozakonnego obywatela kraśnickiego <strong>Irzaka Wydorowicza</strong> ogromnego kredytu <code>1500 złp</code> wobec <strong>Imci Pana Grabkowskiego</strong> z kwitem od <strong>Boguckiego</strong> i autografem pisarza <strong>Michała Ignacego Krzywickiego</strong> (#191–#192). Kolejne wpisy z maja <strong>1759 r.</strong> obejmują skargę mieszczanina urzędowskiego <strong>Pawła Gatkowskiego</strong> na <strong>Kazimierza Ćwieka</strong> (#193), spór targowy o konie z jarmarku (#194–#195) oraz rekwizycję (list gończy) Kasztelana <strong>Kryńskiego</strong> za zbiegłymi poddanymi z Trzydnika — <strong>Łabikiem Aronowiczem</strong>, <strong>Janem Ogrodniczkiem</strong> i <strong>Józefem Kuchtakiem</strong> (#195).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXII: Libertacja Grzegorza Wolaka, sprawa Heleny po Herszku i bracia Pilaszkiewiczowie (skany 196–200)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 8 (#196–#200, <code>fol. 94v–96v</code>, 21–23 V <strong>1759 r.</strong>) zawiera manifestację starozakonnej wdowy <strong>Heleny po Herszku</strong> przeciw <strong>Piotrowej Potokowiczowej</strong> o pobicie (#197), roczną libertację podatkową udzieloną <strong>Grzegorzowi Wolakowi</strong> od ciężarów miejskich i dworskich (z zachowaniem podatków skarbowych, #197), wyrok grzywien i wieży przeciw <strong>Kazimierzowi Ćwiekowi</strong> w sprawie o szkapę (#198–#199), ostrą manifestację <strong>Stanisława Pilaszkiewicza</strong> przeciw bratu <strong>Wawrzyńcowi</strong> o <code>20 złp</code> schedy ojcowskiej (#199–#200) oraz plenipotencję <strong>Pawła Gatkowskiego</strong> dla <strong>Jana Piestawskiego</strong> (#200).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXIII: Wielki proces rodzinny Pilaszkiewiczów i obyczajowość dziewosłębów (skany 201–211, 216–217)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 9 (<code>fol. 97r–101v, 104r–104v</code>, 23–30 V <strong>1759 r.</strong>) zdominowane jest przez wielowątkowy proces między <strong>Wawrzyńcem Pilaszkiewiczem</strong> a jego ojcem, burmistrzem <strong>Grzegorzem Pilaszkiewiczem</strong>, z udziałem braci <strong>Stanisława</strong> i <strong>Tomasza</strong> (#202–#203, #204–#205 dublet mikrofilmowy <code>fol. 98v</code>, #206–#211, #216–#217). Złożone pod przysięgą przed Krucyfiksem zeznania <strong>Kazimierza Młynarskiego</strong> (#206–#207) i <strong>Matyasza Pruzińskiego</strong> (#209–#210) dostarczają unikatowego obrazu staropolskich dziewosłębów, zrękowin u ojca panny młodej <strong>Mateusza Kramarza</strong>, obietnic posagu (<code>12 talarów bitych</code>, ogród i suknia) oraz sporu o dokumenty rodzinne przechowywane u starszego brata <strong>Tomasza</strong> (#216–#217).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXIV: Bójka z karabinem u Marcowicza i Łaty oraz manifestacja przeciw wójtowi Krzywickiemu (skany 211–216)</h2>
          <div class="chapter-content">
            <p>Akta z 29–30 V <strong>1759 r.</strong> (<code>fol. 101v–104r</code>) obejmują niezwykle szczegółową obdukcję ran <strong>Andrzeja Marcowicza</strong> (#211–#212) oraz kontrmanifestację jego ojczyma, winiarza <strong>Bartłomieja Łaty</strong>, o porwanie się pasierba do nabitego karabinu i wyrwanie broni (#212–#213). Wyrok z 30 V 1759 r. (#214–#216) nakłada na ojczyma karę <code>7 grzywien</code>, a na pasierba dwie Msze Święte, nakaz ustąpienia z domu przed niedzielą i przeproszenia ojczyma w urzędzie. W tym samym czasie cechmistrz szewski <strong>Kazimierz Młynarski</strong> wniósł manifestację przeciw wójtowi kraśnickiemu <strong>Michałowi Ignacemu Krzywickiemu</strong> o uderzenie i wybicie laską z ławicy (#214), a ławnik <strong>Jan Szubertowski [Szubartowski]</strong> procesował się z rajcą <strong>Stanisławem Bryszkiewiczem</strong> o chałupkę przy młynie (#213–#214).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXV: Sprawa szlachecka o zbiega Pastusiaka i deprekacja wobec ks. Kaptarskiego (skany 217–220)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 104v–106r</code> (#217–#220) zapisano przyjęcie prawa miejskiego w Kraśniku przez <strong>Grzegorza Kowalskiego [Kowalczyka]</strong> (#217), proces szlachcica <strong>Wojciecha Judnickiego</strong>, administratora włości miecznika <strong>Łazęckiego</strong>, przeciw deputatowi <strong>Marcinowi Morelowi</strong> o zbiegłego parobka <strong>Wojciecha Pastusiaka</strong>, zakończony uroczystą rotą przysięgi Morela (#218–#219), a także głośną sprawę z <strong>8 VI 1759 r.</strong> o znieważenie duchownego <strong>JMci X. Kaptarskiego</strong>, w której pozwani <strong>Antoni Okoń</strong> oraz <strong>Marcin</strong>, <strong>Antoni</strong> i <strong>Michał Posuniakowie</strong> wraz z całym magistratem złożyli uroczystą deprekację (#219).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXVI: Podział plonu z niwki Soteckiej, plenipotencja Szlomy i sukcesja Kowalczyków (skany 220–225)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 9 (<code>fol. 106r–108v</code>, 11 VI <strong>1759 r.</strong>) zawiera obdukcję cieśli <strong>Szymona Bieteckiego</strong> (#220–#221), plenipotencję starozakonnego <strong>Szlomy</strong> podpisaną po hebrajsku (#221–#222), spór burmistrza <strong>Łukasza Krzeszowskiego [Kreszowskiego]</strong> z deputatem <strong>Marcinem Morelem</strong> o areszt i zbiór z <em>niwki Soteckiej</em> zakończony wyrokiem podziału plonu w stosunku <code>1:2</code> i apelacją Morela do sądów najwyższych (#220, #222–#223), zeznania w sprawie kwatery <em>Jasińskowskiej</em> sięgające pamięcią <code>60 lat</code> wstecz (#221, #223–#224) oraz uregulowanie sukcesji <em>Stasiowskiej</em> między braćmi <strong>Grzegorzem</strong> i <strong>Franciszkiem Kowalczykami</strong> a <strong>Kazimierzem Tokarskim</strong> za spłatą <code>25 zł</code> (#224–#225).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXVII: Areszty rodzinne Rachoniów z Morelem i sprzedaż browaru Irzakówny (skany 226–232)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 10 (<code>fol. 109r–112r</code>, czerwiec <strong>1759 r.</strong>) ukazuje obdukcję <strong>Walentego Szafrańskiego</strong> przeciw cechmistrzowi <strong>Kazimierzowi Młynarskiemu</strong> (#226), kontynuację sporu <strong>Jakuba Jasińskiego</strong> z <strong>Grzegorzem Kowalczykiem</strong> o grunty <em>Stasiowskie</em> (#227, #230), areszt deputata <strong>Marcina Morela</strong> na domostwo szwagra <strong>Kazimierza Rachunia [Rachonia]</strong> (#228), sprzedaż połowy browaru przez starozakonną <strong>Chanę Irzakównę</strong> braciom <strong>Herszkowi</strong> i <strong>Szmulowi Leybusiewiczom</strong> za <code>90 zł</code> (#229) oraz wyrok <code>7 grzywien</code> na <strong>Łukasza Rymarczyka</strong> za pobicie pasierbicy <strong>Antoniego Pałki</strong> (#230–#232).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXVIII: Instygator Zratkowski, młyny grobelne Bieteckiego i spór wójta z burmistrzem (skany 233–239)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 112v–115v</code> (25–27 VI <strong>1759 r.</strong>) zapisano wyrok chroniący instygatora miejskiego <strong>Andrzeja Zratkowskiego</strong> przed dyfamacją ze strony <strong>Walentego Rachunia [Rachonia]</strong> (#233, #237) oraz wadium <code>14 grzywien</code> w sprawie tegoż z <strong>Marcinem Morelem</strong> (#236, #239). Równolegle <strong>Łukasz Pałka</strong> oskarżył młynarza grobelnego <strong>Jakuba Bieteckiego</strong> (#233–#234), starozakonna <strong>Feyga Słapianka</strong> procesowała się z dawnym rajcą <strong>Antonim Petrykowskim</strong> o naczynia browarne (#235–#236), a wójt <strong>Michał Krzywicki</strong> wniósł manifestację przeciw burmistrzowi <strong>Stanisławowi Krzeszowskiemu</strong> i <strong>Antoniemu Okoniowi</strong> (#238).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXIX: Kotły blinowskie (79 i 45 funtów miedzi) oraz rewizja przeciwpożarowa kominów (skany 239–245)</h2>
          <div class="chapter-content">
            <p>Wpisy z końca listopada i grudnia <strong>1759 r.</strong> (<code>fol. 115v–118v</code>) przynoszą szczegółową rewizję miedzianych kotłów propinacji blinowskiej (<code>79 funtów</code> kocioł gorzałczany, <code>45 funtów</code> kocioł piwny) odebranych przez arendarza <strong>Abrachowicza Wolfa</strong> za dzierżawy skarbnika chełmskiego <strong>Brocha</strong> (#240), sprzedaż pół ćwierci pola na <em>Piaskach</em> za <code>21 zł</code> przez <strong>Annę z Tokarzów Myśliwcową</strong> (#241), spór ławnika <strong>Franciszka Jurandkiewicza</strong> z <strong>Benedyktem Kawką</strong> (#241–#242, #244) oraz unikatową rewizję przeciwpożarową kominów u <strong>Złoty</strong> i <strong>Majera Struskiego</strong> przeprowadzoną przez ławników <strong>Suliczyńskiego</strong> i <strong>Zadeta</strong> (#244).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XL: Kredyt batorski na 720 zł, dobra opata koprzywnickiego i białogłowa Ziomkowa (skany 245–250)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 10 (<code>fol. 118v–121r</code>) dokumentuje wyrok na <strong>Mikołaja Biegaya</strong> w sprawie czerwonego złotego (przeliczonego na <code>17 zł</code> + <code>12 zł</code> prowizji za 9 lat) dla dóbr chorążyny <strong>Łubieńskiej Wybranowskiej</strong> (#245), zeznanie <strong>Dominika Frankiewicza</strong> o spłacie trzech kart dłużnych (<code>720 zł</code>) przez <strong>Tomasza Michałka z Batorza</strong> na rzecz <strong>Szlomy Herszkowicza</strong> (#245–#246), zatarg <strong>Antoniego Bilskiego</strong> z Zakrzówka (poddany opata koprzywnickiego) z <strong>Janklem</strong> (#246–#248) oraz zeznania <strong>Tomasza</strong> i <strong>Stanisława Pilaszkiewiczów</strong> o białogłowie <strong>Ziomkowej</strong> i miarce mąki w domu burmistrza <strong>Grzegorza Pilaszkiewicza</strong> (#249–#250).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLI: Dział spadkowy sióstr Bartoszek i sprawa próby otrucia żony burmistrza (skany 251–260)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 11 (<code>fol. 121v–125v</code>, lipiec <strong>1759 r.</strong>) zawiera zamknięcie zeznań w sporze <strong>Pilaszkiewiczów</strong> (#251), obdukcję <strong>Antoniego Okonia</strong> przeciw majstrowi szewskiemu <strong>Szymonowi Nowackiemu</strong> (#251–#252), sprzedaż browaru <strong>Majera Szlasowicza</strong> dla <strong>Herszka Haymowicza</strong> (#252–#254, dublet mikrofilmowy <code>fol. 122v</code>), szczegółowy dział spadkowy czterech sióstr z domu <strong>Bartoszek</strong> (córki <strong>Kazimierza Bartosza</strong> i <strong>Marianny Tokarzówny</strong>) ze sporem <strong>Stanisława Wójcika</strong> przeciw <strong>Jakubowi Ryżykowi</strong> o spaloną chałupę (#253–#255, #257–#258) oraz sensacyjne oskarżenie burmistrza <strong>Łukasza Krzeszowskiego</strong> przeciw <strong>Agnieszce Posuniakównie</strong> o wsypanie trucizny do potrawy jego żony (#258–#260).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLII: Bójki na łące, browar za 600 złp i pozew Zamku Zamojskiego dla kahałów (skany 261–267)</h2>
          <div class="chapter-content">
            <p>Skany #261–#267 (<code>fol. 126r–129r</code>, 18–30 VII <strong>1759 r.</strong>) dokumentują gwałtowny zatarg na kosy i widły między <strong>Wojciechem Pałką</strong> a <strong>Mikołajem Nowakiem</strong> o siano na łące (#261–#265, #267), zakup ćwierci <em>Ćwiekowskiej</em> przez <strong>Józefa Nowaczyka</strong> (#261–#263), intromisję <strong>Szamela Haymowicza</strong> na browar nabyty za <code>600 złp</code> (#265–#266) oraz łacińską relację woźnego <strong>Andrzeja Surowiaka</strong> o doręczeniu pozwu Sądu Komisarskiego Zamku Zamojskiego (z udziałem starosty <strong>Jana Jakuba Zamoyskiego</strong>, dziekana <strong>Aleksandra Trembińskiego</strong> i sędziego <strong>Franciszka Grzymały Dzierżanowskiego</strong>) dla kahałów w Kraśniku i Turobinie (#266–#267).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLIII: Organista Frankiewicz, młynarz grobelny Bietecki i libertacja Piurkowskiego (skany 267–273)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 129r–132r</code> (30 VII – 6 VIII <strong>1759 r.</strong>) odnotowano proces deputata <strong>Marcina Morela</strong> przeciw dawnemu rajcy <strong>Antoniemu Tokarzowi</strong> o pomówienie na sesji bractwa z zeznaniem organisty kraśnickiego <strong>Dominika Frankiewicza</strong> (#267–#269), manifestację <strong>Mikołaja Nowaka</strong> przeciw burmistrzowi <strong>Łukaszowi Krzeszowskiemu</strong> (#269–#270), skargę <strong>Piotra Tokarczyka</strong> na młynarza grobelnego <strong>Jakuba Bieteckiego</strong> (#270), manifestacje służącego <strong>Józefa Skórzyńskiego</strong> (#271), spory <strong>Andrzeja Łypki</strong> z <strong>Wojciechem Curką</strong> (#272–#273) oraz sześciotygodniową libertację budowlaną dla nowego osadnika <strong>Sebastiana Piurkowskiego</strong> (#273).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLIV: Obdukcje cechowe szewców i sprawa poddanych ze wsi Stróża (skany 274–275)</h2>
          <div class="chapter-content">
            <p>Końcowe karty Partii 11 (<code>fol. 132v–133r</code>, 6–27 VIII <strong>1759 r.</strong>) przynoszą wzajemne obdukcje pierwszego cechmistrza kunsztu szewskiego <strong>Kazimierza Młynarskiego</strong> oraz majstra <strong>Szymona Nowackiego</strong> na tle kłótni o kozy i sądowego <strong>Jana Okonia</strong> (#274–#275), a także początek przesłuchań w sprawie poddanego <strong>Matyasza Ptaszczyka</strong> ze wsi <em>Stróża</em> przeciw mieszczaninowi kraśnickiemu <strong>Pawłowi Strudze</strong> o bójkę w gospodzie, z zeznaniem świadka <strong>Matyasza Pirika</strong> (#275).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLV: Zakończenie warstwy 1759 r. i otwarcie starszego protokołu z 1749 r. (skany 276–285)</h2>
          <div class="chapter-content">
            <p>Skany #276–#278 (<code>fol. 133v–134v</code>, 27–29 VIII <strong>1759 r.</strong>) zamykają letnią sesję 1759 r. wyrokiem w sprawie poddanego ze <em>Stróży</em> <strong>Matyasza Ptaszczyka</strong> przeciw <strong>Pawłowi Strudze</strong> (#276–#277) oraz wyrokiem <strong>Antoniego Suliczyńskiego</strong> przeciw <strong>Stanisławowi Posuniakowi</strong> o pożyczoną poduszkę (#277–#278). Od karty <code>fol. 135r</code> (#279) rozpoczyna się wszyta w księgę starsza warstwa protokołów z <strong>1749 r.</strong>, obejmująca proces <strong>Michała Posuniaka</strong> z <strong>Łukaszem Krzeszowskim</strong> o chałupę z 1745 r. (#279, #281–#283), rozliczenie pasieczne <strong>Mikołaja Nowaczka</strong> (#280), zatarg <strong>Marcina Morela</strong> z żołnierzem garnizonu <strong>Janem Politańskim</strong> o podarty kołman (#284–#285) oraz manifestację szlachcica <strong>Stanisława Zaruskiego</strong> przeciw złotnikowi <strong>Herszkowi Abraamowiczowi</strong> o sygnet i wyrwaną szablę (#285–#286).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLVI: Kramarze na rynku (zarzut bękarctwa), kradzież owsa i posag z Pasieki (skany 286–292)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 138v–141v</code> (z lipca–sierpnia i stycznia–lutego <strong>1749 r.</strong>) odnotowano dalsze spory <strong>Posuniaka</strong> z <strong>Krzeszowskim</strong> z wzmianką o odpuście św. Otylii w Urzędowie (#286–#288), proces kramarzy <strong>Mateusza Szudłta</strong> i <strong>Michała Nowickiego</strong> o miejsce na rynku i obowiązek okazania metryki chrztu dla odparcia zarzutu bękarctwa (#288–#289), sprawę handlu wieprzami dla kuchni <strong>Wybranowskiego</strong> (#290), rewizję skradzionego owsa burmistrza <strong>Szymona Szankiewicza</strong> u <strong>Jana Fisiera</strong> z karą grzywien na rzecz kaplicy Różańcowej (#291–#292) oraz zapis posagu chłopskiego córki <strong>Kazimierza Bakałarczyka</strong> ze wsi <em>Pasieka</em> (#292).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLVII: Wszyty rejestr przyjęć do prawa miejskiego (1761–1766) i browar Taśmienickiego (skany 293–297)</h2>
          <div class="chapter-content">
            <p>Między kartami z 1749 r. zachowała się wszyta węższa karta (<code>fol. 142r–142v</code>, #293–#294) z bezcennym wykazem <strong>39 mieszczan</strong> składających przysięgę na prawo miejskie w Kraśniku w latach <strong>1761–1766</strong>. Kolejne karty z lutego i marca <strong>1749 r.</strong> (<code>fol. 143r–144r</code>, #295–#297) zawierają ugodę o złamaną nogę kobyły, protest wicecechmistrza <strong>Antoniego Lewińskiego</strong>, skargę <strong>Dawida Pekowicza</strong> przeciw <strong>Moszkowi Abraamowiczowi</strong> o zepsucie waru miodu w browarze <strong>Jakuba Taśmienickiego</strong> (#295–#296), libertację budowlaną <strong>Macieja Żądała</strong> (#296) oraz dekret w sprawie zastawionego pasa spalonego podczas dawniejszego pożaru Kraśnika (#297).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLVIII: Przysięga w synagodze, pomówienie na elekcji i śledztwo o podpalenie (skany 298–300)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 12 (<code>fol. 144v–145v</code>, marzec <strong>1749 r.</strong>) dokumentuje nakaz przysięgi <strong>Wigdora Leybowicza</strong> w starożytnej synagodze kraśnickiej (#298), skrypt <strong>Macieja i Marianny Łysaków</strong> na <code>29 zł</code> zgodnie z rozkazem Trybunału Zamojskiego (#298), surowy wyrok na <strong>Pawła Biegaya</strong> (<code>8 grzywien</code> aktorom, <code>4 grzywny</code> sądowi, tydzień więzienia) za publiczne pomówienie burmistrza <strong>Grzegorza Pilaszkiewicza</strong> i <strong>Antoniego Tokarza</strong> podczas elekcji (#299–#300) oraz zeznania parobka <strong>Jana Klimka</strong> i <strong>Jakuba Maziarczyka</strong> w śledztwie dotyczącym podpalenia zabudowań <strong>Jana Ćwieka</strong> (#299–#300).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLIX: Spory o długi sprzed 58 lat, barcie leśne i kompromis synagogi (skany 301–308)</h2>
          <div class="chapter-content">
            <p>Skany #301–#308 (<code>fol. 146r–149v</code>, marzec–kwiecień <strong>1749 r.</strong>) dokumentują spory spadkowe sięgające korzeniami do roku 1727–1729 i końca XVII w.: proces <strong>Reiny Gąsiorczykowej</strong> z Budzynia z zięciem <strong>Wawrzyńcem Jesiem</strong> o kwaterę <em>Pilachowską</em> (#301), zastaw ogródka <em>Rymarzowskiego</em> (#301–#302), dochodzenie przez <strong>Wojciecha Tokarczyka</strong> długu sprzed <code>58 lat</code> na <strong>Bartłomieju Łapce</strong> (#303), wyrok na <strong>Bartłomieja Czoleja</strong> za wycięcie pszczół z barci (#303–#304), wielki kompromis starszych synagogi kraśnickiej (<strong>Icek Oszya</strong>, <strong>Dawid Leyzorowicz</strong>, <strong>Berek Abraamowicz</strong>) z <strong>Ickiem Jarosławskim</strong> pod wadium <code>100 grzywien</code> (#304–#305), sprawę staja <em>Pętlikowskiego</em> na <em>Piaskach</em> (#305) oraz dział <strong>Ewy Tokarzówny</strong> z <strong>Wojciechem Wilczyńskim</strong> (#306–#308).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział L: Uniwersał Trybunału Zamojskiego (1749) oraz proces i wyrok za podpalenie (skany 309–315)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 150r–153r</code> (maj <strong>1749 r.</strong>) zachowała się kopia bezcennego <strong>Uniwersału Trybunału Zamojskiego</strong> z 7 V 1749 r. (podpisanego przez notariusza <strong>Łukasza Derberdaszowicza</strong>), nakazującego wójtom i burmistrzom 8 miast Ordynacji Zamojskiej zszycie i przywiezienie ksiąg sądowych do Zamościa (#310). Równolegle rozstrzygnięto dramatyczny proces o podpalenie zabudowań <strong>Antoniego Wilczyńskiego</strong> i <strong>Jakuba Maziarczyka</strong>: po czterokrotnym przesłuchaniu parobka <strong>Jana Klimka</strong> sąd uznał <strong>Katarzynę Ćwiekównę</strong> winną podpalenia (wskazując na karę spalenia żywcem), lecz z powodu jej stanu umysłu zasądził od rodziców <strong>Jana i Anny Ćwieków</strong> odszkodowanie <code>150 zł</code> i <code>40 zł</code> (#311–#315). Tę sekwencję zamyka wycena majątku <strong>Wojciecha Jardzyka</strong> (<code>277 zł</code>) i podział spadkowy wdowy <strong>Zofii Jardzykowej</strong> (#315–#316).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LI: Mediacje rodzinne Madeyczyków, fałszywa taksa i młyn Szubartowskiego (skany 316–320)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 153v–155v</code> (koniec maja i początek czerwca <strong>1749 r.</strong>) ukazują sprawę winiarza <strong>Matyasza Brudziaka</strong> o kradzież gorzałki żydówce <strong>Nesze Eliaszowej</strong> (#316), mediację sądową w konflikcie <strong>Mikołaja Nowaczka</strong> z zięciem <strong>Marcinem Madeyczykiem</strong> (#316–#318), ukaranie taksatorów <strong>Łukasza Krzeszowskiego</strong> i <strong>Tomasza Młynarczyka</strong> za niesprawiedliwe zawyżenie szkody w zbożu <strong>Jana Michała Dąbrowskiego</strong> przeciw <strong>Wawrzyńcowi Wróblowi</strong> (#318–#319) oraz dekret nakazujący <strong>Janowi Szubartowskiemu</strong> zwrot 3 ćwierci zboża zaginionego w jego młynie wraz z zakazem samowolnego pytlowania w nocy (#319–#320).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LII: Obrona czci arendarki Wechny i Chai oraz zatrzymany transport do Wrocławia (skany 321–325)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 13 (<code>fol. 156r–158r</code>, 11–16 VI <strong>1749 r.</strong>) przynosi barwne akta obyczajowe i handlowe kahału kraśnickiego: dochodzenie arendarki wdowy <strong>Wechny Janklowej</strong> i jej siostry <strong>Chai</strong> przeciw <strong>Żydówce Reyzie</strong> o zniesławienie wymyślonym snem przed 18 starszymi synagogi (#321–#323), proces <strong>Piotra Mazurka</strong> z Ziemiańskiej Rzeczycy przeciw <strong>Józefowi Jardzykowi</strong> i zbiegłemu <strong>Janowi Tokarczykowi</strong> (#323–#324), spór <strong>Grzegorza Pilaszkiewicza</strong> z szafarzem <strong>Wojciechem Frankiewiczem</strong> (#324–#325) oraz manifestację <strong>Eliasza Moskowicza</strong> i jego syna <strong>Szmula</strong> przeciw starszemu synagogi <strong>Berkowi Abraamowiczowi</strong> o zatrzymanie pod klątwą furmanów wiozących towary do <strong>Wrocławia</strong> (#325).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LIII: Sprawy z czerwca–lipca 1749 r. — długi po ks. Putehłopskim, obdukcja krawca Nissyna i bójka ławnika z młynarzem (skany 326–332)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja chronologiczna roku <strong>1749</strong> (<code>fol. 158v–161v</code>, 18 VI – 14 VII 1749 r.) otwiera sprawę długu <code>245 zł</code> przekazanego przez umierającego ks. kustosza <strong>Stanisława Putehłopskiego</strong> na rzecz ks. kustosza <strong>Jana Kozłowskiego</strong> przeciw <strong>Wojciechowi Łakowskiemu</strong> ze wskazaniem na świadectwo młynarza górnego <strong>Jakuba Bieteckiego [Bieleckiego?]</strong> (#326), wyrok w sprawie <strong>Wulfa Ickowicza</strong> z przysięgą w bożnicy na rotale (#327) oraz drastyczną obdukcję ran pobitego krawca <strong>Nissyna Jakubowicza</strong> i jego żony <strong>Itki</strong> przez kaprala <strong>Dobrowolskiego</strong>, zakończoną ugodą za <code>6 talarów bitych</code> (#327, #329). Na kartach #328–#332 odnotowano też kradzież sukna kupca <strong>Szymona Frankiewicza</strong> przez parobka z Wilkołaza, barwną bójkę ławnika <strong>Antoniego Pilaszkiewicza</strong> z młynarzem <strong>Janem Szubartowskim</strong> z użyciem łopaty chlebowej i zydla (#329–#332) oraz ugodę pobitego poddanego <strong>Wojciecha Stefanka</strong> z ks. administratorem <strong>Zaskim</strong> za <code>10 zł</code> przy udziale wójta wilkołaskiego <strong>Jana Chomika</strong> (#332).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LIV: Przemieszana składka z lat 1734–1735 — obdukcje z dóbr wicegerenta Domoradzkiego i komplanacje miejskie (skany 333–336)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 162r–163v</code> (dawna paginacja <code>161</code>) stanowią wszyty wtórnie na końcu woluminu starszy sekstern z lat <strong>1734–1735</strong>. Zawiera on inkwizycję z instancji <strong>Jana Pastuchy</strong> o uderzenie szklanką w twarz <strong>Wojciecha Łakowskiego</strong> za <code>10 gr</code> od pasania jałówki (#333), obdukcje ciężko pobitych Żydów <strong>Lewka Szmulowicza</strong> i <strong>Abusia Jachymowicza</strong> (z 21 IV 1734 r.) przez syna gospodarza dworskiego z części śp. <strong>Słowickiego</strong>, a wówczas wicegerenta lubelskiego <strong>Stanisława Domoradzkiego</strong> (#333–#334), komplanację <strong>Szymonowej Pinkwasowej</strong> o pobicie na jarmarku św. Marcina z okazji soli w piwie (#335) oraz zeznania byłego wójta <strong>Grzegorza Rycerza</strong> i świadków bójki <strong>Mikołaja Grymka</strong> z kowalem (#335–#336).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LV: Wyklejka Sądu Pokoju z 1820 r., metryczka mikrofilmu z 1959 r. i bilans całej Jednostki 24 (skany 337–339)</h2>
          <div class="chapter-content">
            <p>Wolumin zamykają dwie karty wtórnie użytej makulatury introligatorskiej z XIX w.: drukowany formularz <strong>Sądu Pokoju Powiatu Kraśnickiego</strong> z dnia <code>12 IV 1820 r.</code> (Nr <code>465</code>) w sprawie zaświadczenia dla jedynaka (#337–#338) oraz metryczka końcowa mikrofilmu nr <code>110403</code> z <code>30 X 1959 r.</code> (#339). Pełne opracowanie <strong>100% skanów (339 z 339)</strong> Jednostki 24 potwierdza jej złożoną, wielowarstwową strukturę kodykologiczną (<code>1682–1776</code> z głównymi ciągami z lat 1682–1689, 1734–1735, 1749 i 1754–1760) oraz dokumentuje <strong>873 unikalne profile</strong> mieszczan, przedmieszczan, chłopów poddanych, duchowieństwa i kahału kraśnickiego.</p>
          </div>
        </article>'''

analytics_html = '''        <article class="analytic-card">
          <h2 class="card-title">📦 1. Kodykologia Księgi Nr 11 i wyklejka XIX-wieczna (skany #1–#5)</h2>
          <div class="card-content">
            <p>Wolumin <strong>35/40/0/1/24</strong> (dawna sygnatura <strong>Nr 11</strong>, mikrofilm <code>110403</code>, format <code>33,5 × 21,5 cm</code>, <code>339</code> skanów) zawiera okładkę z wykazem roczników 1682–1776 (#4) oraz wtórnie użytą wyklejkę z drukowanym formularzem roty przysięgi (#5).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 2. Spór spadkowy Parsiny i dublet mikrofilmowy fol. 4v (#7–#8, #12–#13)</h2>
          <div class="card-content">
            <p>Kontynuacja procesu <strong>Katarzyny Parsiny</strong> przeciw rajcy <strong>Marcinowi Sitarskiemu</strong> (#7–#8) łączy Jednostkę 24 bezpośrednio z aktami Jednostki 23, a skany #12–#13 stanowią zidentyfikowany dublet mikrofilmowy karty <code>fol. 4v</code>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⛪ 3. Wyderkaf Konwentu Kraśnickiego od braci Wardęgów — 50 złp (#17–#20)</h2>
          <div class="card-content">
            <p>Organista <strong>Jan Strzelowski</strong> jako plenipotent Konwentu Kraśnickiego dochodził w grudniu 1683 r. zaległego wyderkafu od sumy głównej <code>50 złp</code> obciążającej braci <strong>Jakuba i Wojciecha Wardęgów</strong> oraz <strong>Magierowskiego</strong> (#17–#20).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏡 4. Podlesie, Zarasów i gospoda cechu szewskiego w 1682 r. (#21, #24–#25)</h2>
          <div class="card-content">
            <p>Zeznanie 60-letniego <strong>Kaspra Świstka</strong> (#24), sprzedaż chałupki na Podlesiu za <code>66 złp</code> (#25) oraz protestacja szewca <strong>Sebastiana Świderskiego</strong> (#25) ukazują realia własnościowe i cechowe Kraśnika w 1682 r.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🍺 5. Inkwizycja propinacji kraśnickiej z 16 V 1776 r. (#29–#30)</h2>
          <div class="card-content">
            <p>Przeskok do 1776 r. odsłania zeznania Żydów <strong>Arona Cudykiewicza</strong> i <strong>Jury Winiarza</strong> oraz parobków przeciwko <strong>Janowi Szubartowskiemu</strong> o nadużycia przy słodach nad mytem w winnicy skarbowej (#29–#30).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">📜 6. Konstytucja Sejmowa z 13 IV 1775 r. — Podymne Generalne (#31–#36)</h2>
          <div class="card-content">
            <p>Pełny wpis ustawy podatkowej z 1775 r. dokumentuje ogólnopolskie taryfy kominowe (<code>4–16 złp</code> w miastach, <code>7 złp</code> we wsiach woj. lubelskiego) oraz obowiązek zaprzysięgania rejestrów przez magistraty (#31–#36).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🎨 7. Mistrzowie malarscy z Opatowa i dramat rodzinny Pilaszkiewiczów (#41, #43, #45)</h2>
          <div class="card-content">
            <p>Własnoręczne podpisy malarzy <strong>Józefa Dereszowskiego</strong> i <strong>Franciszka Sowińskiego</strong> przy ugodzie z 13 IX 1757 r. (#45) oraz obdukcja rajcy <strong>Grzegorza Pilaszkiewicza</strong> związanego przez własnych synów (#41) ukazują życie społeczne XVIII-wiecznego Kraśnika.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 8. Proces sitarza z Józefowa i bunt ławnika Barankiewicza (#46–#50)</h2>
          <div class="card-content">
            <p>Skazanie ławnika <strong>Franciszka Barankiewicza</strong> za nadużycie władzy wobec przyjezdnego sitarza z Józefowa wywołało jego apelację do <strong>Trybunału Zamojskiego</strong> i manifestację przeciwko całemu składowi sądu wójtowskiego (#46–#50).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🪵 9. Spory cechów i kara chłosty za kontumację z IX 1757 r. (#51–#56)</h2>
          <div class="card-content">
            <p>Konflikt cechu bednarskiego z prezydentem <strong>Łukaszem Kruszowskim</strong> (#51–#52), wyrok chłosty miejskiej dla <strong>Wawrzyńca Posuniaka</strong> (#55) oraz ugoda mularzy <strong>Pastuszków</strong> (#56) ukazują dyscyplinę miejską w 1757 r.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">✡️ 10. Sąd Starszych Kahalnych Kraśnika i arendarze z Włostowic (#64–#65)</h2>
          <div class="card-content">
            <p>Sprawa o skradzione <code>16 dukatów</code> między arendarzami z dóbr Czartoryskich a <strong>Majerem Chaponowiczem</strong> (#64–#65) dokumentuje procedurę przysięgi w synagodze i relacje jurysdykcyjne kahału z magistratem.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🐝 11. Prawo bartne w mieście i dublety mikrofilmowe (#66–#72)</h2>
          <div class="card-content">
            <p>Proces <strong>Józefa Pyszki</strong> o dwa roje pszczół (#66–#69) zakończył się apelacją do Trybunału Zamojskiego, a audyt kodykologiczny ujawnił dwa kolejne dublety mikrofilmowe: <code>fol. 33r</code> (#69–#70) i <code>fol. 33v</code> (#71–#72).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🔥 12. Inspekcje przeciwpożarowe i pomówienie wójta o diabły (#74–#75)</h2>
          <div class="card-content">
            <p>Wizje domków bez kominów z 20 X 1757 r. (#74) ilustrują miejską prewencję pożarową, zaś manifestacja wójta <strong>Michała Krzywickiego</strong> przeciw burmistrzowi <strong>Szymonowi Kańkiewiczowi</strong> (#75) dotyczy rzadkiego zarzutu „częstowania diabłami”.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🤝 13. Interwencja Starszych Kahalnych i fuzja Wierzbickiego (#76–#80)</h2>
          <div class="card-content">
            <p><strong>Berek Starszy Kahalny</strong> powstrzymał Chrzanowskiego przed pobiciem wójta (#76), zaś szlachetny <strong>Antoni Wierzbicki</strong> wygrał spór o fuzję wartości <code>24 złp</code> z <strong>Adamem Szydłem</strong> (#79–#80).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🌳 14. Ćwierć Wardężyńska, Opat Koprzywnicki i areszt Dawidowicza (#82–#87)</h2>
          <div class="card-content">
            <p>Wizja wykopanej „drzewiny rodzącej” na Wardężyńskiej (#82–#83), zeznanie poddanego Opata Koprzywnickiego <strong>Antoniego Kota</strong> (#87) oraz areszt rzeczy <strong>Herszka Dawidowicza</strong> (#87) ukazują relacje majątkowe miasta i okolic.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🎨 15. Cech malarzy Dereżowskiego i sprawa poddanego Łopaty (#89–#93)</h2>
          <div class="card-content">
            <p>Zeznania ucznia <strong>Szymona Kostrzewskiego</strong> i towarzysza <strong>Franciszka Sowińskiego</strong> z pracowni <strong>Józefa Dereżowskiego</strong> (#89–#90, #98) stanowią unikalne źródło do dziejów malarstwa prowincjonalnego.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 16. Zawieszenie rady miejskiej (carebunt activitate) i Ordynacja Zamoyska (#96–#100)</h2>
          <div class="card-content">
            <p>Dekret wójta z 20 IX 1757 r. (#99) zawieszający aktywność burmistrza i rady do czasu oczyszczenia przed <strong>Ordynacją Zamoyską</strong> dokumentuje ostry kryzys ustrojowy w Kraśniku.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏠 17. Zastawy na Podlesiu i dublet fol. 49r (#101–#106)</h2>
          <div class="card-content">
            <p>Zastaw niwki <strong>Adama Posuniaka</strong> za <code>32 złp</code> (#101), zakup domku na Podlesiu przez <strong>Sebastyana Zdybła</strong> za <code>130 złp</code> (#102–#104, z dubletem mikrofilmowym <code>fol. 49r</code> na #102–#103) oraz poręka <code>100 złp</code> dla podstolego owruckiego <strong>Józefa Suchodolskiego</strong> (#105–#106).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🧥 18. Kara „sprawienia żupana” i litkup za niwkę (#107–#112)</h2>
          <div class="card-content">
            <p>Wyrok nakazujący <strong>Antoniemu Okoniowi</strong> sprawienie pobitemu <strong>Marcinowi Skowrońskiemu</strong> nowego żupana obok kary <code>7 grzywien</code> i więzienia „za kłódkę” (#109–#110) oraz relacja z targu o niwkę za <code>40–50 złp</code> i <code>2 tynfy</code> litkupu (#111–#112).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🔥 19. XVII-wieczny „Dekret o Spalenie” i tortury w procesie Budzynia (1689, #113–#116)</h2>
          <div class="card-content">
            <p>Połączony sąd zamkowy administratora <strong>Jakuba Michała Łebowskiego</strong> i miejski wójta <strong>Macieja Janaszkowica</strong> skazał w marcu 1689 r. <strong>Marynę Mazurową</strong> na tortury (<em>ad extraordinarias quaestiones</em>) w procesie o podpalenie wsi Budzyń (#113–#116).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🍺 20. Winiarnia kraśnicka, spadek Chmarowiczowej i ukrop w karczmie Dawida (#117–#125)</h2>
          <div class="card-content">
            <p>Akta z 1755–1756 r. odsłaniają realia kraśnickiej winiarni (#117–#119), procedurę zapisu dożywocia i pogrzebu chrześcijańskiego po <strong>Mariannie Chmarowiczowej</strong> (#121–#122, #125) oraz awanturę u karczmarza <strong>Dawida Majerowicza</strong> z udziałem młynarza grobelnego (#123–#124).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">📜 21. Testament Słomkowskich i spadek po wójcie Marszałkowskim (#127–#130)</h2>
          <div class="card-content">
            <p>Wieloletni spór <strong>Teresy Słomkowskiej</strong> i opiekuna <strong>Antoniego Pilaszkiewicza</strong> z <strong>Antonim Petrykowskim</strong> (#127–#130) oraz sprawa „pierwszego sznura na pogrzeb” po śmierci wójta <strong>Szymona Marszałkowskiego</strong> (#129–#130) ukazują procedury opiekuńcze i testamentowe w Kraśniku.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 22. Konflikt stanowy Macieja Frugi ze szlachcicem Kosteckim i dublet fol. 65v (#135–#137)</h2>
          <div class="card-content">
            <p>Zeznania <strong>Grzegorza Boczkowskiego</strong> o wyproszeniu szlachcica <strong>Samuela Kosteckiego</strong> z domu mieszczanina <strong>Macieja Frugi</strong> (#135–#137, dublet mikrofilmowy karty <code>fol. 65v</code> na #136–#137) dokumentują napięcia obyczajowe między szlachtą a mieszczaństwem.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">📂 23. Folga dla „sieroty” Adamowej i worek papierów ze stodoły (#142–#144)</h2>
          <div class="card-content">
            <p>Sąd miejski rozłożył wdowie <strong>Adamowej</strong> dług <code>6 złp</code> na raty po <code>2 złp</code> rocznie wobec <strong>Szymona Berusia</strong> „jako sierocie” (#142), zaś <strong>Jan Pyszka</strong> dochodził od <strong>Ćwików</strong> zwrotu całego worka dokumentów porwanych ze stodoły (#143–#144).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">✡️ 24. Żydowski mistrz ciesielski Haim, kramnica za 16 dukatów i kahał Leyzorowicza (#148–#150)</h2>
          <div class="card-content">
            <p>Źródła z 1759 r. potwierdzają istnienie żydowskiego magistra ciesielskiego <strong>Haima</strong> (#148), rynek nieruchomości żydowskich (kramnica <strong>Herszka</strong> za <code>16 dukatów</code>, #148–#149) oraz współpracę starszego kahalnego <strong>Leyzorowicza</strong> z sądem wójtowskim (#149).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 25. Kontumacja z prawa magdeburskiego i sprawa Majera Lewkowicza (#152–#157)</h2>
          <div class="card-content">
            <p>Kondemnata na <strong>Antoniego Panka</strong> (<code>7+7 grzywien</code>, #155) powołuje się wprost na prawo magdeburskie, a sprawa <strong>Majera Lewkowicza</strong> (#152–#153) dokumentuje ochronę mienia żydowskich mieszkańców przed wybiciem okien i naczyń.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🧥 26. Napaść na cechmistrza Młynarskiego i transakcje na stawisku (#159–#165)</h2>
          <div class="card-content">
            <p>Zeznania <strong>Wojciecha Stacha</strong> (#159, #161) odtwarzają bójkę braci <strong>Posuniaków</strong> z cechmistrzem <strong>Kazimierzem Młynarskim</strong>, zaś donacja <strong>Zofii Ćwikowej</strong> (#162–#163) i sprawa <strong>Sebestyana Piątkowskiego</strong> (#164–#165) naświetlają rynek niwek.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⛪ 27. Kustosz ks. Smircz Wirner i tenutariusz OO. Franciszkanów (#167–#170)</h2>
          <div class="card-content">
            <p>W aktach z 1760 r. występują obydwa klasztory kraśnickie: Kanonicy Regularni Laterańscy (kustosz ks. <strong>Smircz Wirner</strong>, #167) oraz dobra OO. Franciszkanów (tenutariusz <strong>Walenty Zakrzewski</strong>, #170).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">📜 28. Dekret Trybunału Koronnego i testament Łucji Sobeckiej (#173–#175)</h2>
          <div class="card-content">
            <p>Sprawa schedy po <strong>Łucji Kazimierzowej Sobeckiej</strong> (#173–#175) odsłania kontrolę zwierzchności dworskiej i Ordynacji Zamoyskiej nad ważnością testamentów mieszczańskich oraz spłatę <code>40 złp</code> długu pogrzebowego.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚔️ 29. Szabla Pisarza Krasnostawskiego i dublety mikrofilmowe (#179–#180, #188–#189)</h2>
          <div class="card-content">
            <p>Obdukcja pobicia szablą przez szlachcica <strong>Pisarza Krasnostawskiego</strong> (#179–#180) oraz spór <strong>Suliczyńskiego</strong> z <strong>Potokowiczem</strong> o niwkę <em>Koszykowską</em> (#188–#189) ujawniły dwa kolejne dublety mikrofilmowe: <code>fol. 87r</code> i <code>fol. 91r</code>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏡 30. Topografia stawiska i ugody cechowe pod wadium 14 grzywien (#183–#186)</h2>
          <div class="card-content">
            <p>Dwie ugody z 16 II 1759 r. (#183) zabezpieczono wadium <code>14 grzywien</code>, zaś intromisje <strong>Szymona Nowackiego</strong> (#184–#186) precyzyjnie lokalizują grunty nad rzeczką i stawiskiem w Kraśniku.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">💰 31. Kredyt 1500 złp Irzaka Wydorowicza i list gończy Kasztelana Kryńskiego (#191–#195)</h2>
          <div class="card-content">
            <p>Karta z 1754 r. (#191–#192) dokumentuje rozliczenie kredytu <code>1500 złp</code> starozakonnego <strong>Irzaka Wydorowicza</strong> u <strong>Grabkowskiego</strong>, zaś rekwizycja z 1759 r. (#195) podaje dokładny rysopis ubioru trzech zbiegłych poddanych z Trzydnika.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🛡️ 32. Roczna libertacja podatkowa Grzegorza Wolaka i kontakty z Urzędowem (#197–#200)</h2>
          <div class="card-content">
            <p>Uwolnienie <strong>Grzegorza Wolaka</strong> na rok od ciężarów miejskich i dworskich (#197) oraz spory <strong>Pawła Gatkowskiego</strong> z Urzędowa z <strong>Kazimierzem Ćwiekiem</strong> (#193, #196–#200) ukazują powiązania gospodarcze Kraśnika i Urzędowa.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">💍 33. Staropolskie dziewosłęby i spór Pilaszkiewiczów (#202–#211, #216–#217)</h2>
          <div class="card-content">
            <p>Zeznania <strong>Kazimierza Młynarskiego</strong> (#206–#207) i <strong>Matyasza Pruzińskiego</strong> (#209–#210) opisują zrękowiny <strong>Wawrzyńca Pilaszkiewicza</strong> u <strong>Mateusza Kramarza</strong>, obietnicę <code>12 talarów bitych</code> i dublet mikrofilmowy <code>fol. 98v</code> (#204–#205).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🔫 34. Karabin w sporze rodzinnym i protest przeciw wójtowi Krzywickiemu (#211–#216)</h2>
          <div class="card-content">
            <p>Spór pasierba <strong>Andrzeja Marcowicza</strong> z ojczymem <strong>Bartłomiejem Łatą</strong> o pobicie i nabity karabin (#211–#216) sąsiaduje z rzadką manifestacją cechmistrza <strong>Kazimierza Młynarskiego</strong> przeciw wójtowi <strong>Michałowi Ignacemu Krzywickiemu</strong> (#214).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 35. Zbiegły poddany miecznika Łazęckiego i deprekacja ks. Kaptarskiemu (#218–#219)</h2>
          <div class="card-content">
            <p>Uroczysta rota przysięgi <strong>Marcina Morela</strong> w sprawie zbiegłego parobka <strong>Wojciecha Pastusiaka</strong> (#218–#219) oraz zbiorowe przeproszenie <strong>ks. Kaptarskiego</strong> przez magistrat i <strong>Posuniaków</strong> (#219).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🌾 36. Podział zbioru z niwki Soteckiej (1:2), podpis hebrajski i Urzędów (#221–#225)</h2>
          <div class="card-content">
            <p>Wyrok o podziale plonu między <strong>Łukaszem Krzeszowskim</strong> a <strong>Marcinem Morelem</strong> (#222–#223), podpis hebrajski <strong>Szlomy</strong> (#221–#222) oraz darowizna ojcowizny braci <strong>Kowalczyków</strong> z udziałem mieszczan urzędowskich (#224–#225).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🍺 37. Sprzedaż browaru Chany Irzakówny i rodzina Rachoniów (#228–#229, #236)</h2>
          <div class="card-content">
            <p>Starozakonna <strong>Chana Irzakówna</strong> sprzedała połowę browaru za <code>90 zł</code> braciom <strong>Leybusiewiczom</strong> (#229), zaś spory <strong>Walentego Rachunia [Rachonia]</strong> ze szwagrem <strong>Marcinem Morelem</strong> zakończyły się wadium <code>14 grzywien</code> (#228, #236).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🔥 38. Rewizja przeciwpożarowa kominów i kotły z Blinowa (#240, #244)</h2>
          <div class="card-content">
            <p>Inwentarz kotłów blinowskich podaje wagę miedzi (<code>79</code> i <code>45 funtów</code>, #240), zaś ławnicy <strong>Suliczyński</strong> i <strong>Zadet</strong> przeprowadzili kontrolę grożących pożarem kominów u piekarza <strong>Złoty</strong> i <strong>Majera Struskiego</strong> (#244).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🪙 39. Kurs czerwonego złotego (17 zł) i skrypt batorski na 720 zł (#245–#246)</h2>
          <div class="card-content">
            <p>Dekret w sprawie dóbr chorążyny <strong>Łubieńskiej Wybranowskiej</strong> ustala wartość czerwonego złotego na <code>17 zł</code> (#245), a zeznanie <strong>Dominika Frankiewicza</strong> ujawnia rozliczenie trzech kart dłużnych na <code>720 zł</code> z Batorza (#246).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏡 40. Dobra opata koprzywnickiego i sprawa Ziomkowej u Pilaszkiewiczów (#247–#250)</h2>
          <div class="card-content">
            <p>Zatarg poddanego z Zakrzówka <strong>Antoniego Bilskiego</strong> z <strong>Janklem</strong> (#246–#248) sąsiaduje z głośnym przesłuchaniem <strong>Tomasza</strong> i <strong>Stanisława Pilaszkiewiczów</strong> o obecność białogłowy <strong>Ziomkowej</strong> w domu ojca (#249–#250).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🧪 41. Sprawa próby otrucia żony burmistrza i dział sióstr Bartoszek (#253–#260)</h2>
          <div class="card-content">
            <p>Oskarżenie <strong>Agnieszki Posuniakówny</strong> o wsypanie trucizny do potrawy żony burmistrza <strong>Łukasza Krzeszowskiego</strong> (#258–#260) oraz komplanacja czterech sióstr z domu <strong>Bartoszek</strong> (wraz z dubletem <code>fol. 122v</code> na #253–#254) ukazują życie codzienne i konflikty sąsiedzkie Kraśnika.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏰 42. Pozew Sądu Zamku Zamojskiego dla kahałów i browar za 600 złp (#265–#267)</h2>
          <div class="card-content">
            <p>Intromisja <strong>Szamela Haymowicza</strong> na browar za <code>600 złp</code> (#265–#266) sąsiaduje z łacińskim pozwem Ordynacji Zamojskiej (<strong>Jan Jakub Zamoyski</strong>, <strong>Aleksander Trembiński</strong>) dla bractw żydowskich w Kraśniku i Turobinie (#266–#267).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🎵 43. Organista Dominik Frankiewicz i libertacja Sebastiana Piurkowskiego (#268, #273)</h2>
          <div class="card-content">
            <p>Zeznanie w sprawie <strong>Morela</strong> z <strong>Tokarzem</strong> potwierdza funkcję <strong>Dominika Frankiewicza</strong> jako organisty kraśnickiego (<code>Organarius Crasn.</code>, #268), zaś <strong>Sebastian Piurkowski</strong> uzyskał 6-niedzielną ulgę budowlaną (#273).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🌾 44. Wzajemne obdukcje szewców i poddani ze wsi Stróża (#274–#275)</h2>
          <div class="card-content">
            <p>Wzajemne obdukcje <strong>Kazimierza Młynarskiego</strong> i <strong>Szymona Nowackiego</strong> (#274–#275) oraz sprawa <strong>Matyasza Ptaszczyka</strong> ze <em>Stróży</em> przeciw <strong>Pawłowi Strudze</strong> (#275) zamykają 11. transzę akt z lata 1759 r.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🕰️ 45. Warstwa z 1749 r.: żołnierz Politański i złotnik Herszek (#279–#286)</h2>
          <div class="card-content">
            <p>Od <code>fol. 135r</code> (#279) księga przechodzi do protokołów z <strong>1749 r.</strong>, przynosząc barwny zatarg mieszczanina <strong>Marcina Morela</strong> z żołnierzem <strong>Janem Politańskim</strong> (#284–#285) oraz spór <strong>Stanisława Zaruskiego</strong> ze złotnikiem <strong>Herszkiem Abraamowiczem</strong> o sygnet (#285–#286).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">📜 46. Zarzut bękarctwa u kramarzy i posag chłopski z Pasieki (#288–#292)</h2>
          <div class="card-content">
            <p>Spór kramarzy <strong>Mateusza Szudłta</strong> i <strong>Michała Nowickiego</strong> wprowadza nakaz okazania metryki chrztu (#289), zaś zapis z <em>Pasieki</em> dokładnie wylicza posag córki <strong>Kazimierza Bakałarczyka</strong> (#292).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🪪 47. Wszyty spis 39 nowych mieszczan Kraśnika z lat 1761–1766 (#293–#294)</h2>
          <div class="card-content">
            <p>Wszyta karta <code>fol. 142r–142v</code> utrwaliła imienny rejestr <strong>39 mieszczan</strong> składających przysięgę na prawo miejskie w latach <strong>1761–1766</strong>, bezcenny dla rekonstrukcji demografii Kraśnika.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🔥 48. Przysięga w synagodze i śledztwo o podpalenie u Jana Ćwieka (#298–#300)</h2>
          <div class="card-content">
            <p>Wyrok w sprawie <strong>Wigdora Leybowicza</strong> odsyła przysięgę do synagogi kraśnickiej (#298), a zeznania parobka <strong>Jana Klimka</strong> i <strong>Jakuba Maziarczyka</strong> rekonstruują wybuch pożaru w zabudowaniach <strong>Jana Ćwieka</strong> (#299–#300).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">📜 49. Uniwersał Trybunału Zamojskiego o oprawie ksiąg 8 miast Ordynacji (#310)</h2>
          <div class="card-content">
            <p>Kopia Uniwersału z <strong>7 V 1749 r.</strong> wzywa magistraty Turobina, Goraja, Janowa, Krzeszowa, Tarnogrodu, Kraśnika, Tomaszowa i Józefowa do zszycia seksternów i przywiezienia ksiąg na Trybunał do Zamościa.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🔥 50. Proces o podpalenie (1749): niepoczytalność i 190 zł odszkodowania (#312–#315)</h2>
          <div class="card-content">
            <p>Sąd uznał <strong>Katarzynę Ćwiekównę</strong> winną podpalenia (wskazując na karę stosu), lecz z uwagi na stan umysłu uwolnił ją od kary śmierci i obciążył rodziców odszkodowaniem <code>150 zł</code> i <code>40 zł</code>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 51. Kara dla taksatorów za zawyżoną wycenę i regulamin młyna (#318–#320)</h2>
          <div class="card-content">
            <p><strong>Łukasz Krzeszowski</strong> i <strong>Tomasz Młynarczyk</strong> zostali ukarani grzywną za zawyżenie szkody u <strong>Dąbrowskiego</strong> (#318–#319), zaś dekret dla <strong>Jana Szubartowskiego</strong> zakazał samowolnego pytlowania (#320).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🚛 52. Handel dalekosiężny Kraśnik–Wrocław i sąd 18 starszych synagogi (#321–#325)</h2>
          <div class="card-content">
            <p>Manifestacja <strong>Wechny i Chai</strong> ukazuje procedurę przed <code>18</code> starszymi synagogi (#322), a skarga <strong>Eliasza Moskowicza</strong> i <strong>Szmula</strong> ujawnia handel towarami z Kraśnika aż do <strong>Wrocławia</strong> (#325).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚔️ 53. Konflikty z garnizonem, duchowieństwem i bójka ławnika z młynarzem (#327–#332)</h2>
          <div class="card-content">
            <p>Obdukcja krawca <strong>Nissyna Jakubowicza</strong> i jego żony <strong>Itki</strong> pobitych przez kaprala <strong>Dobrowolskiego</strong> (ugoda za <code>6 talarów bitych</code>, #327, #329), bójka ławnika <strong>Antoniego Pilaszkiewicza</strong> z młynarzem <strong>Janem Szubartowskim</strong> (#329–#332) oraz ugoda ks. <strong>Zaskiego</strong> za <code>10 zł</code> (#332).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">📂 54. Kodykologiczny powrót do lat 1734–1735 na końcu księgi (#333–#336)</h2>
          <div class="card-content">
            <p>Ostatnie 4 karty tekstu aktowego (<code>fol. 162r–163v</code>) przynoszą przemieszaną składkę z lat <strong>1734–1735</strong>: obdukcje z dóbr wicegerenta <strong>Stanisława Domoradzkiego</strong>, komplanację <strong>Szymonowej Pinkwasowej</strong> oraz inkwizycję byłego wójta <strong>Grzegorza Rycerza</strong>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏛️ 55. Makulatura Sądu Pokoju z 1820 r. i zamknięcie 100% Jednostki 24 (#337–#339)</h2>
          <div class="card-content">
            <p>Jako tylną wyklejkę księgi użyto formularza <strong>Sądu Pokoju Powiatu Kraśnickiego</strong> z <code>12 IV 1820 r.</code> (#337–#338). Zamknięcie <strong>339 / 339 skanów</strong> dokumentuje łącznie <strong>873 unikalne osoby</strong> w Słowniku Genealogicznym.</p>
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
      AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/24 (dawna sygn. 11 / mikr. 110403) [1682–1760]
    </div>
  </div>

  <!-- HERO HEADER -->
  <header class="hero">
    <h1>Akta Miasta Kraśnika – Księga Wójtowsko-Ławnicza i Sądu Łączonego (J24)</h1>
    <div class="subtitle">Księga Wójtowsko-Ławnicza i Sądu Łączonego (1682–1760) • Kompendium kompletne — 100% jednostki (skany 1–339 z 339) • Sygn. 35/40/0/1/24</div>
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
      <span class="tab-badge">Rozdziały I–LV</span>
    </button>
    <button class="tab-btn purple-tab" onclick="switchTab('analytics-tab', this)">
      <span>💡 Karty Analityczne i Odkrycia</span>
      <span class="tab-badge">Karty 1–55</span>
    </button>
  </nav>

  <main class="container">

    <!-- SEKCJA 1: TABELA GŁÓWNA SKANÓW -->
    <section id="main-tab" class="tab-content active">
      <div class="stats-grid">
        <div class="stat-card primary">
          <div class="stat-title">Postęp Indeksacji Jednostki 24</div>
          <div class="stat-value" id="kpiMainCount">__MAIN_COUNT__</div>
          <div class="stat-desc">100% Jednostki 24: skany 1–339 z 339 (fol. 1r–163v, wyklejka 1820, metryki 1959) • AP Lublin</div>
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
          <div class="stat-value">1682–1760 r.</div>
          <div class="stat-desc">55 kart analitycznych • 55 rozdziałów syntezy</div>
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
      const linkUrl = item.link_swa || item.link_archiwum || 'https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990159';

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

output_path = '/home/ubuntu/workspace/Gen/krasnik_j24_kompendium_calosc.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_template)

print(f"Generated {output_path} successfully ({len(html_template)} bytes).")
