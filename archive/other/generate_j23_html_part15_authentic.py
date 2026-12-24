# -*- coding: utf-8 -*-
import json

with open('/home/ubuntu/workspace/Gen/main_data_j23_part15.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j23_part15.json', encoding='utf-8') as f:
    gen_data = json.load(f)

head_part = '<!DOCTYPE html>\n<html lang="pl">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">\n  <meta http-equiv="Pragma" content="no-cache">\n  <meta http-equiv="Expires" content="0">\n  <title>Jednostka 23 – Akta Miasta Kraśnika (1669–1684) | Cyfrowe Kompendium Źródłowe</title>\n  <link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">\n<style>\n    :root {\n      --bg-primary: #0f172a;\n      --bg-secondary: #1e293b;\n      --bg-tertiary: #334155;\n      --text-main: #f8fafc;\n      --text-muted: #94a3b8;\n      --gold-primary: #f59e0b;\n      --gold-glow: rgba(245, 158, 11, 0.25);\n      --purple-accent: #8b5cf6;\n      --accent-cyan: #06b6d4;\n      --border: #334155;\n      --card-bg: rgba(30, 41, 59, 0.85);\n      --success: #10b981;\n    }\n\n    * { box-sizing: border-box; margin: 0; padding: 0; }\n\n    body {\n      font-family: \'Inter\', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;\n      background-color: var(--bg-primary);\n      color: var(--text-main);\n      line-height: 1.6;\n      padding-bottom: 60px;\n    }\n\n    .top-nav {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.75rem 1.5rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      flex-wrap: wrap;\n      gap: 0.5rem;\n    }\n\n    .portal-back-link {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      color: var(--gold-primary);\n      text-decoration: none;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.35rem 0.85rem;\n      border-radius: 6px;\n      background: rgba(245, 158, 11, 0.1);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      transition: all 0.2s;\n    }\n    .portal-back-link:hover {\n      background: rgba(245, 158, 11, 0.2);\n      transform: translateY(-1px);\n    }\n\n    header.hero {\n      background: linear-gradient(180deg, rgba(30, 41, 59, 0.95) 0%, rgba(15, 23, 42, 0.95) 100%);\n      border-bottom: 1px solid var(--border);\n      padding: 2.5rem 1.5rem 2rem;\n      text-align: center;\n      position: relative;\n    }\n\n    h1 {\n      font-family: \'Cinzel\', serif;\n      font-size: 2.2rem;\n      font-weight: 700;\n      letter-spacing: -0.02em;\n      margin-bottom: 0.5rem;\n      color: #fff;\n    }\n\n    .subtitle {\n      color: var(--text-muted);\n      font-size: 1rem;\n      max-width: 850px;\n      margin: 0 auto;\n    }\n\n    /* NAV TABS */\n    .tabs-nav {\n      display: flex;\n      justify-content: center;\n      gap: 0.5rem;\n      padding: 1rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      position: sticky;\n      top: 0;\n      z-index: 40;\n      flex-wrap: wrap;\n    }\n\n    .tab-btn {\n      background: transparent;\n      border: 1px solid transparent;\n      color: var(--text-muted);\n      font-family: \'Inter\', sans-serif;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.6rem 1.2rem;\n      border-radius: 8px;\n      cursor: pointer;\n      display: flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s ease;\n    }\n\n    .tab-btn:hover {\n      color: #fff;\n      background: rgba(255, 255, 255, 0.05);\n    }\n\n    .tab-btn.active {\n      color: #fff;\n      background: var(--bg-tertiary);\n      border-color: var(--border);\n    }\n\n    .tab-btn.gold-tab.active {\n      border-color: rgba(245, 158, 11, 0.5);\n      background: rgba(245, 158, 11, 0.15);\n      color: var(--gold-primary);\n    }\n\n    .tab-badge {\n      background: rgba(255, 255, 255, 0.1);\n      padding: 0.15rem 0.45rem;\n      border-radius: 9999px;\n      font-size: 0.75rem;\n      font-family: \'JetBrains Mono\', monospace;\n    }\n\n    /* KONTENER GŁÓWNY I ZAKŁADKI */\n    .container {\n      max-width: 1500px;\n      margin: 0 auto;\n      padding: 1.5rem;\n    }\n\n    .tab-content { display: none; }\n    .tab-content.active { display: block; }\n\n    /* KARTY KPI */\n    .stats-grid {\n      display: grid;\n      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));\n      gap: 1rem;\n      margin-bottom: 1.5rem;\n    }\n\n    .stat-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1.25rem;\n      position: relative;\n      overflow: hidden;\n    }\n    .stat-card.gold { border-top: 3px solid var(--gold-primary); }\n    .stat-card.purple { border-top: 3px solid var(--purple-accent); }\n    .stat-card.cyan { border-top: 3px solid var(--accent-cyan); }\n    .stat-card.success { border-top: 3px solid var(--success); }\n\n    .stat-title {\n      font-size: 0.85rem;\n      color: var(--text-muted);\n      margin-bottom: 0.35rem;\n      font-weight: 500;\n    }\n    .stat-value {\n      font-size: 1.8rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 700;\n      color: #fff;\n      margin-bottom: 0.25rem;\n    }\n    .stat-desc {\n      font-size: 0.8rem;\n      color: var(--text-muted);\n    }\n\n    .info-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      font-size: 0.9rem;\n      line-height: 1.5;\n    }\n\n    /* KONTROLKI, WYSZUKIWARKA, PRZYCISKI */\n    .controls-panel {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      display: flex;\n      flex-wrap: wrap;\n      gap: 1rem;\n      align-items: flex-end;\n    }\n\n    .control-group {\n      display: flex;\n      flex-direction: column;\n      gap: 0.35rem;\n      flex: 1;\n      min-width: 200px;\n    }\n    .control-group.wide {\n      flex: 2;\n      min-width: 300px;\n    }\n\n    label {\n      font-size: 0.8rem;\n      font-weight: 600;\n      color: var(--text-muted);\n    }\n\n    input[type="text"], input[type="number"], select {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      color: #fff;\n      padding: 0.6rem 0.85rem;\n      border-radius: 6px;\n      font-family: inherit;\n      font-size: 0.9rem;\n      outline: none;\n      transition: border 0.2s;\n    }\n    input[type="text"]:focus, input[type="number"]:focus, select:focus {\n      border-color: var(--gold-primary);\n    }\n\n    /* UNIFIED PAGINATION BAR STYLES */\n    .pagination-bar {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.85rem 1rem;\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      margin-bottom: 1rem;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n    }\n    .pagination-info { font-size: 0.85rem; color: var(--text-muted); font-weight: 500; }\n    .pagination-controls { display: flex; align-items: center; gap: 0.4rem; }\n    .page-indicator { font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; font-weight: 600; padding: 0 0.5rem; color: #fff; }\n    .page-jump { display: flex; align-items: center; gap: 0.35rem; font-size: 0.85rem; color: var(--text-muted); margin-left: 0.5rem; }\n    .page-jump input { width: 65px; padding: 0.35rem 0.5rem; background: var(--bg-primary); border: 1px solid var(--border); color: #fff; border-radius: 4px; text-align: center; font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; }\n    .page-btn { background: var(--bg-tertiary); border: 1px solid var(--border); color: #fff; padding: 0.35rem 0.75rem; border-radius: 4px; cursor: pointer; font-size: 0.85rem; font-weight: 600; transition: all 0.15s ease; }\n    .page-btn:hover:not(:disabled) { background: #475569; border-color: var(--gold-primary); color: var(--gold-primary); }\n    .page-btn:disabled { opacity: 0.4; cursor: not-allowed; }\n\n    /* TABELA I KONTENER TABLE-WRAPPER */\n    .table-wrapper {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      overflow-x: auto;\n      margin-bottom: 1rem;\n      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);\n    }\n\n    table {\n      width: 100%;\n      border-collapse: collapse;\n      text-align: left;\n      font-size: 0.9rem;\n    }\n\n    thead th {\n      background: rgba(15, 23, 42, 0.75);\n      color: var(--text-muted);\n      font-weight: 600;\n      padding: 0.85rem 1rem;\n      border-bottom: 1px solid var(--border);\n      cursor: pointer;\n      user-select: none;\n      white-space: nowrap;\n    }\n    thead th:hover { color: #fff; }\n\n    tbody tr {\n      border-bottom: 1px solid rgba(51, 65, 85, 0.5);\n      transition: background 0.15s;\n      cursor: pointer;\n    }\n    tbody tr:hover {\n      background: rgba(255, 255, 255, 0.03);\n    }\n\n    tbody td {\n      padding: 0.85rem 1rem;\n      vertical-align: middle;\n    }\n\n    .badge-scan {\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 600;\n      color: var(--gold-primary);\n      background: rgba(245, 158, 11, 0.1);\n      padding: 0.2rem 0.5rem;\n      border-radius: 4px;\n      border: 1px solid rgba(245, 158, 11, 0.2);\n      display: inline-block;\n    }\n\n    .badge-district {\n      display: inline-block;\n      font-size: 0.75rem;\n      background: rgba(139, 92, 246, 0.15);\n      color: #c4b5fd;\n      border: 1px solid rgba(139, 92, 246, 0.3);\n      padding: 0.1rem 0.4rem;\n      border-radius: 4px;\n      margin: 0.1rem;\n    }\n\n    .badge-variant {\n      font-size: 0.75rem;\n      color: #94a3b8;\n      margin-top: 2px;\n      display: inline-block;\n      padding: 1px 5px;\n      background: rgba(255, 255, 255, 0.05);\n      border-radius: 3px;\n      border: 1px solid #334155;\n    }\n\n    /* MODAL */\n    .modal {\n      display: none;\n      position: fixed;\n      z-index: 100;\n      left: 0;\n      top: 0;\n      width: 100%;\n      height: 100%;\n      background: rgba(0, 0, 0, 0.75);\n      backdrop-filter: blur(4px);\n    }\n\n    .modal-content {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 12px;\n      max-width: 900px;\n      width: 90%;\n      max-height: 85vh;\n      margin: 5vh auto;\n      display: flex;\n      flex-direction: column;\n      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);\n      overflow: hidden;\n    }\n\n    .modal-header {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 1.25rem 1.5rem;\n      border-bottom: 1px solid var(--border);\n      background: rgba(15, 23, 42, 0.5);\n    }\n\n    .modal-header h3 {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.25rem;\n      color: #fff;\n    }\n\n    .modal-close {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      font-size: 1.5rem;\n      cursor: pointer;\n      line-height: 1;\n    }\n    .modal-close:hover { color: #fff; }\n\n    .modal-tabs-bar {\n      display: flex;\n      background: rgba(15, 23, 42, 0.75);\n      border-bottom: 1px solid var(--border);\n      padding: 0 1rem;\n    }\n\n    .modal-tab-btn {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      padding: 0.75rem 1rem;\n      font-weight: 600;\n      font-size: 0.85rem;\n      cursor: pointer;\n      border-bottom: 2px solid transparent;\n      transition: all 0.2s;\n    }\n    .modal-tab-btn:hover { color: #fff; }\n    .modal-tab-btn.active {\n      color: var(--gold-primary);\n      border-bottom-color: var(--gold-primary);\n    }\n\n    .modal-body {\n      padding: 1.5rem;\n      overflow-y: auto;\n      flex: 1;\n    }\n\n    .transcription-box {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      padding: 1.25rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-size: 0.88rem;\n      line-height: 1.7;\n      white-space: pre-wrap;\n      color: #e2e8f0;\n    }\n\n    .swa-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 8px;\n      padding: 1.25rem;\n      margin-bottom: 1rem;\n    }\n\n    .swa-btn {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      background: var(--gold-primary);\n      color: #000;\n      font-weight: 700;\n      padding: 0.65rem 1.25rem;\n      border-radius: 6px;\n      text-decoration: none;\n      margin-top: 0.75rem;\n      transition: all 0.2s;\n    }\n    .swa-btn:hover {\n      background: #d97706;\n      transform: translateY(-1px);\n    }\n\n    .occs-table {\n      width: 100%;\n      border-collapse: collapse;\n      margin-top: 1rem;\n    }\n    .occs-table th, .occs-table td {\n      padding: 0.6rem 0.75rem;\n      border-bottom: 1px solid var(--border);\n      font-size: 0.85rem;\n    }\n    .occs-table th {\n      background: rgba(15, 23, 42, 0.5);\n      color: var(--text-muted);\n      text-align: left;\n    }\n\n    /* MONOGRAFIA I KARTY */\n    .monograph-content, .analytics-content {\n      max-width: 1000px;\n      margin: 0 auto;\n    }\n\n    .monograph-chapter, .analytic-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 2rem;\n      margin-bottom: 2rem;\n    }\n\n    .analytic-card {\n      border-left: 4px solid var(--gold-primary);\n    }\n\n    .chapter-title, .card-title {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.35rem;\n      color: var(--gold-primary);\n      margin-bottom: 1rem;\n      border-bottom: 1px solid rgba(245, 158, 11, 0.25);\n      padding-bottom: 0.5rem;\n    }\n\n    .chapter-subtitle {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.1rem;\n      color: #e2e8f0;\n      margin: 1.5rem 0 0.75rem;\n    }\n\n    .monograph-content p, .analytics-content p {\n      color: #cbd5e1;\n      line-height: 1.8;\n      margin-bottom: 1rem;\n    }\n\n    @media (max-width: 768px) {\n      h1 { font-size: 1.6rem; }\n      .container { padding: 0.75rem; }\n      .tabs-nav { padding: 0.5rem; }\n      .tab-btn { font-size: 0.8rem; padding: 0.4rem 0.75rem; }\n      .controls-panel { flex-direction: column; }\n      .control-group { width: 100%; }\n      .pagination-bar { flex-direction: column; align-items: stretch; }\n    }\n  \n    /* UNIFIED MODAL SECTION & BUTTON STYLES */\n    .modal-section {\n      margin-bottom: 1.25rem;\n    }\n    .modal-section-title {\n      font-size: 0.75rem;\n      font-weight: 700;\n      text-transform: uppercase;\n      letter-spacing: 0.05em;\n      color: var(--gold-primary);\n      margin-bottom: 0.4rem;\n    }\n    .btn-copy-trans {\n      background: rgba(212, 175, 55, 0.1);\n      border: 1px solid rgba(212, 175, 55, 0.3);\n      color: var(--gold-primary);\n      padding: 0.35rem 0.75rem;\n      border-radius: 4px;\n      font-size: 0.8rem;\n      font-weight: 600;\n      cursor: pointer;\n      transition: all 0.2s;\n    }\n    .btn-copy-trans:hover {\n      background: var(--gold-primary);\n      color: #0f172a;\n    }\n\n\n    .btn {\n      background: var(--bg-tertiary);\n      color: #fff;\n      border: 1px solid var(--border);\n      padding: 0.6rem 1rem;\n      border-radius: 6px;\n      cursor: pointer;\n      font-weight: 600;\n      font-size: 0.85rem;\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s;\n    }\n    .btn:hover { background: #475569; }\n    .btn-gold {\n      background: rgba(245, 158, 11, 0.15);\n      border-color: rgba(245, 158, 11, 0.4);\n      color: var(--gold-primary);\n    }\n    .btn-gold:hover { background: rgba(245, 158, 11, 0.25); }\n    .filter-group {\n      display: flex;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n      align-items: center;\n      width: 100%;\n    }\n\n  </style>\n'

monograph_html = '''        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział I: Kodykologia i Metryka Księgi Nr 9 (skany 1–4)</h2>
          <div class="chapter-content">
            <p>Jednostka archiwalna o sygnaturze <strong>35/40/0/1/23</strong> (dawna sygnatura <strong>Nr 9</strong>, mikrofilm AP Lublin nr <code>110401</code> z <code>3 XI 1959 r.</code>, przygotowana do mikrofilmowania <code>10 IV 1959 r.</code>, format <code>33 × 22,5 cm</code>, łącznie <code>360</code> skanów) nosi tytuł <em>Książka różnych czynności cywilnych miasta Kraśnika z lat 1682–1684, 1680, 1678, 1676, 1675, 1671, 1670, 1679, 1669</em> i liczy 178 kart. Karta informacyjna (<code>#3</code>) podaje wykaz 11 stron pustych niefilmowanych.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział II: Sądownictwo Wójtowsko-Ławnicze Roku 1682 — Bójki, Zniewagi i Ochrona Żydów (skany 5–12)</h2>
          <div class="chapter-content">
            <p>Pierwsza składka księgi obejmuje protokoły z maja–czerwca <strong>1682 r.</strong> (<code>fol. 1r–4v</code>). Obok licznych spraw o pobicie i zniesławienie (proces <strong>Benedykta Kowaczka</strong> przeciwko <strong>Kominkowicom</strong> i <strong>Szymonowi Pasierbowi</strong>, wzajemne obdukcje <strong>Wojciecha Wardęckiego</strong> i <strong>Anny Jajczykowej</strong>, obdukcja ran <strong>Krzysztofa Troyczaka</strong> pobitego przez <strong>Jakuba Plewnika</strong>), akta ujawniają ochronę prawną ludności żydowskiej: skazanie <strong>Kaspra Kwietnia</strong> za pobicie Żyda <strong>Ablaka</strong> nad groblą w Suchyni (<code>#6</code>), protestację wdowy <strong>Elżbiety Kuśnierzowej</strong> przeciwko Żydowi <strong>Leybie</strong> o plac (<code>#11</code>) oraz sprawę Żyda <strong>Sendera</strong> z <strong>Janem Cieślą</strong> o fałszywe srebro i manifestację cyrulika <strong>Mośka</strong> (<code>#12</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział III: Obrót Nieruchomościami na Podlesiu i w Mieście w 1682 r. (skany 13–20)</h2>
          <div class="chapter-content">
            <p>Pod przewodnictwem wójta kraśnickiego <strong>Ubalda Janaszkowica</strong>, prokonsula <strong>Jana Grudniewicza</strong> i ławników (<strong>Jana Szymanowica</strong>, <strong>Sebastiana Paszkowica</strong>, <strong>Jana Grymuzy</strong>) wpisano rezygnacje gruntowe na przedmieściu <strong>Podlesiu</strong> i w mieście: sprzedaż gruntu przez <strong>Stanisława Kasowskiego</strong> małżonkom <strong>Sebastianowi i Jadwidze Pietrusiewicom</strong> za <code>112 złp</code> (<code>#13</code>), sprzedaż ogrodu przez <strong>Wojciecha Szafrankowica</strong> małżonkom <strong>Stanisławowi i Marinie Peszkom</strong> za <code>50 złp</code> (<code>#15</code>), kontrakt braci <strong>Andrzeja i Mikołaja Muchów</strong> ze <strong>Stanisławem Kozłem</strong> na <code>50 złp</code> (<code>#18</code>), sprzedaż domu przez <strong>Wojciecha i Ewę Roszkowiców</strong> małżonkom <strong>Janowi i Maryannie Bronowskim</strong> za <code>60 złp</code> (<code>#19</code>) oraz transakcję <strong>Zachariasza Tkacza</strong> z <strong>Andrzejem i Katarzyną Krogajami</strong> (<code>#20</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IV: Proces Apelacyjny Wojciecha Dziwanowskiego z Błażejem Kobierzowskim z 1684 r. (skany 21–25)</h2>
          <div class="chapter-content">
            <p>Skany <strong>#21–#24</strong> dokumentują zacięty spór między obywatelem kraśnickim <strong>Wojciechem Dziwanowskim</strong> a ślusarzem lubelskim <strong>Błażejem Kobierzowskim [Kobierskim]</strong> i jego żoną <strong>Maryanną</strong> z października <strong>1684 r.</strong> (6–7 X 1684 r.). Po wyroku w sprawie zwrotu zatrzymanego kontusza i apelacji Dziwanowskiego do Trybunału Zamojskiego strony obrzucały się obelgami przed ratuszem, a Kobierski ustanowił swoim plenipotentem rajcę starszego kraśnickiego <strong>Stanisława Nawrockiego</strong>. Na skanie <strong>#25</strong> zeznania złożyli m.in. sługa miejski <strong>Jakub Kowalik</strong> i <strong>Jakub Młynarski</strong> w sprawie <strong>Wojciecha Piaseckiego</strong>.</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział V: Proces Katarzyny Parsiny i Jana Grudniewicza Przeciwko Marcinowi Sitarskiemu (1682, skany 26–33, 40–48)</h2>
          <div class="chapter-content">
            <p>Jednym z najobszerniejszych sporów pierwszej części księgi jest proces wdowy <strong>Katarzyny Parsiny</strong> (reprezentowanej przez prokonsula <strong>Jana Grudniewicza</strong> i opiekuna <strong>Sebastiana Balusiewica</strong>) przeciwko prokonsulowi <strong>Marcinowi Sitarskiemu</strong> o sukcesję po zmarłym <strong>Marcinie Dudzicu [Dudku?]</strong>. Wobec uporczywego niestawiennictwa pozwanego i lekceważenia sądu zapadła surowa kondemnata i banicja (<code>#47</code>, <code>20 złp</code> nawiązki i grzywny pańskie), na którą żona pozwanego <strong>Marianna Sitarska</strong> odpowiedziała kontraprotestacją (<code>#48</code>). Wcześniej, na skanie <code>#26</code>, zapisano również pojedynczy wpis z <strong>1670 r.</strong> (protestacja <strong>Krystyny Ćwikliny</strong> w imieniu zięcia Pawła).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VI: Medycyna Miejska i Proces o Chorobę Francuską Dziecka Lisów (1682, skany 34–35, 38, 41–43)</h2>
          <div class="chapter-content">
            <p>Unikatowym zabytkiem obyczajowo-medycznym jest wieloetapowy proces między <strong>Sebastianem Maślarczykiem</strong> i jego żoną a <strong>Jakubem Lisem</strong> o pomówienie o zarażenie dziecka chorobą francuską (kiłą). Po przesłuchaniu licznych sąsiadek i mamek (<strong>Marzena Babiarzowa</strong>, <strong>Ewa Szymkowa</strong>, <strong>Ewa Starzyńska alias Szalicha</strong>, <strong>Katarzyna Złotowska</strong>, <code>#38</code>) sąd powołał dwóch biegłych cyrulików kraśnickich: chrześcijanina <strong>Jana Chalińskiego [Chalibskiego?]</strong> oraz Żyda <strong>Mośka Cyrulika</strong> (<code>#41–#42</code>, 24 IV 1682 r.). Obaj eksperci zgodnie zeznali, że choroba u Lisów była wcześniejsza, co przesądziło o dekrecie oczyszczającym Maślarczykową (<code>#43</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VII: Straż Nocna, Pożary, Szpital Miejski i Bonifratrzy (1682, skany 31–32, 36–37, 48)</h2>
          <div class="chapter-content">
            <p>Protokoły z wiosny <strong>1682 r.</strong> rzucają światło na infrastrukturę i bezpieczeństwo Kraśnika: zeznania w sprawie <strong>Kazimierza Rożyńskiego</strong> i <strong>Pawła Kozonia</strong> dokumentują funkcjonowanie <strong>szpitala kraśnickiego</strong> (<code>#31–#32</code>), proces <strong>Szymona Skury</strong> wymienia folwark <strong>Ojców Bonifratrów</strong> przejęty po rajcy lubelskim <strong>Piotrze Zabielskim</strong> (<code>#36</code>), a śledztwo z udziałem czterech strażników nocnych (<strong>Tomasz Skalski</strong>, <strong>Andrzej Truskawka</strong>, <strong>Andrzej Franowski</strong>, <strong>Mikołaj Kuczmiański</strong>) opisuje gaszenie nocnego pożaru przy domu wójta (<code>#37</code>, <code>#48</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VIII: Sprawa Opiekuńcza Marianny Homierowiczówny Przeciwko Rajcy Pawłowi Chmarowicowi (1683, skany 49–50)</h2>
          <div class="chapter-content">
            <p>Skany <strong>#49–#50</strong> (<code>fol. 23r–23v</code>) zawierają wyrok Sądu Kompozytorskiego z <strong>1683 r.</strong> w sprawie sierot — <strong>Marianny Homierowiczówny [Kornierowiczówny?]</strong> i jej brata — występujących przy boku opiekuna i pisarza kraśnickiego <strong>Wojciecha Dziwanowskiego</strong> przeciwko rajcy <strong>Pawłowi Chmarowicowi</strong>. Sąd rozliczył wieloletnią opiekę (od 1677 r.), ustalając <code>181 złp</code> percepty i <code>41 złp 22 gr</code> ekspensy, co dało po <code>70 złp</code> czystego działu dla każdego z dzieci oraz <code>80 złp</code> należności od <strong>Żyda Kożuchnika</strong> do równego podziału.</p>
          </div>
        </article>
        <article class="synteza-card">
          <h3>IX. Poręczenie za zbiegłego Jana Grudniewicza i rozliczenie z Lublinem (1684)</h3>
          <p>W listopadzie i grudniu 1684 r. przed sądem wójtowskim rozegrała się sprawa długu zbiegłego Jana Grudniewicza, syna Bartłomieja Grudniewicza (#53, #55, #64). Pięciu mieszczan kraśnickich (Paweł Słomka, Wojciech Bęben [Bębenik?], Wojciech Kominkowic, Jakub Młynarczyk, Wojciech Lisiński [Łysiński?]) poręczyło spłatę 40 złp wierzycielowi z Lublina Andrzejowi Laskowskiemu [Łyskowskiemu?], ustanawiając plenipotentem rajcę Stanisława Nawrockiego, co zakończyło się kwitacją Andrzeja Szyszkowskiego (szwagra Jana Grudniewicza) z 13 grudnia 1684 r.</p>
        </article>
        <article class="synteza-card">
          <h3>X. Konflikty kredytowe i obdukcje z udziałem żydowskich mieszkańców Kraśnika (1684)</h3>
          <p>Karty fol. 25v–31v ukazują liczne spory między mieszczanami a Żydami kraśnickimi: protestacje Sebastiana Studzińskiego [Studzika?] przeciwko Markowi Chaimowi i zbiegłemu Mendlowi o zastaw za 5 złp, lichwę (2 złp i 5 tynfów) oraz pobicie kijem (#60–#63, #67), sprawę lokatora Józefa Rzeźnika u szewca Wojciecha Boczkowica (#55–#56, #64–#65), pobicie woźnego Jana Srebnickiego przez Jakuba Rzeźnika (#59) oraz obdukcję ran Jakuba Lazarowica, zięcia Marka Starego (#67).</p>
        </article>
        <article class="synteza-card">
          <h3>XI. Proces kryminalny Szymona Rygata i wyrok na Macieja Pionika (1684)</h3>
          <p>W drugiej połowie grudnia 1684 r. sąd rozpatrywał proces Szymona Rygata (syna Dymka), oskarżonego przez Wojciecha Oleśkę i jałmużnika Aleksandra o nocną kradzież zboża, chust i słoniny ze szpitala kraśnickiego (#65–#69). Rozpoznanie śladów lewego buta bez podkowy, częściowe przyznanie się i wskazanie Dziada Stanisława doprowadziły do rozważenia tortur i zatrzymania Rygata w więzieniu. Wcześniej Maciej Pionik został skazany na wosk do fary, grzywnę, przeprosiny i 4 dni wieży za zniewagę Ćwikliny (#53, #56–#57).</p>
        </article>
        <article class="synteza-card">
          <h3>XII. Śmiertelne pobicia Wawrzyńca Maja z Rzeczycy i czeladnika Jakuba oraz powrót do akt 1674 r.</h3>
          <p>Pod koniec grudnia 1684 r. na instancję proboszcza ks. Zygmunta Żelazowskiego spisano obdukcję śmiertelnie pobitego na Rynku przez szlachtę (Łowicki, Sobieszczańscy, Nagórka) poddanego Wawrzyńca Maja ze wsi Rzeczycy (#70–#71). Ponadto zachowała się skarga Maryny Szatkowej i Wojciecha Szotka oraz obdukcja śmiertelnych ran czeladnika Jakuba, zabitego siekierą przez przedmieszczanina Jakuba Łysa (#72–#74). Skan #75 (fol. 37r) cofa chronologię księgi do stycznia 1674 r. (wyderkaufy Leyby Żyda, dekrety o długi 6–7 złp).</p>
        </article>
        <article class="synteza-card">
          <h3>XIII. Kontynuacja akt z początku 1674 r. i spory rzemieślnicze (1674)</h3>
          <p>Skany #76–#78 (fol. 37v–38v) zamykają wstawkę chronologiczną z początku 1674 r.: niestanne Pawła Chmarowica z pozwu Stanisława Nawrockiego (#76), dekret o 7 złp dla Jakuba Liska od Macieja Szczepika, obdukcje ran Abrahama Żyda pobitego przez karczmarza Piotra Rzepkę (#77), Wojciecha Kostki pobitego przez brata Marcina (#77–#78) i Macieja Biernatka (#78), a także litkup Mośka Koplika z Wawrzyńcem Zającem i jego żoną Elżbietą (#78).</p>
        </article>
        <article class="synteza-card">
          <h3>XIV. Spory urzędnicze, obyczajowe i obrót gruntami w latach 1681–1682</h3>
          <p>Od fol. 39r (#79) księga powraca do lat 1681–1682. Wybijają się: sprawa o pobicie ławnika Sebastiana Balusiewica przez Marcina Sitarskiego (#79–#80, #82), sprzedaż roli na Przedmieściu Kraśnickim przez Piotra Tokarza Wojciechowi Kudrelskiemu [Kudelskiemu?] za 70 złp (#79), proces Tomasza Stasicy o poszarpanie kożucha przez psy Jana Smoleckiego (#81–#82) oraz rozległy spór graniczno-majątkowy Jana Piaseckiego z Maciejem Kempką (#85–#87, #90).</p>
        </article>
        <article class="synteza-card">
          <h3>XV. Krawiectwo, zastawy sukien i rozliczenie 20-letniej opieki Rogalewskich (1681)</h3>
          <p>Karty #83, #86–#88, #97 i #100 dokumentują działalność krawca Wawrzyńca Łyżkowica (targ domku za 6 złp, zastaw sukni u Żydówki Marbuty za 2 złp 12 gr, dekret przeciwko młynarzowi Wojciechowi Gawińskiemu [Galińskiemu?] oraz pobicie przez Jacka Mularza). Z kolei karty #91, #93–#94 zawierają szczegółowe rozliczenie 20-letniej opieki (1660–1680) nad dobrami Jana i Agnieszki Rogalewskich przez czterech opiekunów (Balusiewic, Szypuła, Ćwikła, Rzepkowski).</p>
        </article>
        <article class="synteza-card">
          <h3>XVI. Egzekucja opiekuńcza na polu Wronińskim i kwitacja Pawła Chmarowica (1682)</h3>
          <p>Karty #82 oraz #95–#96 (z dubletem #98) przedstawiają pełny przebieg egzekucji sądowej w sprawie opiekuńczej Marianny Komieronki (w asyście opiekuna Wojciecha Dziwanowskiego [Dziewanowskiego?]) przeciwko Pawłowi Chmarowicowi: od pozwu o 45 złp z dekretu 1680 r., przez intromisję ławników i areszt pola Wronińskiego (17 IV 1682), aż po ostateczną kwitację na 75 złp (kapitał + 10-letnia prowizja) z 29 IV 1682 r.</p>
        </article>
        <article class="synteza-card">
          <h3>XVII. Obrót ziemią i nieruchomościami na przedmieściach Kraśnika (V–VII 1682)</h3>
          <p>Skany #101, #104–#105, #108–#109, #111, #113 i #118 dokumentują intensywny obrót nieruchomościami w maju–lipcu 1682 r.: sprzedaż niwki po Wincentym Pająku przez Adama Zakrzewskiego z Lublina Janowi Piaseckiemu za 30 złp (#101), zamianę ćwierci roli Grzebieniowej na rolę na Piaskach między Wojciechem Bartoszkiem a Janem Raganem po 60 złp (#104–#105, #108), sprzedaż ogrodu na Podlesiu przez Wawrzyńca Prokopka Stanisławowi Kafarskiemu za 36 złp (#111), sprzedaż niwki Wojciecha Butki Piotrowi Kempce za 130 złp (#109, #113) oraz sprzedaż chałupki przy Bramie Lubelskiej przez Elżbietę Kuźmicową Wojciechowi Boczkowicowi za 60 złp (#118).</p>
        </article>
        <article class="synteza-card">
          <h3>XVIII. Spory spadkowe po Wincentym Koszelu i braciach Wardeszkach (V–VII 1682)</h3>
          <p>Karty #106–#107, #115–#117, #119, #122–#123 odtwarzają wieloetapowy spór o sukcesję po Wincentym Koszelu i matce Magierowskiej: najpierw Grzegorz Szadzik z małżonką wywalczyli od Stanisława Magierowskiego ćwierć roli z budynkiem i sadem (#115–#116), a następnie Wawrzyniec Kiechanek w imieniu żony Katarzyny (drugiej z sióstr) uzyskał wyrok nakazujący równy podział majątku wraz z ogrodem Organiścińskim i spłatą 50 złp długu (#123). Równolegle bracia Wojciech i Jakub Wardeszkowie podzielili dekretem sądu dwie ćwierci roli pod Wólką i na Piasku (#117, #119, #121–#122).</p>
        </article>
        <article class="synteza-card">
          <h3>XIX. Ochrona wspólnotowego wygonu na Przedmieściu Góry (VII 1682)</h3>
          <p>Skany #117, #119–#121 i #124–#125 dokumentują zbiorową akcję dziesiętnika Jakuba Liska [Lisa] i sąsiadów z Przedmieścia Góry przeciwko Wojciechowi Grzymkowi i Tomaszowi Jaszkowi o zaoranie wygonu pospolitego aż do drogi Niedrzwickiej i zatarasowanie przejazdu bydłu. Ławnicy (Balusiewic, Paźkiewicz, Słomkowski) przeprowadzili kilkakrotne wizje lokalne zakończone dekretem z 17 lipca 1682 r. (#125).</p>
        </article>
        <article class="synteza-card">
          <h3>XX. Konflikty obyczajowe, rzemieślnicze i oskarżenia o czary (V–VII 1682)</h3>
          <p>Wśród spraw obyczajowych i rzemieślniczych wyróżniają się: spór organisty kościelnego Jana Chobelewskiego z Grzegorzem Przybyszowskim (#102, #107, #110), protestacje wdów Zuzanny Pankowej i Anny Dubilowej przeciwko tkaczowi Kazimierzowi Rosyńskiemu o pobicie i rozrzucenie kramu (#109), skarga stolarza Piotra Gundka (#114), pobicie Kropicy Janaszkiewicowej przez Jacka Mularza (#112) oraz oskarżenie Jana Jasiewicza o zadanie czarów przez żonę Stanisława Ryczkowskiego (#124).</p>
        </article>
        <article class="synteza-card">
          <h3>XXI. Wyrok w sprawie wygonu na Górach i spory mieszczan (VII–VIII 1682)</h3>
          <p>Skany #126–#132 zamykają letnią serię akt z 1682 r.: wyrok skazujący Wojciecha Grzymka i Tomasza Jaszka na 10 grzywien i przywrócenie 80-łokciowego wygonu na Górach (#126), oddalenie pretensji tkacza Kazimierza Rosyńskiego do ogrodu Elżbiety Krubewicowej (#126–#127), wyrok na Wojciecha Boczkowica w bójce z Kmiegą i Studzickim (#128–#130), obdukcję Zofii Skrzypkowej przeciwko rajcy Marcinowi Sitarskiemu (#130–#131) oraz świadectwo podróży furmana Marka Żyda na jarmark do Szczebrzeszyna za 5 złp (#132).</p>
        </article>
        <article class="synteza-card">
          <h3>XXII. Kwitacja opiekunów Rogalewskich i protestacja cechu szewskiego (1681)</h3>
          <p>Skany #133–#138 oraz #140 dokumentują rozliczenia jesienią 1681 r.: formalną kwitację Jana Rogalewskiego i jego siostry Agnieszki (żony szewca Grzegorza Strzyżowskiego) dla czterech opiekunów z wydania roli ku wsi Budzyń (#134–#135) oraz kwitację kuśnierza Józefa Grotha z 80 złp za ogród na Podlesiu (#138). Skany #137 i #140 ukazują życie cechowe i kościelne: protestację cechu szewskiego (cechmistrzowie Stanisław Sołecki i Wojciech Zaziębkowicz?) przeciwko mularzowi Jakubowi z Opola (#137) oraz skazanie organisty Grzegorza Zagórskiego na 10 grzywien za nieposłuszeństwo proboszczowi (#140).</p>
        </article>
        <article class="synteza-card">
          <h3>XXIII. Tumulty miejskie i sprawy obyczajowe z początku 1680 r.</h3>
          <p>Od fol. 69r (#141–#148) księga cofa się do zimy 1680 r. Na plan pierwszy wysuwają się pięciokrotna protestacja mieszczan i rajcy Jana Barankowica przeciwko Stanisławowi Różyckiemu o tumult i pobicia w izbie radzieckiej (#145–#147), skarga Piotra Tokarza przeciwko Pawłowi Kłopotkowi o ujęcie panieństwa Mariny Tokarzówny (10 grzywien za wianek, #142–#143), spór Sebastiana Dubaja o 50 złp w domu Zelmana Żyda (#143–#144) oraz brutalne pobicie rodziny Łetyków przez Józefa Rabaka (#148–#149).</p>
        </article>
        <article class="synteza-card">
          <h3>XXIV. Włamanie do klasztoru Kanoników Regularnych i kradzież alembika (IV 1680)</h3>
          <p>Skany #149–#150 przynoszą zapis głośnego procesu kryminalnego z 5 kwietnia 1680 r., w którym Proboszcz i Konwent Kraśnicki oskarżyli Stanisława Wojcika Kowalczyka oraz zbiegłego Perdziaka o nocne włamanie do klasztoru przy użyciu skradzionych kluczy i zabranie siekier, żelaza od kół, piwa, gorzałki oraz alembika klasztornego (ukrytego w stajni). Kowalczyk przyznał się do winy i został zatrzymany w więzieniu (#150).</p>
        </article>
        <article class="synteza-card">
          <h3>XXV. Wyrok za tumult w domu Mośka Żyda i obrót placami w Kraśniku (III–IV 1680)</h3>
          <p>Skany #151–#152 zamykają głośną sprawę tumultu z lutego 1680 r.: po zeznaniach Mośka Żyda, Jakuba Jakubowskiego i Stanisława Raciborkowica sąd skazał Stanisława Różyckiego na 3 dni więzienia na Bramie Kraśnickiej za pobicie Jana Grudniewicza i Barankowica. W tym samym czasie Paweł Różycki sprzedał pusty plac przy ulicy Lubelskiej Żydowi Smulowi Moszkowicowi za 70 złp (#152), a Krystyna Pionowa alias Bełżecka domek na Podlesiu Stanisławowi Pochwale za 50 złp (#153–#154).</p>
        </article>
        <article class="synteza-card">
          <h3>XXVI. Rynek ról przedmiejskich i spór o ćwierć Reginy Blechowej (IV 1680)</h3>
          <p>Karty #157–#167 dokumentują intensywne transakcje gruntowe wiosną 1680 r. pod przewodnictwem podwojskiego Jana Chobelewskiego (zastępującego wójta Ubalda Janaszkowica): sprzedaż ogrodu na Podlesiu przez Wojciecha Krubewica Janowi Kudrelskiemu za 50 złp (#157–#158), sprzedaż ogrodu przy kościółku szpitalnym przez wdowę Katarzynę Parsinę Tomaszowi Tłuczkowi za 50 złp (#158–#159), niwki Krubewica Stanisławowi Kafarskiemu za 50 złp (#164), 6 zagonów rajcy Grzegorza Foxa w niwce Włochowskiej ławnikowi Tomaszowi Paźkiewiczowi za 50 złp (#166–#167) oraz podwójną sprzedaż ćwierci na Piaskach przez Reginę Blechową (#160–#162, #165).</p>
        </article>
        <article class="synteza-card">
          <h3>XXVII. Echa inkursji tatarskiej i spór o koło oraz bójki jarmarczne (V–VI 1680)</h3>
          <p>Na skanie #171 (fol. 85r) w sporze Wojciecha Bartoszka z Kacprem Świetkiem o 15 złp za drzewo i koło pojawia się bezcenna wzmianka o czasach inkursji tatarskiej (*pod czas inkursyey Tatarskiej*) i pobycie Koniecpolskiego? w Kraśniku. Równolegle maj i czerwiec 1680 r. przynoszą serię procesów o bójkę na jarmarku między tkaczem Kazimierzem Rosyńskim a Maciejem Skrzypkiem (zakończoną komplanacją na 19 złp, #166, #169–#172) oraz wielowątkowy spór sąsiedzki Wojciecha Bartoszka z Janem Smolskim o szkody w życie i pszenicy (#171–#174).</p>
        </article>
        <article class="synteza-card">
          <h3>XXVIII. Ostatnia wola Andrzeja Wardeszki i podział majątku synów (VI 1680)</h3>
          <p>Skany #174–#175 przynoszą zeznanie Józefa Madejczyka z 7 czerwca 1680 r. o ustnej ostatniej woli umierającego Andrzeja Wardeszki [Wardęgi?] starego, który rozdysponował dwie klacze (jedną na pogrzeb, drugą dla młodszego syna), podzielił dom między izbę białą (młodszy) a piekarnię (starszy) oraz nakazał obu synom (Wojciechowi i Jakubowi) wspólną spłatę 50 złp długu dla Pułłanki [?]. Akt ten stanowi bezpośrednie wyjaśnienie genezy późniejszych sporów działowych braci z 1682 r. (#117–#122).</p>
        </article>
        <article class="synteza-card">
          <h3>XXIX. Limitacja żniwna i sprawy jesienne z 1680 r. (VI–XI 1680)</h3>
          <p>Skany #176–#188 dokumentują przejście sądów wójtowskich od czerwca do listopada 1680 r., rozdzielone oficjalną limitacją żniwną z 19 lipca 1680 r. (*propter Ferias Messium*, #180) aż do 27 września (#181). Wśród najważniejszych aktów znajdują się: sprzedaż pustego placu w Rynku przez wdowę Ewę Starzyńską Stanisławowi Raciborkowicowi (#182–#183), kwitacja wdowy Wilczkowej dla Wojciecha Brząka na 45 złp (#183), pobicie Wojciecha Kozaja przez rajcę Pawła Chmarowica (#184–#185) oraz proces o zadanie czarów (branie ziemi spod nóg) przeciwko Marynie Salabudzinie (#185–#186).</p>
        </article>
        <article class="synteza-card">
          <h3>XXX. Proces kryminalny o dzieciobójstwo służącej Zofii (XI 1680)</h3>
          <p>Skany #189–#190 (fol. 94r–94v) przynoszą wstrząsający zapis procesu o dzieciobójstwo (*infanticidium*) w domu Pawła Madeja. Po przesłuchaniu gospodyni Pawłowej Madejowej, dziewek i parobków oraz obdukcji noworodka (wykazującej rany na główce i nosie), połączony Sąd Wójtowski i Radziecki uznał winę służącej Zofii, nakazał poddanie jej torturom przez kata (*kwestie extraordinarie*) dla dojścia pełnej prawdy i odesłał sprawę do Sądów Zamkowych.</p>
        </article>
        <article class="synteza-card">
          <h3>XXXI. Akta radzieckie: spór o wodę młynną i śledztwo w domu Mośka Żyda (I–III 1680)</h3>
          <p>Od fol. 95r (#191–#200) księga przechodzi do protokołów *coram Officio Consulari* z początku 1680 r. Arendarze Perka i Marek Żyd spierają się z młynarzem Grzegorzem Budzińskim o tamowanie wody przy młynie i próbę słodu (#191), podwojski Jan Chobelewski procesuje się o namówienie piwowarczyka (#195–#196), a burmistrz Paweł Skibowski? gości kompromis z remisy podstarościego Jakuba Sobieszowskiego (#193). Obszerna inkwizycja z 27 lutego 1680 r. (#197–#198) przytacza zeznania siedmiu świadków w sprawie bójki Stanisława Różyckiego z Janem Grudniewiczem w domu Mośka Żyda.</p>
        </article>
        <article class="synteza-card">
          <h3>XXXII. Przyjęcia prawa miejskiego (Jus Civile) i dyscyplina służby (III 1680)</h3>
          <p>Skan #200 (fol. 99v) utrwala dwa ważne akty przyjęcia prawa miejskiego (*Jus Civile*) i złożenia przysięgi obywatelskiej przez przedmieszczan kraśnickich: Wojciecha Piaseckiego oraz Wojciecha Kudrelika [Kudrelskiego?]. Ponadto wpisy #193–#196 i #199 dokumentują rygorystyczną kontrolę urzędu radzieckiego nad umowami najmu parobków i czeladzi (spory Ćwikły, Chobelewskiego i Rymarczyka).</p>
        </article>
        <article class="synteza-card">
          <h3>XXXIII. Laudum Publicum o pogłównem i skarbowość miejska (IV–VIII 1680)</h3>
          <p>Skany #201–#211 (fol. 100r–105r) dokumentują dalszą część akt radzieckich z 1680 r. Szczególne znaczenie ma <em>Laudum Publicum</em> z 11 kwietnia 1680 r. (#202) spisane w domu burmistrza Jana Barankiewicza przy udziale kolegów, cechmistrzów i wójtów gromadzkich, wyznaczające Tomasza Puczkiewicza i Stanisława Gryniewicza do szacunku regestru pogłównego według Laudum Lubelskiego oraz uchwalające składkę 100 złp. Wpisy #201 i #204 utrwalają kolejne przyjęcia prawa miejskiego (<em>Jus Civile</em>) przez Kazimierza Różyńskiego, Wojciecha Chudzika, Stanisława Różyńskiego i Grzegorza Świetrykowskiego, a wpis #211 — porękę (<em>Fide Jussio</em>) czterech mieszczan za rozliczenie raty podatkowej pospólstwa przez Stanisława Nawrockiego.</p>
        </article>
        <article class="synteza-card">
          <h3>XXXIV. Życie gospodarcze, zastawy i spory sąsiedzkie (V–XI 1680)</h3>
          <p>Akta z maja–listopada 1680 r. (#205–#219) ukazują codzienność rzemieślniczo-handlową Kraśnika: taksę zielonego płaszcza cygańskiego w zastawie u Żyda Moska Łopowicza (8 złp, #209), areszt na wóz soli (#211), spór o beczkę śledzi (#214–#215) oraz dług 16 złp za miód (#219). Cech kuśnierski pod wodzą cechmistrza Tomasza (Koczanowskiego) protestuje 30 września 1680 r. przeciwko Żydowi Pasternakowi o nielegalny skup skórek (#216). Ponadto akta notują liczne spory obyczajowe (m.in. Różyńskich, Zychowicza z Koczanowskim z zeznaniem krawca Marcina Bączka z Popkowic, a także kradzież szlacheckich futer pana Zborowskiego na #213).</p>
        </article>
        <article class="synteza-card">
          <h3>XXXV. Inkwizycja pobicia Chaima Rzeźnika i zamknięcie księgi radzieckiej (XII 1680 – II 1681)</h3>
          <p>Skany #220–#221 (fol. 109v–110r) przynoszą zeznania czterech świadków (Wawrzyńca Dudkowskiego, sługi ratusznego Jakuba Sosnowskiego, Jadwigi Zamieszałej i Zofii Skrzypkowej) z 17 grudnia 1680 r. w sprawie napaści Kunaszka na żydowskiego rzeźnika Chaima podczas poboru podymnego na Podgórzu. Wyrok z apelacją do Sądu Zamkowego po Trzech Królach 1681 r. oraz krótka protestacja Tomasza Pajączkowskiego z 3 lutego 1681 r. (#221) zamykają część radziecką woluminu.</p>
        </article>
        <article class="synteza-card">
          <h3>XXXVI. Powrót do akt wójtowskich z 1679 r.: proces o grabież podczas pożaru Kraśnika</h3>
          <p>Od fol. 111r (#222–#225) księga wraca do protokołów Sądu Wójtowsko-Ławniczego z początku 1679 r. Cztery pełne karty zajmuje dramatyczny proces kryminalny z 4 stycznia 1679 r. (z remisy Zwierzchności Zamkowej) przeciwko Maciejowi Kępce z Przedmieścia, oskarżonemu przez Żyda Fercha Kapłana i Dorotę Frużynę o kradzież i zatajenie kosztowności (m.in. czarnej czapki aksamitnej ze złotymi kwiatami, koronek i wosku) podczas wielkiego pożaru miasta Kraśnika. Mimo iż za grabież pożarową groziła kara śmierci na gardle, połączony Sąd Wójtowski i Radziecki złagodził wyrok na 100 grzywien winy pańskiej, 4 tygodnie więzienia zamkowego, zwrot szkód, 5 grzywien dla Frużyny oraz oddanie wosku do obu szpitalów kraśnickich.</p>
        </article>
        <article class="synteza-card">
          <h3>XXXVII. Dział spadkowy na Zarzeczu i konflikt braci Wardeszków (IV–VII 1679)</h3>
          <p>Skany #226–#229 (fol. 113r–114v) dokumentują sprawę spadkową synów zmarłego Andrzeja Wardeszki na przedmieściu Zarzeczu. Deputowani rajcy Paweł Chmarowic i Jakub Młoczanowski w obecności sześciu przedmieszczan podzielili półłanek roli (obciążony długiem kościelnym 62 złp), zabudowania (izbę, piekarnię, stodołę) oraz narzędzia rolnicze między Jakuba i Wojciecha Wardeszków (#226). Po odrzuceniu działu przez Wojciecha (#227) spór przerodził się w gwałtowne najście z siekierą na dom brata przez Jakuba, za co sąd skazał go 21 lipca 1679 r. na 2 tygodnie klatki, 10 grzywien winy pańskiej i 3 grzywny zadośćuczynienia (#228).</p>
        </article>
        <article class="synteza-card">
          <h3>XXXVIII. Przejście do protokołów z 1678 r.: obrót nieruchomościami przy ul. Lubelskiej</h3>
          <p>Od fol. 115r (#230–#250) księga zawiera protokoły Sądu Wójtowsko-Ławniczego z 1678 r. Wpisy #232–#233 i #235 przynoszą dwa ważne kontrakty kupna-sprzedaży przy ul. Lubelskiej spisane w domu wójta Ubalda/Wojciecha Janaszkowicza: Wawrzyniec i Barbara Zychowiczowie sprzedają swój dom (obok Grzegorza Guckiego) kraśnickim Żydom Herszkowi Wigdorowiczowi i Majerowi Józefowiczowi za 70 złp (#232–#233), a Anna Grymuzianka z mężem Maciejem Gotarczykiem sprzedaje dom (obok szewca Wojciecha Kaglika) Janowi i Katarzynie Rzepkom za 170 złp w obecności starego rajcy Marcina Milka i ławników (#235).</p>
        </article>
        <article class="synteza-card">
          <h3>XXXIX. Spór o gorzelnictwo i zapis pogrzebowy na Konwent Kraśnicki (IX–XI 1678)</h3>
          <p>Akta jesieni 1678 r. ukazują powiązania gospodarcze i religijne miasta: Piotr Kołodziej procesuje się z Żydem Markiem Chaią o 20 złp na garniec gorzałczany i 33 złp na budowę słodowni (#244–#245, #250), a szewcy, tkacze (Stanisław Grotka, #234) i rzeźnicy (Szczepanik, #235) pojawiają się w sporach o długi i odzież. Szczególną wartość ma relacja ławnika Sebastiana Bałuszowica (#240) o 50 złp pozostawionych przez zmarłą Niebieską z Budzynia u Michała Hubilowicza i podstarościego Jakuba Sobieszowskiego na mszę i pochówek w Konwencie Kraśnickim.</p>
        </article>
        <article class="synteza-card">
          <h3>XL. Proces spadkowy rodziny Chudzików i rozliczenie masy spadkowej (X 1678)</h3>
          <p>Skany #242–#243 i #245–#247 przedstawiają pełny przebieg procesu spadkowego dzieci zmarłego Wawrzyńca Chudzika Seniora (Wojciecha, Katarzyny, Jadwigi oraz przybyłej aż z Krakowa zamężnej siostry Maryny) przeciwko bratu przyrodniemu Janowi Chudzikowi o wspólny domek na przedmieściu. Sąd wójtowski dokonał ścisłego rachunku czynszów i nakładów (z 42 złp 20 gr arendy po potrąceniu kosztów naprawy i pogrzebu pozostało 32 złp czystej masy spadkowej), zasądzając po 8 złp dla każdego z czworga sukcesorów pod kuratelą Tomasza Oparowskiego i Sebastiana Mazurka (#246–#247).</p>
        </article>
        <article class="synteza-card">
          <h3>XLI. Konflikt wójta Ubalda Janaszkowicza ze Starszymi Synagogi i apelacja do Turobina (IX 1678)</h3>
          <p>Skany #254–#257 oraz #260–#261 (fol. 127r–130v) dokumentują bezprecedensowy spór między wójtem kraśnickim Ubaldem Janaszkowiczem a krawcem żydowskim Szmerem oraz Starszymi Synagogi Kraśnickiej. Po bójce na folwarku wójtowskim i na Rynku obie strony przeprowadziły urzędowe obdukcje ran: rajcy Paweł Chmarowic i Maciej Pielaszkiewicz oraz ławnicy oglądali pobitego chłopca i białogłowę na folwarku (#256), zaś w obecności podstarościego Jakuba Sobieszowskiego obdukowano lewe biodro Szmera (#257). Kulminacją była uroczysta protestacja wójta z 26 września 1678 r. przed połączonym Sądem Radzieckim i Ławniczym przeciwko Starszym Synagogi o podburzenie tłumu i zaniesienie skargi do obcego magistratu w Turobinie (#260–#261).</p>
        </article>
        <article class="synteza-card">
          <h3>XLII. Kontynuacja akt z 1678 r.: rzemieślnicy, młynarz ze Stróży i Bractwo Różańcowe</h3>
          <p>Skany #258–#265 (fol. 129r–132v) zamykają rok 1678 w tej części księgi. Krawiec Wawrzyniec Zychowicz procesuje się z szewcem Wojciechem Oleśkim (#258, #262), ławnicy obdukują rany Błażeja młynarza ze wsi Stróży (#263) oraz sługi Jakuba Sosnowskiego (#262), a młynarz Bartłomiej Wilk zostaje skazany na klatkę lub 3 grzywny za pobicie syna Wojciecha Bartoszka (#264–#265). Ważnym zapisem wyznaniowym jest dekret dla O. Augustyna, prezydenta Bractwa Różańcowego, zasądzający spłatę 50 złp wyderkafu przez wdowę Katarzynę Zdebkową i jej syna Tomasza (#263–#264).</p>
        </article>
        <article class="synteza-card">
          <h3>XLIII. Inwentarz pośmiertny burmistrza Michała Dubielewicza (1676)</h3>
          <p>Skany #266–#267 (fol. 133r–133v) przenoszą narrację do 1676 r. Po sprawie mieszczanina łowickiego Walentego Rudzieły o spadek po Michale Dubielewiczu (#266) następuje obszerny dwukolumnowy inwentarz dóbr leżących i ruchomych spisany po śmierci burmistrza Michała Dubielewicza na wniosek wdowy Zofii Dubielewiczowej i podpisany przez bedellusa Franciszka Barankiewicza (#267). Dokument wylicza zabudowania (chlew, obórka), zapasy zboża, narzędzia oraz ogrody graniczące z Janem Zieleniewskim i Jakubem Krawczykiem.</p>
        </article>
        <article class="synteza-card">
          <h3>XLIV. Jesień 1674 r.: procesy wyderkafowe Konwentu Kraśnickiego i „dwanaście Młynarzów Braci”</h3>
          <p>Od fol. 134r (#268–#275) księga cofa się do jesieni 1674 r. Po obdukcji ran wdowy Tokarzowej (#268), sporze Piotra Kołodzieja z Piotrem Winiarzem (#269) oraz procesie ławnika Grzegorza Foxa przeciw Bartoszowi Sukiennikowi o zrycie 10 grzęd i pobicie syna (#270–#271), skany #271–#273 dokumentują masową akcję egzekucyjną Konwentu Kraśnickiego o zaległe czynsze wyderkafowe przeciw mieszczanom (m.in. Foxowi, Barankiewiczowi na 30 złp, Raciborkowicowi na 30 złp, Sówce na 6 złp) oraz manifestację kaznodziei klasztornego przeciw Pawłowi Różyńskiemu (#273). Partię zamykają zeznania z listopada 1674 r. o dobyciu szabli przeciw rajcy Stanisławowi Nawrockiemu u Żyda Moszka (#274–#275) oraz burdzie w karczmie Marka Chai z udziałem solidarnej grupy młynarzy („jest nas dwanaście Młynarzów Braci”, #275).</p>
        </article>
        <article class="synteza-card">
          <h3>XLV. Życie gospodarcze i cechowe z końca 1674 r.: frymarki, Urzędów i browar na przedmieściu</h3>
          <p>Skany #276–#284 (fol. 138r–142r) dopełniają obraz stosunków gospodarczych i prawnych w Kraśniku u schyłku 1674 r. Manifestacja Marcina Rymarczyka przeciw poddanemu Stanisławowi Maraszowi z Gorzkowa (#278–#279) szczegółowo opisuje „frymark” klaczy szpakowatej na źrebca z dopłatą 20 złp i litkupem w domu Stanisława Ślusarza. Unikatowe znaczenie ma proces cechmistrza szewskiego z Urzędowa Sebastiana Łomidacha przeciw czterem poddanym z Budzynia, zakończony ugodą na 23 złp odszkodowania (#279–#281). Z kolei kontrakt z 12 grudnia 1674 r. (#283–#284) dokumentuje sprzedaż browaru i ogrodu po Marcinie Starzyńskim przez wdowę Ewę Starzyńską Żydowi Lejbie Moszkowiczowi za 220 złp wraz z przejęciem obciążeń wyderkafowych na rzecz Konwentu (7 złp rocznie) i Bractwa Różańcowego (3 złp 15 gr).</p>
        </article>
        <article class="synteza-card">
          <h3>XLVI. Proces o podpalenie w Budzyniu i wyroki banicji (XII 1674 – I 1675)</h3>
          <p>Skany #285–#293 (fol. 142v–146v) ukazują rygor sądownictwa wójtowskiego przełomu 1674 i 1675 r. W głośnym procesie Stanisława Mazura przeciwko poddanemu z Budzynia Andrzejowi Gajowczykowi o podpalenie chałupy, stodoły i dobytku przez jego brata Oleksika (#285–#288, #292) sąd zastosował areszt z kaucją sześciu poręczycieli oraz nakazał przysięgę oczyszczającą. Równocześnie zapadły wyroki wiecznej banicji przeciw Wawrzyńcowi Zychowiczowi (#287) i Wojciechowi Łazińskiemu (#290, #292), a zeznanie poddanego Jakuba Kurka ze Stoków (#290) ujawniło kradzież owsa ze spichlerza dworskiego.</p>
        </article>
        <article class="synteza-card">
          <h3>XLVII. Wielki proces kryminalny szajki młynarzy ze wsi Stróży (X 1675)</h3>
          <p>Skany #294–#300 (fol. 147v–151r) stanowią jeden z najobszerniejszych i najcenniejszych bloków kryminalnych w całym woluminie. Wójt stróski Maciej Bialik wraz z przysiężnymi, karczmarzem Piotrem Rafką i chłopami ze Stróży oskarżyli Jana Młynarza ze Stróży oraz jego synów Marcina i Tomasza o wieloletnie włamania do komór dworskich dzierżawcy Grochowickiego i sąsiedzkich, kradzieże koni i zboża oraz ukrywanie zbiegłego z więzienia w Lublinie złodzieja Bałaja Nieborczyka (#294, #298).</p>
        </article>
        <article class="synteza-card">
          <h3>XLVIII. Tortury („na Questyach”), paserstwo miodowe i sieć przestępcza w Sułowie</h3>
          <p>Szczegółowe zeznania Marcina syna młynarza (#295–#296, #300) oraz samego Starego Młynarza Jana złożone najpierw na torturach (<em>na Questyach</em>), a następnie potwierdzone dobrowolnie przed sądem (#297), odsłaniają zaplecze gospodarcze szajki: podbieranie po drabinach pszczół z boru księdza proboszcza kraśnickiego (w sprawie występował instygator Konwentu Walenty Kanbek, #299), sprzedaż skradzionego miodu i masła w Kraśniku Żydówkom Muszynie i Markowej Starej oraz Gogajskiemu, a także utrzymywanie głównego składu łupów u grubego Jaryny w Sułowie.</p>
        </article>
        <article class="synteza-card">
          <h3>XLIX. Karta tytułowa „Acta Fundorum Anni Dni 1675” i transakcje gruntowe (#304–#307)</h3>
          <p>Po rozprawie głównej przeciwko młynarzom ze Stróży w obecności namiestnika Macieja Młodowskiego (#301) i cesji Jajczyków na rzecz Bractwa Różańcowego (#302), na skanie #304 (fol. 153r) pojawia się kaligraficzna karta tytułowa <em>ACTA Fundorum Anni Dni 1675ti</em> — druga część składowa tytułu archiwalnego całej Jednostki 23. Pod datą 25 października 1675 r. Wielki Sąd Gajony (<em>Judicium magnum Bannitum</em>) pod przewodnictwem wójta Ubalda Janaszkowicza zaprotokołował trzy transakcje gruntowe: sprzedaż ćwierci roli na Zarzeczu przez Jana Wiącka Marcinowi Rymarczykowi za 45 złp (#305–#306), kwitację Jana Jasiewicza dla Sebastiana Dubaja z 70 złp za rolę Browarowską (#306–#307) oraz sprzedaż półtorej ćwierci roli na Piaskach przez opiekunów dzieci Wojciecha Sówki Janowi Smoszkowi za 200 złp (#307).</p>
        </article>
        <article class="synteza-card">
          <h3>L. Powrót do akt z 1678 r.: edykt Stefana Zamoyskiego i kontakty z Urzędowem (#308–#311)</h3>
          <p>Skany #308–#311 (fol. 155r–156v) przynoszą wpisy sądu wójtowskiego z maja–sierpnia 1678 r. Na szczególną uwagę zasługuje nagłówek edyktu dziedzica miasta Stefana Zamoyskiego, kasztelana halickiego, w sprawie rzeczy zrabowanych podczas pożaru Kraśnika (#309), a także protestacja mieszczan z Urzędowa Macieja Łopata i Franciszka Wanatowicza przeciwko braciom Kazimierzowi i Stanisławowi Pawełkom o pobicie (#310).</p>
        </article>
        <article class="synteza-card">
          <h3>LI. Przeskok do wiosny 1673 r.: kredyt na winnicy, klatka na Piaskach i dublet fol. 159r (#312–#319)</h3>
          <p>Od fol. 157r (#312–#325) księga cofa się do roku 1673. Wawrzyniec Zając zabezpiecza dług 100 złp u Żyda Moszka na domu i winnicy na Mieczysku z prawem palenia gorzałki (#312–#313), cenzor Benedykt Nowak protestuje przeciw rajcy Stanisławowi Nawrockiemu (#315), a Macab za niestawienie pasierba zostaje skazany na klatkę na Piaskach (#314). Wśród skanów zidentyfikowano dublet mikrofilmowy karty fol. 159r (#316 i #317) dokumentujący spór Pawła Różyńskiego z Tomaszem Paźkiewiczem oraz proces Bractwa Różańcowego o ogród po Rodzonku (#316–#319).</p>
        </article>
        <article class="synteza-card">
          <h3>LII. Rzeczyca, legat testamentowy na Konwent i frymark Żyda Lewka Barana (#320–#325)</h3>
          <p>Ostatnie karty tej partii (#320–#325) ukazują bójkę kraśniczan na cmentarzu w Rzeczycy (#320), spór Andrzeja Pieniążka z Piotrem Dzierukiem o najście z siekierą (#321), kwitację kanoników regularnych (O. Augustyna Domańskiego, Jana i Ignacego Marcinkowskich) dla Jakuba Smoczanowskiego z wypłaty 20 złp zapisu testamentowego Kaspra Rodzonka (#323) oraz barwną protestację z 4 grudnia 1673 r. Żyda Lewka Barana przeciw Jędrzejowi Zaborskiemu z Urzędowa o zerwanie frymarku konia z dopłatą 9 złp (#325).</p>
        </article>
        <article class="synteza-card">
          <h3>LIII. Długi pogrzebowe, pustki z czasów powietrza i akta z 1681 r. (#326–#332)</h3>
          <p>Skany #326–#328 (fol. 163v–164v) zamykają wpisy z 1675 r.: Wojciech Dzierżanowski zabezpiecza na staju roli 40 złp na godny pogrzeb u Bartłomieja Kępki i Jadwigi Kuśnierzowskiej (#326), a przedmieszczanin Wawrzyniec Kosiński zeznaje o chałupie i roli spustoszonej podczas zarazy sprzed dwudziestu lat (#328). Następnie księga przeskakuje do lipca–sierpnia 1681 r. (#329–#332), przynosząc m.in. zeznanie żony pisarza miejskiego Skowronowskiej, wizję szkody w sklepie Żyda Smula wyrządzonej przez świnie wdowy Dubikowej (#329–#330) oraz protestację mieszczanina z Turowina Adama Stawowskiego przeciw Walentemu Żytkowicowi o zniewagę przed burmistrzem (#330–#331).</p>
        </article>
        <article class="synteza-card">
          <h3>LIV. Wszyta składka z 1672 r.: obdukcje, karczma Lendry i Bractwo Różańcowe (#333–#339)</h3>
          <p>Na fol. 167v–170v (#333–#339) zachowała się wszyta składka protokołów wójtowsko-ławniczych z maja–września 1672 r. Obejmuje ona egzekucję 160 złp długu dla Bractwa Różańca św. (#334), drobiazgową obdukcję ran Doroty Jajczykowej pobitej pałką przez Jakuba Warchoła (#335), wizję szkody w sadzie wójta Ubalda Ignaczkowica (#336) oraz cykl spraw o szkody polne pod Poświętnem i bójkę między braćmi Peronikami a Jakubem Boguttą w karczmie u Lendry (#337–#339).</p>
        </article>
        <article class="synteza-card">
          <h3>LV. Proces o świętokradztwo i wielka konfiskata dóbr Jana Bałaji z 1670 r. (#340–#347)</h3>
          <p>Kolejna wszyta składka z lat 1669–1670 (fol. 171r–174v, #340–#347) zawiera dwa wyjątkowe procesy kryminalne: sprawę Walentego Karbeli obwinionego o kradzież wotum z obrazu Najświętszej Panny i pieniędzy z puszki Bractwa Różańcowego i skazanego na tortury (#341–#342) oraz szeroko udokumentowany proces przeciwko Janowi Bałaji [Bałajczykowi] z Zarzecza (#344–#347). Po orzeczeniu banicji i konfiskaty majątku, wierzyciele chrześcijańscy i żydowscy (Jan Łapiński, Krzysztof Szada, Jakub Feliks, Berek Koplik, Dawid Rzeźnik, Jakub Horajczyk, Marek Marcha) złożyli przysięgi (w tym Żydzi w bóżnicy), a urząd dokonał taksacji nieruchomości i inwentarza Bałaji na Zarzeczu na łączną sumę 484 złp (#347).</p>
        </article>
        <article class="synteza-card">
          <h3>LVI. Wpisy z września 1669 r. i obdukcja pracowitego z Blichowa (#348–#350)</h3>
          <p>Ostatnie karty tej partii (fol. 175r–176r, #348–#350) pochodzą z najstarszej warstwy chronologicznej jednostki — września 1669 r. Dokumentują zeznania świadków o kłótni Dubikowej z Agnieszką Grabowską na rynku koło jatek (#348), obdukcję ran Żyda Barana (#349) oraz obdukcję ran pracowitego Stanisława Gordka z Blichowa pobitego kijem przez Stanisława Mąkę i Wawrzyńca Żytkowica (#350).</p>
        </article>
        <article class="synteza-card">
          <h3>LVII. Elekcja Magistratu z 1669 r. i spór o targowe cechu kowalskiego (#351–#354)</h3>
          <p>Po zeznaniach świadków w sprawie Żyda Barana przeciw Marcinowi Sitarskiemu (#351), na skanie #352 (fol. 177r) zachował się pełny protokół elekcji magistratu i cechmistrzów Kraśnika z 1 lutego 1669 r. Wybrano wówczas rajców Grzegorza Foxa, Wojciecha Kuczowica, Grzegorza Onackowica i Wojciecha Szafrankowica, wójta Ubalda Janaszkowica, ławników (Pawła Słonkowskiego, Pawła Barana, Szymona Wiąckowica) oraz cechmistrzów kuśnierskiego, szewskiego (Michał Dubik), krawieckiego (Wawrzyniec Żytkowic) i kowalskiego (Paweł Mątkowski, Sebastian Bałusieński). Z wiosny 1669 r. pochodzi ponadto manifestacja szlachcica Stanisława Leśniewskiego o wykup zastawu u Żyda Kopla (#353) oraz spór instygatora Stanisława Nawrockiego z cechmistrzami kowalskimi o nieprawne pobieranie po 3 grosze targowego od garncarzy (#354).</p>
        </article>
        <article class="synteza-card">
          <h3>LVIII. Wilkierz o płacach żniwnych z 15 VIII 1669 r. — 10 groszy za dzień (#355)</h3>
          <p>Na fol. 178v (#355) zapisano unikatowy wilkierz uchwalony wspólnie przez burmistrza Grzegorza Foxa, radę, wójta, ławników i pospólstwo miasta Kraśnika 15 sierpnia 1669 r. Wobec potanienia zbóż i wygórowanych żądań najemników władze miejskie ustanowiły maksymalną stawkę za dzień żniwa w wysokości 10 groszy pod karą 30 grzywien dla pospólstwa i 15 grzywien dla sądu, powołując na egzekutorów instygatorów Michała Dubika i Łukasza Baranowskiego.</p>
        </article>
        <article class="synteza-card">
          <h3>LIX. Proces szajki Grzegorza Bałajczyka i Michała Kozaka oraz zamknięcie woluminu (#356–#360)</h3>
          <p>Ostatnie karty aktowe księgi (fol. 179r–180v, #356–#359) dokumentują wielki proces kryminalny z 13–20 grudnia 1669 r. przeciwko Grzegorzowi Bałajczykowi, Michałowi Kozakowi i Marcinowi Kudniczkowi [Rudniczkowi?] o serię włamań i kradzieży na szkodę ławnika Błażeja Kołodziejczyka (22 pary butów i 10 skór), Piotra Kołodzieja, Żydów Feliksa (300 złp i srebrny pas zastawiony u bednarza w Chrzanowie), Moszka Kopla i Dawida Rzeźnika oraz mieszczan Jakuba Muchy, Marka Kramarza i Jana Szady. Obwinieni byli przesłuchiwani na torturach (<em>in Quaestionibus</em>, #359), a wolumin zamyka końcowa metryka mikrofilmu AP Lublin nr 110401 z 3 XI 1959 r. (#360), wieńcząca opracowanie 100% Jednostki 23.</p>
        </article>'''

analytics_html = '''        <article class="analytic-card">
          <h2 class="card-title">📦 1. Kodykologia Księgi Nr 9 (1669–1684, skany #1–#4)</h2>
          <div class="card-content">
            <p>Wolumin <strong>35/40/0/1/23</strong> (<code>178</code> kart, format <code>33 × 22,5 cm</code>) zawiera akta wójtowsko-ławnicze z dziesięciu roczników z lat <strong>1669–1684</strong> ułożonych w porządku niechronologicznym (na czele poszyty z lat 1682 i 1684).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 2. Sprawy Karne, Obdukcje i Pomówienia o Czary (1682, skany #5–#12)</h2>
          <div class="card-content">
            <p>Protokoły z maja–czerwca 1682 r. pokazują rolę urzędu wójtowskiego w rozstrzyganiu bójek sąsiedzkich (<strong>Wardęccy</strong> vs <strong>Jajczykowie</strong>, <strong>Troyczak</strong> vs <strong>Plewnik</strong>), karaniu za obrazę honoru oraz ściganiu pomówień o czary (zeznanie <strong>Jakuba Młynarskiego</strong> na <code>#9</code>, skarga <strong>Krystyny Ćwikliny</strong> na <code>#25</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏘️ 3. Rynek Nieruchomości na Podlesiu i Topografia Miasta (1682, skany #13–#20)</h2>
          <div class="card-content">
            <p>Kontrakty z 1682 r. (od <code>50</code> do <code>112 złp</code>) ujawniają gęstą sieć sąsiedzką na przedmieściu <strong>Podlesiu</strong> (<strong>Dubikowice</strong>, <strong>Szafrankowice</strong>) oraz w ulicach miejskich (<strong>Marcin Biernat</strong>, <strong>Piotr Turbiński alias Tkacz</strong>), a także wzmiankę o pożarze w mieście (<code>#20</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📜 4. Apelacje do Trybunału Zamojskiego i Relacje Kraśnik–Lublin (1684, skany #21–#24)</h2>
          <div class="card-content">
            <p>Proces między <strong>Wojciechem Dziwanowskim</strong> a mieszczaninem lubelskim <strong>Błażejem Kobierzowskim alias Ślusarzem</strong> (6–7 X 1684 r.) ukazuje procedurę apelacji od sądu miejskiego do Sądów Głównych Trybunalskich w Zamościu oraz rolę rajcy starszego <strong>Stanisława Nawrockiego</strong> jako plenipotenta.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🩺 5. Ekspertyza Dwóch Cyrulików w Procesie o Chorobę Francuską (24 IV 1682, skany #41–#43)</h2>
          <div class="card-content">
            <p>Wspólne, zgodne zeznania biegłych cyrulików — chrześcijanina <strong>Jana Chalińskiego</strong> i Żyda <strong>Mośka Cyrulika</strong> — przed sądem wójtowskim z 24 kwietnia 1682 r. pokazują profesjonalizację miejskiej ekspertyzy medyczno-sądowej i współpracę ponad podziałami wyznaniowymi.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 6. Straż Nocna i Ochrona Przeciwpożarowa Kraśnika (1682, skany #37, #39, #48)</h2>
          <div class="card-content">
            <p>Śledztwo w sprawie nocnego podpalenia/pożaru w zapuście domu wójta kraśnickiego ujawnia imienny skład straży nocnej (<strong>Tomasz Skalski</strong>, <strong>Andrzej Truskawka</strong>) i szybką mobilizację mieszczan z wodą.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏥 7. Szpital Miejski i Folwark Ojców Bonifratrów (1682, skany #31–#32, #36)</h2>
          <div class="card-content">
            <p>Akta Partii 2 potwierdzają funkcjonowanie w 1682 r. zarówno kraśnickiego szpitala ubogich, jak i folwarku <strong>Ojców Bonifratrów</strong> nabytego od rajcy lubelskiego <strong>Piotra Zabielskiego</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 8. Ochrona Praw Sierot i Rozliczenie Opieki Rajcy Chmarowica (1683, skany #49–#50)</h2>
          <div class="card-content">
            <p>Dekret Sądu Kompozytorskiego z 1683 r. pokazuje mechanizm kontroli nad opiekunem (rajcą <strong>Pawłem Chmarowicem</strong>) z udziałem pisarza miejskiego <strong>Wojciecha Dziwanowskiego</strong> i podział <code>140 złp</code> + <code>80 złp</code> długu u <strong>Żyda Kożuchnika</strong>.</p>
          </div>
        </article>
        <article class="analytics-card">
          <h3>9. Poręczenia i kwitacje między Kraśnikiem a Lublinem</h3>
          <p>Sprawa Jana Grudniewicza (#53, #55, #64) dokumentuje solidarność pięciu mieszczan kraśnickich ręczących za 40 złp długu wobec wierzyciela lubelskiego oraz rolę rajców (Stanisław Nawrocki, Matyasz Pielaszkowic) w rozliczeniach pozamiejskich.</p>
        </article>
        <article class="analytics-card">
          <h3>10. Kredyt zastawny, lichwa i spory sąsiedzkie</h3>
          <p>Zeznania świadków (Sadzik, Partika, Kabak, Mandemberk) w sprawie Sebastiana Studzika (#60–#63, #67) pokazują praktykę drobnych zastawów (5 złp, kwarta gorzałki), pobierania lichwy oraz napięcia wokół zbiegłych dłużników (Mendel Żyd).</p>
        </article>
        <article class="analytics-card">
          <h3>11. Kryminalistyka i wymiar sprawiedliwości (Szymon Rygat, Łyś)</h3>
          <p>Proces Szymona Rygata (#65–#69) ujawnia wczesnonowożytną metodę śledczą (identyfikacja odcisku lewego buta bez podkowy), a sprawy Jakuba Łysa (#72–#74) oraz pobicia Wawrzyńca Maja (#70–#71) dokumentują szczegółowe obdukcje ran śmiertelnych.</p>
        </article>
        <article class="analytics-card">
          <h3>12. Skład sędziowski i chronologia księgi (1683–1684 i powrót do 1674)</h3>
          <p>Akta z jesieni i zimy 1684 r. poświadczają urząd wójta Ubalda Janaszkowica, podwojskiego Pawła Słomkowskiego, ławnika i pisarza Sebastiana Balusowica oraz woźnych Jana Srebnickiego, Marcina Pietruszy i Andrzeja Puki; na fol. 37r (#75) księga przechodzi do wpisów z 1674 r.</p>
        </article>
        <article class="analytics-card">
          <h3>13. Krawiec Wawrzyniec Łyżkowic i rynek odzieżowy Kraśnika</h3>
          <p>Sprawy Wawrzyńca Łyżkowica (#83, #86–#88, #97, #100) odsłaniają realia rzemiosła krawieckiego: ceny szycia sukien, czapek i poprawy kontuszy, praktykę zastawiania odzieży u Żydów (2 złp 12 gr) oraz konflikty z młynarzami i mularzami.</p>
        </article>
        <article class="analytics-card">
          <h3>14. Długoletnia administracja majątkiem sierocym (1660–1680)</h3>
          <p>Rozliczenie opieki nad dobrami Wacława i Anny Rogalewskich (#91, #93–#94) jest unikatowym 20-letnim zestawieniem dochodów z arendy ogrodu, roli i stawiska w Kraśniku.</p>
        </article>
        <article class="analytics-card">
          <h3>15. Mechanizm egzekucji sądowej: intromisja, areszt i kwitacja</h3>
          <p>Proces Marianny Komieronki przeciwko Pawłowi Chmarowicowi (#82, #95–#96) krok po kroku ilustruje procedurę egzekucyjną sądu wójtowskiego: dekret, wwiązanie w grunt (pole Wronińskie), zakaz orania i siania oraz ugodową kwitację.</p>
        </article>
        <article class="analytics-card">
          <h3>16. Bezpieczeństwo publiczne i Sąd Wielki Gajony (1681–1682)</h3>
          <p>Skazanie Szymona Mosarczyka za odbicie więzienia miejskiego (#92), kary więzienia o chlebie i wodzie za kradzież prosa (#93) oraz posiedzenie Sądu Wielkiego Gajonego z udziałem wójta Ubalda Janaszkowica (#100) ukazują surowość i porządek kraśnickiego wymiaru sprawiedliwości.</p>
        </article>
        <article class="analytics-card">
          <h3>17. Ceny ziemi i nieruchomości przedmiejskich w 1682 r.</h3>
          <p>Pięć szczegółowych transakcji z okresu maj–lipiec 1682 r. pozwala uchwycić lokalny rynek nieruchomości: ogród na Podlesiu kosztował 36 złp (#111), niwka na przedmieściu 30–130 złp (#101, #113), ćwierć roli na Piaskach i Grzebieniowskiej po 60 złp (#108), a chałupka przy Bramie Lubelskiej 60 złp (#118).</p>
        </article>
        <article class="analytics-card">
          <h3>18. Topografia Kraśnika: Podlesie, Góry, Piaski i Brama Lubelska</h3>
          <p>Wpisy Partii 5 precyzyjnie lokalizują przedmieścia Podlesie (#111), Góry z drogą Niedrzwicką (#117), Piaski (#108, #122), Bramę Lubelską z sąsiedztwem domu Edelmana Żyda (#118) oraz ogród Organiściński (#123).</p>
        </article>
        <article class="analytics-card">
          <h3>19. Dziesiętnik Jakub Lisek w obronie wspólnotowego wygonu</h3>
          <p>Proces przeciwko Wojciechowi Grzymkowi i Tomaszowi Jaszkowi (#117, #119–#121, #124–#125) pokazuje instytucjonalną rolę dziesiętnika miejskiego w ochronie wspólnotowych pastwisk i dróg przepędowych przed zawłaszczeniem.</p>
        </article>
        <article class="analytics-card">
          <h3>20. Rzemieślnicy i funkcjonariusze kościelni przed sądem wójtowskim</h3>
          <p>Akta z lata 1682 r. utrwalają obecność organisty Jana Chobelewskiego (#102, #110), tkacza Kazimierza Rosyńskiego (#109), stolarza Piotra Gundka (#114), bednarza i młynarza Wojciecha Jaworskiego (#112, #118) oraz kramarki Anny Dubilowej (#109).</p>
        </article>
        <article class="analytics-card">
          <h3>21. Życie cechowe Kraśnika: szewcy, kuśnierze i winiarze</h3>
          <p>Akta z lat 1680–1681 utrwalają strukturę i obyczaje rzemieślnicze: cech szewski z cechmistrzami Stanisławem Sołeckim i Wojciechem Zaziębkowiczem? broniący swojej godności przed przybyszem z Opola (#137), kuśnierza Józefa Grotha (#137–#138) oraz winiarza Wojciecha Chudzika (#141).</p>
        </article>
        <article class="analytics-card">
          <h3>22. Powiązania handlowe ze Szczebrzeszynem i winiarnia szpitalna</h3>
          <p>Zeznanie Sebastiana Paluchowica (#132) poświadcza wyjazdy furmańskie kraśnickich Żydów na jarmarki do Szczebrzeszyna (koszt najmu furmana 5 złp), a proces organisty Grzegorza Zagórskiego (#140) informuje o funkcjonowaniu winiarni szpitalnej przy konwencie.</p>
        </article>
        <article class="analytics-card">
          <h3>23. Kradzież klasztornego alembika i siekier (1680)</h3>
          <p>Proces Stanisława Wojcika Kowalczyka i zbiegłego Perdziaka (#149–#150) odsłania wyposażenie gospodarcze klasztoru Kanoników Regularnych (alembik gorzelniany, zapasy piwa, żelazo kołodziejskie) oraz lokalne paserstwo (sprzedaż siekiery za 2 złp).</p>
        </article>
        <article class="analytics-card">
          <h3>24. Ewolucja rodzinna Rogalewskich, Tokarzów i Różyckich</h3>
          <p>Zestawienie akt z lat 1680–1682 pozwala odtworzyć losy Agnieszki Rogalewskiej (żony szewca Grzegorza Strzyżowskiego, #134, #138, #144), Mariny Tokarzówny (#142–#143) oraz strukturę władzy starościńskiej (wzmianka starosty Jakuba Sobieszowskiego na #149).</p>
        </article>
        <article class="analytics-card">
          <h3>25. Więzienie na Bramie Kraśnickiej i topografia miasta</h3>
          <p>Dekret przeciwko Stanisławowi Różyckiemu (#152) poświadcza wykorzystywanie Bramy Kraśnickiej jako aresztu miejskiego (3 dni więzienia), a transakcje z 1680 r. lokalizują ulicę Lubelską (#152), kościółek szpitalny (#158), Podlesie (#153, #158), Piaski (#160–#161) i niwkę Włochowską (#167).</p>
        </article>
        <article class="analytics-card">
          <h3>26. Zastępstwo urzędu wójtowskiego przez podwojskiego</h3>
          <p>W kwietniu i maju 1680 r. w zastępstwie nieobecnego wójta Ubalda Janaszkowica sesje sądowe i litkupy prowadził podwojski Jan Chobelewski (*pro tunc ViceAdvocatus*, #157–#158, #160, #164, #167), co dokumentuje ciągłość pracy kraśnickiej ławy.</p>
        </article>
        <article class="analytics-card">
          <h3>27. Pamięć inkursji tatarskiej i jarmarków kraśnickich</h3>
          <p>Zapis z 31 maja 1680 r. (#171) utrwala żywą w Kraśniku pamięć najazdu tatarskiego (*pod czas inkursyey Tatarskiej*), a zeznania świadków w sprawie Rosyńskiego i Skrzypka (#169–#170) ilustrują atmosferę kraśnickiego jarmarku.</p>
        </article>
        <article class="analytics-card">
          <h3>28. Mikrohistoria dziedziczenia: testament Andrzeja Wardeszki</h3>
          <p>Połączenie wpisu z 7 czerwca 1680 r. (#174–#175) z aktami z lipca 1682 r. (#117–#122) pozwala prześledzić pełny cykl pokoleniowy rodziny Wardeszków — od ustnego testamentu ojca Andrzeja po sądowy dział ojcowizny między braćmi Wojciechem i Jakubem.</p>
        </article>
        <article class="analytics-card">
          <h3>29. Limitacja żniwna (propter Ferias Messium) w rytmie sądu</h3>
          <p>Wpis z 19 lipca 1680 r. (#180) i wznowienie sesji 27 września (#181) ukazują ścisłe podporządkowanie kalendarza sądowego Kraśnika pracom polowym i żniwnym.</p>
        </article>
        <article class="analytics-card">
          <h3>30. Oskarżenia o czary i proces o dzieciobójstwo (1680)</h3>
          <p>Dwie sprawy kryminalno-obyczajowe z jesieni 1680 r. — zarzut brania ziemi spod nóg wobec Maryny Salabudziny (#185–#186) oraz proces o dzieciobójstwo służącej Zofii z nakazem tortur i odesłaniem do Sądów Zamkowych (#189–#190) — ukazują granice kompetencji sądu miejskiego.</p>
        </article>
        <article class="analytics-card">
          <h3>31. Protokoły radzieckie i konflikt arendarzy z młynarzem</h3>
          <p>Sekwencja akt *coram Officio Consulari* (#191–#200) dokumentuje spór arendarzy żydowskich z młynarzem Grzegorzem Budzińskim o spiętrzanie wody i jakość słodu (#191) oraz rolę podstarościego Jakuba Sobieszowskiego w kierowaniu spraw na kompromis (#193).</p>
        </article>
        <article class="analytics-card">
          <h3>32. Awanse społeczne: przyjęcia Jus Civile (Piasecki, Kudrelski)</h3>
          <p>Wpisy z marca 1680 r. (#200) poświadczają przechodzenie zamożnych przedmieszczan (Wojciech Piasecki, Wojciech Kudrelik/Kudrelski) do grona pełnoprawnych obywateli miasta Kraśnika poprzez przyjęcie prawa miejskiego.</p>
        </article>
        <article class="analytics-card">
          <h3>33. Laudum Publicum (IV 1680) i organizacja poboru pogłównego</h3>
          <p>Uchwała z 11 kwietnia 1680 r. (#202) w domu burmistrza Jana Barankiewicza dokumentuje mechanizm samorządowego szacunku podatku pogłównego według Laudum Lubelskiego oraz wybór egzaktorów (Puczkiewicz, Gryniewicz) ze składką 100 złp.</p>
        </article>
        <article class="analytics-card">
          <h3>34. Ochrona monopolu cechu kuśnierskiego i handel żydowski (1680)</h3>
          <p>Protestacja cechmistrza kuśnierskiego Tomasza (#216) przeciwko Żydowi Pasternakowi o skup skórek, wraz z taksą zastawów (#209) i sporami o sól, śledzie oraz miód (#211, #214, #219), obrazuje napięcia i współpracę handlową w Kraśniku.</p>
        </article>
        <article class="analytics-card">
          <h3>35. Inkwizycja na Podgórzu: konflikt o pobór podymnego (XII 1680)</h3>
          <p>Zeznania czterech świadków z 17 grudnia 1680 r. (#220–#221) odsłaniają realia egzekucji podatku podymnego przez rzeźnika Chaima Żyda oraz konflikt z Kunaszkiem na kraśnickim Podgórzu.</p>
        </article>
        <article class="analytics-card">
          <h3>36. Proces kryminalny o grabież w czasie pożaru miasta (I 1679)</h3>
          <p>Wyrok na Macieja Kępkę (#222–#225) stanowi wyjątkowe świadectwo wielkiego pożaru Kraśnika przed 1679 r., edyktów zamkowych chroniących mienie pogorzelców pod karą gardła oraz praktyki „odkupienia gardła” grzywną 100 grzywien i więzieniem.</p>
        </article>
        <article class="analytics-card">
          <h3>37. Szczegółowy dział spadkowy na Zarzeczu (Wardeszkowie, 1679)</h3>
          <p>Inwentarz działowy z 24 kwietnia 1679 r. (#226–#228) ukazuje precyzyjny podział półłanku, izby, piekarni, stodoły, narzędzi rolniczych oraz długu kościelnego (62 złp) między braćmi Jakubem i Wojciechem Wardeszkami.</p>
        </article>
        <article class="analytics-card">
          <h3>38. Rynek nieruchomości przy ul. Lubelskiej (1678): 70 złp i 170 złp</h3>
          <p>Kontrakty z 1678 r. (#232–#233, #235) dokumentują nabycie domu przy ul. Lubelskiej przez Żydów Herszka Wigdorowicza i Majera Józefowicza za 70 złp oraz sprzedaż sąsiedniej posesji Janowi Rzepce za 170 złp.</p>
        </article>
        <article class="analytics-card">
          <h3>39. Gorzelnictwo, słodownia i fundacja pogrzebowa na Konwent (1678)</h3>
          <p>Proces Piotra Kołodzieja z Żydem Markiem Chaią o garniec gorzałczany (20 złp) i słodownię (33 złp) (#244–#245) oraz zapis 50 złp na pochówek w Konwencie Kraśnickim (#240) łączą sferę gospodarczą z pobożnością mieszczańską.</p>
        </article>
        <article class="analytics-card">
          <h3>40. Mobilność do Krakowa i rachunek masy spadkowej Chudzików (1678)</h3>
          <p>Spór o domek po Wawrzyńcu Chudziku (#242–#247) poświadcza migrację kraśniczanki Maryny Chudzikówny do Krakowa oraz drobiazgową księgowość sądową (42 złp 20 gr przychodu, 32 złp podziału po 8 złp na osobę).</p>
        </article>
        <article class="analytics-card">
          <h3>41. Konflikt jurysdykcyjny wójta z kahałem i apelacja do Turobina (1678)</h3>
          <p>Spór Ubalda Janaszkowicza ze Szmerem Krawcem i Starszymi Synagogi (#254–#257, #260–#261) ujawnia próby odwoływania się kahału kraśnickiego do sąsiednich akt miejskich w Turobinie, uznane przez magistrat za naruszenie własnej jurysdykcji.</p>
        </article>
        <article class="analytics-card">
          <h3>42. Kontynuacja akt Bractwa Różańcowego i rzemiosła (1678)</h3>
          <p>Wyderkaf 50 złp Bractwa Różańcowego na ćwierci roli Zdebków (#263–#264) oraz spory krawców, szewców i młynarzy (w tym Błażeja ze Stróży, #263) dokumentują powiązania kredytowe i korporacyjne miasta z zapleczem wiejskim.</p>
        </article>
        <article class="analytics-card">
          <h3>43. Inwentarz pośmiertny burmistrza Michała Dubielewicza (1676)</h3>
          <p>Dwukolumnowy inwentarz z 1676 r. (#267) stanowi cenne źródło do kultury materialnej i stanu posiadania elity urzędniczej Kraśnika drugiej połowy XVII w.</p>
        </article>
        <article class="analytics-card">
          <h3>44. Masowe procesy wyderkafowe Konwentu (1674) i bractwo młynarzy</h3>
          <p>Seria pozwów Konwentu Kraśnickiego z X–XI 1674 r. (#271–#273) ukazuje skalę zadłużenia mieszczan z tytułu wyderkafów klasztornych, a zeznanie podwojskiego Liska (#275) poświadcza silną solidarność grupy młynarzy kraśnickich.</p>
        </article>
        <article class="analytics-card">
          <h3>45. Frymark koni, cechmistrz z Urzędowa i sprzedaż browaru za 220 złp (1674)</h3>
          <p>Akta z końca 1674 r. (#278–#284) dokumentują transakcję zamiany koni z litkupem, sprawę cechmistrza szewskiego z Urzędowa Sebastiana Łomidacha (ugoda na 23 złp) oraz sprzedaż browaru Starzyńskich Żydowi Lejbie za 220 złp.</p>
        </article>
        <article class="analytics-card">
          <h3>46. Proces o podpalenie w Budzyniu i kaucja sześciu poręczycieli (1674–1675)</h3>
          <p>Sprawa Stanisława Mazura przeciw Andrzejowi Gajowczykowi (#285–#288, #292) ilustruje procedurę dowodową w sprawach o podpalenie (<em>incendium</em>): areszt prewencyjny, poręczenie sześciu gospodarzy oraz przysięgę oczyszczającą.</p>
        </article>
        <article class="analytics-card">
          <h3>47. Szajka młynarzy ze Stróży i zbieg z Lublina Bałaj Nieborczyk (1675)</h3>
          <p>Relacja wójta i przysiężnych ze Stróży (#294, #298) ujawnia wieloletnią działalność przestępczą młyna stróskiego powiązaną ze zbiegłym z lubelskiego więzienia Bałajem Nieborczykiem.</p>
        </article>
        <article class="analytics-card">
          <h3>48. Zeznania na torturach („na Questyach”) i sieć paserów (1675)</h3>
          <p>Protokoły przesłuchań Starego Młynarza na torturach (#297) oraz jego syna Marcina (#295–#296, #300) mapują regionalną sieć paserstwa obejmującą Stróżę, Kraśnik (Żydówki Muszyna i Markowa Stara) oraz Sułów (Jaryna).</p>
        </article>
        <article class="analytics-card">
          <h3>49. Odkrycie karty tytułowej „Acta Fundorum Anni Dni 1675ti” (#304–#307)</h3>
          <p>Skan #304 (fol. 153r) stanowi wewnętrzną kartę tytułową drugiej części składowej woluminu (<em>Acta Fundorum</em>) z protokołami Wielkiego Sądu Gajonego o obrocie ziemią na Zarzeczu (45 złp, 70 złp) i Piaskach (200 złp).</p>
        </article>
        <article class="analytics-card">
          <h3>50. Edykt kasztelana halickiego Stefana Zamoyskiego o pożarze Kraśnika (#309)</h3>
          <p>Wpis z 1678 r. (#309) poświadcza bezpośrednią interwencję dziedzica miasta Stefana Zamoyskiego w sprawie ochrony mienia pogorzelców przed grabieżą po wielkim pożarze miasta.</p>
        </article>
        <article class="analytics-card">
          <h3>51. Identyfikacja dubletu mikrofilmowego (#316–#317) i prawo do wyszynku (#313)</h3>
          <p>W ramach audytu kodykologicznego zidentyfikowano zdublowane ujęcie mikrofilmu na skanach #316–#317 (fol. 159r), a kontrakt Zająca z Żydem Moszkiem (#313) dokumentuje zastaw winnicy z prawem palenia gorzałki na 100 złp.</p>
        </article>
        <article class="analytics-card">
          <h3>52. Legat na Konwent Kraśnicki (20 złp) i frymark Żyda Lewka Barana (#323, #325)</h3>
          <p>Kwitacja kanoników regularnych (#323) potwierdza realizację zapisu Kaspra Rodzonka, zaś protestacja Żyda Lewka Barana przeciw Zaborskiemu z Urzędowa (#325) ukazuje realia handlu końmi i reklamacji „dychawicy”.</p>
        </article>
        <article class="analytics-card">
          <h3>53. Retrospekcja zarazy z czasów potopu i kontakty z Turowinem (#328, #330–#331)</h3>
          <p>Zeznanie Wawrzyńca Kosińskiego (#328) z 1675 r. dokumentuje spustoszenie chałup i ról podczas powietrza sprzed dwudziestu lat, a protestacja Adama Stawowskiego z Turowina (#330–#331) ukazuje spory przed urzędem miejskim w 1681 r.</p>
        </article>
        <article class="analytics-card">
          <h3>54. Karczma Lendry i drobiazgowe obdukcje z 1672 r. (#335, #337–#339)</h3>
          <p>Składka z 1672 r. utrwala karczmę Lendry jako miejsce spotkań i konfliktów mieszczan (#337–#338) oraz szczegółową obdukcję ran Doroty Jajczykowej (#335) i Marianny Jędrzejowej (#339).</p>
        </article>
        <article class="analytics-card">
          <h3>55. Tortury w procesie o świętokradztwo i taksa dóbr na Zarzeczu — 484 złp (#341–#347)</h3>
          <p>Sprawa Walentego Karbeli (#341–#342) poświadcza stosowanie tortur przy kradzieży wotów kościelnych, zaś egzekucja majątku Jana Bałaji (#344–#347) przynosi bezcenną taksę ról, ogrodów i inwentarza na Zarzeczu (484 złp) oraz przysięgi Żydów w bóżnicy.</p>
        </article>
        <article class="analytics-card">
          <h3>56. Najstarsza warstwa akt z 1669 r.: rynek, jatki i Blichów (#348–#350)</h3>
          <p>Wpisy z września 1669 r. odsłaniają realia kłótni na rynku koło jatek (#348), obdukcję Żyda Barana (#349) oraz obecność mieszkańców sąsiedniego Blichowa przed sądem wójtowskim w Kraśniku (#350).</p>
        </article>
        <article class="analytics-card">
          <h3>57. Elekcja magistratu i starszych cechowych z 1 II 1669 r. oraz spór o targowe (#352–#354)</h3>
          <p>Protokół elekcyjny z 1669 r. (#352) rekonstruuje pełną elitę władzy i rzemiosła Kraśnika (rajcy, wójt, ławnicy, cechmistrzowie czterech cechów i poborcy), a proces z maja 1669 r. (#354) ujawnia spór cechu kowalskiego o 3 grosze targowego od garncarzy.</p>
        </article>
        <article class="analytics-card">
          <h3>58. Wilkierz miejski o taksie płac żniwnych z 15 VIII 1669 r. (#355)</h3>
          <p>Uchwała Rady i Pospólstwa z 15 sierpnia 1669 r. (#355) stanowi bezpośredni dowód regulacji lokalnego rynku pracy przez samorząd Kraśnika (limit 10 groszy za dzień pracy przy żniwach pod rygorem grzywien 30 i 15).</p>
        </article>
        <article class="analytics-card">
          <h3>59. Sieć paserska Kraśnik–Chrzanów i zeznania na torturach z XII 1669 r. (#356–#360)</h3>
          <p>Grudniowy proces szajki Grzegorza Bałajczyka i Michała Kozaka (#356–#359) łączy zeznania chrześcijańskich i żydowskich poszkodowanych (m.in. 22 pary butów, 300 złp towaru, srebrny pas w Chrzanowie) z przesłuchaniami na torturach, zamykając komplet 360 skanów Jednostki 23.</p>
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
      AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/23 (dawna sygn. 9 / mikr. 110401) [1669–1684]
    </div>
  </div>

  <!-- HERO HEADER -->
  <header class="hero">
    <h1>Akta Miasta Kraśnika – Księga Wójtowsko-Ławnicza i Acta Fundorum (J23)</h1>
    <div class="subtitle">Księga Wójtowsko-Ławnicza i Acta Fundorum (1669–1684) • Partie 1–15 (100% — skany 1–360 z 360) • Sygn. 35/40/0/1/23</div>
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
      <span class="tab-badge">Rozdziały I–LIX</span>
    </button>
    <button class="tab-btn purple-tab" onclick="switchTab('analytics-tab', this)">
      <span>💡 Karty Analityczne i Odkrycia</span>
      <span class="tab-badge">Karty 1–59</span>
    </button>
  </nav>

  <main class="container">

    <!-- SEKCJA 1: TABELA GŁÓWNA SKANÓW -->
    <section id="main-tab" class="tab-content active">
      <div class="stats-grid">
        <div class="stat-card primary">
          <div class="stat-title">Postęp Indeksacji Jednostki 22</div>
          <div class="stat-value" id="kpiMainCount">__MAIN_COUNT__</div>
          <div class="stat-desc">Całość jednostki: skany 1–360 z 360 (fol. 1r–180v + metryki, 100%) • AP Lublin</div>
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
          <div class="stat-value">1669–1684 r.</div>
          <div class="stat-desc">59 kart analitycznych • 59 rozdziałów syntezy</div>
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
      const linkUrl = item.link_swa || item.link_archiwum || 'https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990144';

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

output_path = '/home/ubuntu/workspace/Gen/krasnik_j23_kompendium_calosc.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_template)

print(f"Generated {output_path} successfully ({len(html_template)} bytes).")
