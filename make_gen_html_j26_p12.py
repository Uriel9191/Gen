#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tworzy generate_j26_html_part12_authentic.py na bazie generate_j26_html_part11_authentic.py,
aktualizując metadane do Partii 12 (skany 1-300, 1236 profili, Rozdziały I-XLVIII, Karty 1-48)
oraz dopisując Rozdziały XLV-XLVIII i Karty 45-48.
"""

import os

BASE_DIR = "/home/ubuntu/workspace/Gen"
SRC = os.path.join(BASE_DIR, "generate_j26_html_part11_authentic.py")
DST = os.path.join(BASE_DIR, "generate_j26_html_part12_authentic.py")

NEW_CHAPTERS = '''
        <article class="synthesis-chapter" id="rozdzial-45">
          <h3>Rozdział XLV. Dyscyplina obyczajowa i dekret biskupi przeciw służbie u Żydów (marzec 1724, skany #276–#281)</h3>
          <p>Wpisy z pierwszej połowy marca 1724 r. dokumentują bezprecedensową akcję sądu wójtowskiego pod rezydencją Jakuba Gizińskiego przeciwko pięciu służącym dziewkom oskarżonym o kontakty z żołnierzami i służbę w domach żydowskich (#278–#279). Zeznania Gabryelowej Hendlowej, Marcina Ucznia Gabryelowego i Berka ukazały nocne zajścia w gospodzie Jankowej, a wyroki z 10 III 1724 r. wymierzyły surowe kary chłosty pod pręgierzem (80 plag dla Katarzyny Luczonki, 100 rózg dla Zośki Dziadówny, 30 plag dla starszej kucharzówny) oraz wdrożyły dekret komisarski Biskupa Krakowskiego nakazujący opuszczenie służby u Żydów do najbliższej niedzieli.</p>
          <p>Równolegle księga utrwaliła liczne procesy o długi winiarki Maryanki Szymonowiczowej z przysięgą na rodał w bóżnicy (#276), manifestację kaprala lejbregimentu Józefa Wiśniowskiego przeciw kramarzowi Judzie Berkowiczowi (#277) oraz nietypowy spór klasztoru kanoników regularnych ze strzelcem opata pokrzywnickiego Stanisławem Wojcickim o odbicie przywiezionego z Rzeczycy niedźwiedzia (#281).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-46">
          <h3>Rozdział XLVI. Taksacje budowlane, wyderkafy różańcowe i rozboje jarmarczne (marzec–kwiecień 1724, skany #282–#286)</h3>
          <p>Koniec marca i kwiecień 1724 r. przyniosły ważne akta majątkowe i spadkowe. Przysięgli ławnicy Wojciech Pakan i Jakub Zysk dokonali szczegółowej taksacji dwóch stodół po zmarłym Wojciechu Peroniu, zabezpieczając 10 zł dla córki Właska (#283), zaś Jan i Ewa Grymuzowie zrezygnowali plac po Wojciechu Łasku na wyderkaf (3 zł 25 gr od sumy 50 zł) na rzecz Bractwa Różańcowego, pokwitowany własnoręcznym podpisem ks. Sebastyjana Korzennego (#284).</p>
          <p>W życiu codziennym miasta dominowały procesy kupca Lachmana Słomowicza z braćmi Barankowiczami (#282–#283) oraz gwałtowne protestacje: Marka Szymonowicza z Modliborzyc przeciw Janowi Burkowi z Leśnicy o rabunek sukna i 18 zł podczas jarmarku (#285), Wojciecha Młotkowskiego o bezprawne zajęcie 10 sztuk bydła (#286) i kowala Gabryela Hendla o skopanie żony przez żołnierza na rynku (#286).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-47">
          <h3>Rozdział XLVII. Inkwizycje rynkowe, intromisje i spory klasztorne o legat Marcina Sępy (kwiecień–maj 1724, skany #287–#294)</h3>
          <p>Inkwizycje z 21 IV 1724 r. wyjaśniły zarówno pochodzenie białej klaczy kupionej w Beresteczku za 11 talarów bitych przez Pawła Jedencarza (#287), jak i dramatyczną bójkę kowalki Gabryelowej Hendlowej z żołnierzami przed gospodą Zoruchowej, relacjonowaną przez Antoniego i Antoniową Słupskich (#288; fotografia tej samej karty została powtórzona jako dublet na skanie #289).</p>
          <p>W maju 1724 r. sąd przeprowadził pomiary i intromisję placu hadaśkiego przy Bramie Lubelskiej (4 × 10 × 9 łokci, #290), sprzedaż części roli Młynarczykowskiej przez Annę Młynarczykową Wojciechowi Kawce i Katarzynie Grymkównie za 60 zł (#292–#293), a kaznodzieja klasztorny ks. Piotr Chrapowicki dochodził licznych długów po zmarłym Marcinie Sępie legowanych na Msze św. od Jana Sępa, Zwardziewki, Marcina Cwoki i Jakubowej Kominiarskiej (#292–#294). W inkwizycjach obyczajowych pojawiły się również spory rzemieślników o ważność ślubów w Bełżycach i Janowcu (#291).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-48">
          <h3>Rozdział XLVIII. Obraza sądu, bójki sąsiedzkie i transakcje ogrodowe (maj 1724, skany #295–#300)</h3>
          <p>Ostatnia partia księgi z drugiej połowy maja 1724 r. dokumentuje sprzedaż ogrodu Torowskiego za Bramą Krakowską Benedyktowi Strzałkowskiemu za 36 zł (#295) oraz ogrodu Mrozowskiego za Bramą Lubelską przy winiarni Icka Dawidowicza za 32 zł (#299). Równocześnie urząd surowo ukarał furmana Pawła Jedencarza za obrazę panów radnych („żeby mnie lepiej świniarze osądzili”) grzywną 6 grzywien, 4 funtami wosku kościelnego i publicznymi przeprosinami (#296).</p>
          <p>Seria obdukcji i inkwizycji ujawniła liczne konflikty sąsiedzkie i kradzieże: nocną kradzież 15 tynfów u Walentego Dubia ze Stróży w gospodzie Herszka Laybusiowicza (#295–#296), zniewagi między Szymonem Kankowiczem a Andrzejem Śmigurą z użyciem wyzwisk o „Moskalach” (#296–#297), krwawą bójkę kobiet przy pędzeniu bydła między Barbarą Decykową a Pyzikową z interwencją Stanisława Pyzika (#296–#298), a także procesy Maryanki z Adamem Tokarczykiem, Stanisławem Balasą i Józefem Pąkiem wraz z cennymi notowaniami cen zbóż z maja 1724 r. (#299–#300).</p>
        </article>'''

NEW_CARDS = '''
        <article class="analytic-card">
          <h4>Karta 45. Egzekucja dekretu Biskupa Krakowskiego (skany #278–#279)</h4>
          <p>Unikatowe akta z 10 III 1724 r. pokazujące mechanizm kontroli obyczajowej miasta: przesłuchanie pięciu dziewek, kary od 30 do 100 plag pod pręgierzem oraz zakaz służby chrześcijanek u ludności żydowskiej pod groźbą wyświecenia.</p>
          <div class="meta">Skany: #278–#279 • Marzec 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 46. Taksacja stodół i wyderkaf różańcowy (skany #283–#284)</h4>
          <p>Ławnicy Wojciech Pakan i Jakub Zysk wyceniają dwie stodoły po Wojciechu Peroniu (10 zł dla córki Właska), a Jan i Ewa Grymuzowie przekazują wyderkaf na rzecz Bractwa Różańcowego za pokwitowaniem ks. Sebastyjana Korzennego.</p>
          <div class="meta">Skany: #283–#284 • Marzec 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 47. Legat mszalny Marcina Sępy i rola Młynarczykowska (skany #292–#294)</h4>
          <p>Ks. Piotr Chrapowicki egzekwuje 66 zł 20 gr długów spadkowych na Msze św. od rodziny i sąsiadów zmarłego Marcina Sępy (z obniżeniem długu ubogiej Zwardziewce), równolegle do sprzedaży roli Młynarczykowskiej za 60 zł.</p>
          <div class="meta">Skany: #292–#294 • Maj 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 48. Obraza urzędu i bójka Decykowej z Pyzikową (skany #296–#300)</h4>
          <p>Paweł Jedencarz skazany na wosk do zakrystii i 6 grzywien za obrazę radnych; drobiazgowe zeznania o bójce kobiet przy bydle, kradzież w karczmie Herszka Laybusiowicza i sprzedaż ogrodów przy Bramie Krakowskiej i Lubelskiej.</p>
          <div class="meta">Skany: #296–#300 • Maj 1724</div>
        </article>'''


def main():
    with open(SRC, "r", encoding="utf-8") as f:
        code = f.read()

    replacements = [
        ("main_data_j26_part11.json", "main_data_j26_part12.json"),
        ("gen_data_j26_part11.json", "gen_data_j26_part12.json"),
        ("Partie 1–11 (skany 1–275 z 835)", "Partie 1–12 (skany 1–300 z 835)"),
        (
            "Partie 1–11: skany 1–275 z 835 (metryki, okładka, fol. 1r–135v) • AP Lublin",
            "Partie 1–12: skany 1–300 z 835 (metryki, okładka, fol. 1r–147v) • AP Lublin",
        ),
        ("Rozdziały I–XLIV", "Rozdziały I–XLVIII"),
        ("Karty 1–44", "Karty 1–48"),
        ("44 karty analityczne • 44 rozdziały syntezy", "48 kart analitycznych • 48 rozdziałów syntezy"),
    ]

    for old, new in replacements:
        assert old in code, f"Nie znaleziono wzorca: {old}"
        code = code.replace(old, new)

    chapter_anchor = "        </article>'''\n\nanalytics_html"
    assert chapter_anchor in code, "Nie znaleziono kotwicy końca rozdziałów"
    code = code.replace(chapter_anchor, "        </article>" + NEW_CHAPTERS + "'''\n\nanalytics_html", 1)

    card_anchor = "        </article>'''\nmain_data_json"
    assert card_anchor in code, "Nie znaleziono kotwicy końca kart analitycznych"
    code = code.replace(card_anchor, "        </article>" + NEW_CARDS + "'''\nmain_data_json", 1)

    with open(DST, "w", encoding="utf-8") as f:
        f.write(code)

    print(f"Zapisano {DST}")


if __name__ == "__main__":
    main()
