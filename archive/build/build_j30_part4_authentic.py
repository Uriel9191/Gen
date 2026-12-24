#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 4 Jednostki 30 (skany 76-100 z 176, pag. 35-49v, lata 1733-1744).
Łączy rekordy Partii 1-3 (#1-#75) z nowymi rekordami (#76-#100) do main_data_j30_part4.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990251"

with open("/home/ubuntu/workspace/Gen/main_data_j30_part3.json", "r", encoding="utf-8") as f:
    part3 = json.load(f)

records_part4 = [
    {
        "nr_skanu": "76",
        "pagina": "pag. 35",
        "data_rok": "1736",
        "osoby_i_podmioty": (
            "Tomasz Młynarczyk (wójt); Wojciech Michoń; Andrzej Pionek; Wojciech Kawka; "
            "Stanisław Rzadkowski; Wdowa Grzymkowa; Jakub Troyczak; Matyasz Stróżniczek; "
            "Paweł Kępka; Józef Zdyb; Marcin Zdyb; Marcin Russak; Franciszek Jazdyk; "
            "Bartosz Zdyb; Jan Cwiek; Matyasz Zięc Truskawcin [Matyasz Truskawcin]; "
            "Wojciechowa Russakowa; Michał Wolak; Piotr Wolak; Błażej Garncarz; "
            "Szymon Truskawka; Marcin Cwieka; Jan Bogutka; Wawrzyniec Jazdyk; Matyasz Sidacz"
        ),
        "kategoria": "Regestr podatkowy (Sympla / Góry i Podlesie)",
        "opis_sprawy": "Rejestr składki na symplę dla Przedmieścia Góry i Podlesie wybierany przez wójta Tomasza Młynarczyka (23 pozycje podatników, m.in. Wojciech Michoń, Stanisław Rzadkowski, Jakub Troyczak, Józef i Marcin Zdybowie, Jan i Marcin Cwiekowie, Michał i Piotr Wolacy, Szymon Truskawka, Matyasz Sidacz) oraz Summa: 78 zł 24 gr.",
        "kwoty_i_podatki": "Summa (Góry i Podlesie): 78 zł 24 gr",
        "transkrypcja": (
            "35.\n"
            "Góry y Podlesie Wybierał Tomasz Młynarczyk\n"
            "Wojciech Michoń: 4 / 0\n"
            "Andrzej Pionek: 4 / 0\n"
            "Wojciech Kawka: 4 / 24\n"
            "Stanisław Rzadkowski: 2 / 0\n"
            "Wdowa Grzymkowa: 4 / 24\n"
            "Jakub Troyczak: 4 [lub 7?] / 24\n"
            "Matyasz Stróżniczek: 2 / 12\n"
            "Paweł Kępka: 1 / 6\n"
            "Jozef Zdyb: 6 / 0\n"
            "Marcin Zdyb: 3 / 6\n"
            "Marcin Russak: 6 / 0\n"
            "Franciszek Jazdyk: 2 / 12\n"
            "Bartosz Zdyb: 2 / 12\n"
            "Jan Cwieka y za Oyca swego: 7 / 6\n"
            "Matyasz Zięc Truskawcin: 3 / 18\n"
            "Wojciechowa Russakowa: 1 / 6\n"
            "Michał y Piotr Wolacy: 3 / 18\n"
            "Błażej Garncarz: 2 / 0\n"
            "Szymon Truskawka: 3 / 0\n"
            "Marcin Cwieka: 3 / 12\n"
            "Jan Bogutka: 2 / 0\n"
            "Wawrzyniec Jazdyk: 1 / 6\n"
            "Matyasz Sidacz: 0 / 18\n"
            "Summa: 78 / 24"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "77",
        "pagina": "pag. 35v",
        "data_rok": "1733–1736",
        "osoby_i_podmioty": (
            "Mikołaj Grzymek (szafarz); Grzegorz Pilaszkiewicz (szafarz); "
            "Szauł Wigdorowicz [Szauł Wigdorowicz]; "
            "Jmć Pan Strażnik Koronny; Matyasz Fruga (poborca); Matyasz Łaszkowicz (poborca); "
            "Andrzej Zdybiowicz (rezydent / burmistrz)"
        ),
        "kategoria": "Regestr skarbowy (Miasto i Około Miasta)",
        "opis_sprawy": "Zbiorczy rachunek składek pogłównych i miesięcznych w Mieście i Około Miasta z lat 1733–1736 (19 pozycji, łączna suma 1515 zł 17 gr): pogłówne wrześniowe i marcowe, szarwark do Zamościa (42 zł 27 gr), składka na dług Szauła Wigdorowicza (140 zł 25 gr), na Jmć Pana Strażnika Koronnego (54 zł), na Polską Chorągiew (59 zł 5 gr), na puszkarza, na prowiant Moskwie w 1735 i 1736 r. oraz na siano Moskalom do Kocka w marcu 1736 r. (39 zł).",
        "kwoty_i_podatki": "Suma łączna 1733–1736 (Miasto): 1515 zł 17 gr",
        "transkrypcja": (
            "35v\n"
            "Składki Pogłowne y Miesięczne pieniądze w Mieście y Około Miasta.\n"
            "W Mieście y Około Miasta w Roku 1733cim Wybierali Szafarze Pogłowne Wrześniowe Mikołay Grzymek y Grzegorz Pilaszkiewicz: 132 / 15\n"
            "Ciż Szafarze Wybierali Pogłowne Marcowe w Roku 1734tym: 135 / 0\n"
            "W tymże Roku 1734tym dnia 6 Lipca Składka Uchwalona bez Sympel na Szarwark do Zamościa w Mieście y Około Miasta: 42 / 27\n"
            "W tymże Roku 1734tym d. 30 Augusti Składka Uchwalona na dług Szaułowi Wigdorowiczowi na Sympel 7: 140 / 25\n"
            "W tymże Roku 1734tym Pogłowne Wrześniowe ciż Szafarze Wybierali: 140 / 25\n"
            "W Roku tymże Składka Uchwalona w Mieście y Około Miasta na Niedziel 4 na Jmć Pana Strażnika Koron: na pierwszą rathę Wybierali Matyasz Fruga y Matyasz Łaszkowicz: 54 / 0\n"
            "Item w tymże Roku na drugą rathę Wybierał Mikołay Grzymek na inną Polską Chorągiew: 59 / 5\n"
            "W Roku 1735 Dnia 20 Marca Składka Uchwalona za Rezydencyi Sław: Andrzeja Zdybiowicza na Puszkarza Szafarze Wybierali: 19 / 28\n"
            "W tymże Roku 1735 Pogłowne Marcowe Ciż Szafarze Wybierali: 151 / 16\n"
            "Miesięczne pieniądze na prowiant Moskwie w Roku 1735 Wybierał na Miesiąc January Grzegorz Pilaszkiewicz: 71 / 5\n"
            "Na Miesiąc February Wybierali Mikołay Grzymek z Pilaszkiewiczem: 86 / 5\n"
            "Na Miesiąc Marzec Ciż Szafarze Wybierali: 41 / 25\n"
            "Na Miesiące dwa Junij et Julij Ciż Szafarze Wybierali: 50 / 0\n"
            "Na Miesiąc Augusti Ciż Szafarze Wybierali: 25 / 0\n"
            "Pogłowne Wrześniowe w Roku 1735 Ciż Szafarze Wybierali: 143 / 12\n"
            "Na Miesiąc 7ber w Roku 1735 Ciż Wybierali Grażyna 6ber: 38 / 29\n"
            "Na Miesiąc 9ber Ciż Wybierali Szafarze: 44 / 10\n"
            "Ciż Szafarze Wybierali na dwa Miesiące 7ber y 8ber na Wóły 1735: 37 / 15\n"
            "W Roku 1736 Ciż Szafarze Wybierali na Cztery Miesiące Februario, Martio, Aprili et Majo na same porcye: 61 / 15\n"
            "Ciż Szafarze Wybierali pieniądze na siano Moskalom do Kocka na Miesiąc Marzec w Roku 1736: 39 / 0\n"
            "[Suma:] 1515 / 17"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "78",
        "pagina": "pag. 36",
        "data_rok": "1735",
        "osoby_i_podmioty": "Pinkwas Dawidowicz (starozakonny, konsens / rozliczenie)",
        "kategoria": "Regestr prowiantu i furażu (Przedmieścia)",
        "opis_sprawy": "Regestr zbóż na prowiant i furaż dla wojsk moskiewskich na styczeń i luty 1735 r. z trzech przedmieść (Piasek, Zarzecze, Góry i Podlesie — owies, żyto, krupy, siano), rozliczenie pożyczki żyta i mąki z dworu stróskiego oraz zakup 15 korcy żyta od Starozakonnego Pinkwasa Dawidowicza po 5 zł za korzec.",
        "kwoty_i_podatki": "Piasek: 33 kon., 6 kor. owsa, 2 1/2 krup, 8 kor. 1 fura żyta; Zarzecze: 42 kon., 7 kor. owsa, 1/2 krup, 10 kor. 1 fura żyta; Góry i Podlesie: 20 kon., 2 kor. owsa, 1 1/2 krup, 5 kor. żyta; 5 zł za korzec żyta u P. Dawidowicza",
        "transkrypcja": (
            "36.\n"
            "Regestr Należących Zboż na Prowiant y Furaże dla Moskwy na Dwa Miesiące Styczeń y Luty w Roku 1735 na Trzech Przedmieściach.\n"
            "Przedmieście Piasek | Owies: Kon. 33, Kor. 6 | Krupy: 2 1/2 | Żyto: 8, 1 | Siano: 9, 3, 13, 2\n"
            "Przedmieście Zarzecze | Owies: Kon. 42, Kor. 7 | Krupy: 1/2 | Żyto: 10, 1 | Siano: 26, 2, 20, 3\n"
            "Przedmieście Góry y Podlesie | Owies: Kon. 20, Kor. 2, 2 | Krupy: 1 1/2 | Żyto: 5 | Siano: 15, 5, 2\n"
            "W tymże Roku 1735 Zapożyczanego Żyta w Stróskim Dworze na prowiant: 26\n"
            "W tymże Dworze zapożyczanej Mąki na Miesiąc Czerwiec: 6\n"
            "To Żyto jest Oddane z Pospólstwa także y za Mąkę Żytem Oddali.\n"
            "W tymże Roku 1735tym Wzięto na Pospólstwo na Prowiant Moskwie Wymiaru Korcy: 15\n"
            "Wymiar był na ten czas Korzec jeden y takes my się zgodzili po Złotych Pięć z Starozakonnym Pinkwaszem Dawidowiczem."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "79",
        "pagina": "pag. 36v",
        "data_rok": "1733–1735",
        "osoby_i_podmioty": (
            "Sebastian Bartoszek (wójt z Piasku); "
            "Paweł Wiatrek (wójt z Zarzecza); "
            "Tomasz Młynarczyk (wójt z Gór i Podlesia)"
        ),
        "kategoria": "Regestr skarbowy (Przedmieścia)",
        "opis_sprawy": "Zestawienie składek pogłównych, szarwarków do Zamościa, długu Szauła Wigdorowicza i składek na puszkarza z lat 1733–1735 dla trzech przedmieść: Piasek (wójt Sebastian Bartoszek — suma 408 zł 27 gr), Zarzecze (wójt Paweł Wiatrek — suma 374 zł 20 gr) oraz Góry i Podlesie (Tomasz Młynarczyk — suma 213 zł 20 gr).",
        "kwoty_i_podatki": "Piasek: 408 zł 27 gr; Zarzecze: 374 zł 20 gr; Góry i Podlesie: 213 zł 20 gr",
        "transkrypcja": (
            "36v\n"
            "Przedmieście Piasek Sebestyan Bartoszek Wuyt Wybierał\n"
            "W Roku 1733cim Pogłowne Wrześniowe: 64 / 0\n"
            "W Roku 1734tym Pogłowne Marcowe ten Bartoszek Wybierał: 67 / 15\n"
            "W Roku tymże 1734tym Składka na Szarwark do Zamościa bez Sympel Uchwalona tenże Bartoszek wybierał: 82 / 6\n"
            "W Roku tymże Składka Uchwalona na dług Szaułowi na sympel 7: 179 / 10\n"
            "W Roku 1734tym Pogłowne Wrześniowe tenże Bartoszek wybierał: 70 / 15\n"
            "W Roku 1735tym Składka Uchwalona Puszkarzowi tenże Wybierał na Kwartały Nowego Roku y Środopostny: 21 / 10\n"
            "[Suma Piasek:] 408 / 27\n"
            "Przedmieście Zarzecze Wybierał Paweł Wiatrek Wuyt\n"
            "W Roku 1733cim Pogłowne Wrześniowe tenże Wiatrek: 98 / 0\n"
            "W Roku 1734tym Pogłowne Marcowe tenże: 106 / 15\n"
            "W tymże Roku 1734tym Składka Uchwalona bez Sympel na Szarwark do Zamościa Ludziom tenże: 75 / 13\n"
            "W tymże Roku 1734tym Pogłowne Wrześniowe tenże Wiatrek: 95 / 0\n"
            "[Suma Zarzecze:] 374 / 20\n"
            "Góry y Podlesie Wybierał Tomasz Młynarczyk\n"
            "W Roku 1733cim Pogłowne Wrześniowe: 58 / 0\n"
            "W Roku 1734tym Pogłowne Marcowe tenże: 59 / 0\n"
            "W tymże Roku 1734 Składka Uchwalona bez Sympel do Zamościa: 40 / 20\n"
            "W tymże Roku 1734 Pogłowne Wrześniowe tenże Młynarczyk: 56 / 0\n"
            "[Suma Góry i Podlesie:] 213 / 20"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "80",
        "pagina": "pag. 37",
        "data_rok": "1734–1735",
        "osoby_i_podmioty": "Józef Zdyb (wójt z Gór i Podlesia)",
        "kategoria": "Regestr skarbowy (Góry i Podlesie)",
        "opis_sprawy": "Rachunek poborcy Józefa Zdyba, wójta z Gór i Podlesia, za lata 1734–1735: sympla 7 (103 zł 16 gr), pogłówne marcowe i wrześniowe (po 71 zł), składki puszkarskie za 4 kwartały (po 11 zł 1 gr), prowiant dla wojsk moskiewskich na styczeń–listopad 1735 r. w pieniądzach (suma 340 zł 22 gr + 51 zł 7 gr) oraz w naturze (żyto, krupy, owies).",
        "kwoty_i_podatki": "340 zł 22 gr + 51 zł 7 gr (oraz 25 kor. 12 garcy żyta, 30 garcy krup, 19 garcy owsa)",
        "transkrypcja": (
            "37.\n"
            "Przedmieście Góry y Podlesie\n"
            "Jozef Zdyb Wuyt z Gór y Podlesia ma Wybierać Składkę na Sympel Siedm Uchwaloną Dnia 30 Augusti 1734: 103 / 16\n"
            "Tenże Zdyb Wybierał Pogłowne Marcowe w Roku 1735tym: 71 / 26\n"
            "Tenże Zdyb Wybierał Pogłowne Wrześniowe w Roku 1735tym: 71 / 9\n"
            "Tenże Zdyb Wybierał Puszkarskie pieniądze za dwa Kwartały Nowego Roku y Środopostny w Roku 1735tym: 11 / 1\n"
            "Tenże Zdyb Wybierał na drugie dwa Kwartały Święto Jański y Świętego Michała w Roku 1735tym: 11 / 1\n"
            "Tenże Zdyb Wybierał na Dwa Miesiące January y February na Prowiant Moskwie w Roku 1735: 36 / 10\n"
            "Tenże Zdyb Wybierał pieniądze na Dwa Miesiące Juny et July 1735 Roku: 44 / 5\n"
            "[Suma cząstkowa:] 340 / 22\n"
            "Tenże Zdyb Wybierał prowiant y pieniądze na Miesiąc Augusti 1735 Roku: Żyto 6, Krupy 12, Pieniądze 6 / 12\n"
            "Tenże Wybierał Prowiant y pieniądze na Miesiąc 7ber 1735 Roku: Żyto 9, Krupy 11 1/2, Owies 30 / 25\n"
            "Tenże Zdyb Wybierał Prowiant na Miesiąc 8ber 1735 Roku: Żyto 9, Krupy 20, Owies 11 1/2 / 19 / 25\n"
            "[Suma dalsza:] 51 / 7"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "81",
        "pagina": "pag. 37v",
        "data_rok": "1735",
        "osoby_i_podmioty": "Kazimierz Tokarczyk (wójt z Piasku)",
        "kategoria": "Regestr skarbowy (Przedmieście Piasek)",
        "opis_sprawy": "Rachunek wójta Kazimierza Tokarczyka z Przedmieścia Piasek za 1735 r.: pogłówne marcowe (75 zł 6 gr), prowiant dla Moskwy na czerwiec–sierpień (51 zł 15 gr, 6 zł 14 gr oraz 8 kor. 12 1/2 gar. żyta, suma 133 zł 5 gr), pogłówne wrześniowe (75 zł 18 gr) i składka puszkarska za kwartały św. Jana i św. Michała (20 zł 24 gr, suma 96 zł 12 gr).",
        "kwoty_i_podatki": "133 zł 5 gr (wiosna–lato 1735) + 96 zł 12 gr (jesień 1735)",
        "transkrypcja": (
            "37v\n"
            "Kazimierz Tokarczyk Wuyt z Piasku w Roku 1735 Wybierał Pogłowne Marcowe: 75 / 6\n"
            "W tymże Roku 1735 Tenże Wybierał na Prowiant Moskwie na dwa Miesiące Czerwiec y Lipiec: 51 / 15\n"
            "W tymże Roku 1735 Tenże Wybierał Pieniądze Moskwie na Miesiąc Augusti: 6 / 14\n"
            "[Suma:] 133 / 5\n"
            "Na tenże Miesiąc Augusti tenże Wybierał Prowiant: Żyto 8, Krupy 12 1/2\n"
            "W tymże Roku 1735 tenże Wybierał Pogłowne Wrześniowe: 75 / 18\n"
            "W tymże Roku 1735 tenże Wybierał Puszkarskie pieniądze na dwa Kwartały Święto Jański y Św. Michalski: 20 / 24\n"
            "[Suma:] 96 / 12"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "82",
        "pagina": "pag. 38",
        "data_rok": "1734–1735",
        "osoby_i_podmioty": (
            "Stanisław Decyk (wójt z Zarzecza); "
            "Stanisław Kilianek (wójt z Zarzecza)"
        ),
        "kategoria": "Regestr skarbowy (Przedmieście Zarzecze)",
        "opis_sprawy": "Rachunek wójtów z Zarzecza za 1734–1735 r.: Stanisław Decyk (sympla 7, pogłówne marcowe 86 zł 6 gr, prowiant styczeń–luty 50 zł 10 gr, puszkarskie 18 zł 29 gr = 155 zł 17 gr) oraz Stanisław Kilianek (prowiant czerwiec–sierpień 70 zł 25 gr + 6 zł 28 gr i 12 1/2 kor. żyta, puszkarskie 19 zł 11 gr, pogłówne wrześniowe 107 zł = 204 zł 4 gr).",
        "kwoty_i_podatki": "155 zł 17 gr (S. Decyk); 204 zł 4 gr (S. Kilianek)",
        "transkrypcja": (
            "38.\n"
            "Stanisław Decyk Wuyt z Zarzecza miał Wybierać Składkę na Sympel 7 w Roku 1734 zło 198 / 28\n"
            "Tenże Decyk Wuyt z Zarzecza Wybierał Pogłowne Marcowe w Roku 1735: 86 / 6\n"
            "W tymże Roku 1735 Wybierał tenże pieniądze na dwa Miesiące January et February: 50 / 10\n"
            "W tymże Roku 1735 tenże Wybierał Puszkarskie pieniądze na dwa Kwartały Nowego Roku y Środopostny: 18 / 29\n"
            "[Suma:] 155 / 17\n"
            "Stanisław Kilianek Wuyt z Zarzecza Wybierał pieniądze na Prowiant Moskwie do Kocka na dwa Miesiące Junij et Julij: 70 [lub 90?] / 25\n"
            "W tymże Roku 1735 tenże Wybierał na Miesiąc Augusti: Żyto 12 1/2, Krupy 1 1/2, Pieniądze 6 / 28\n"
            "W tymże Roku 1735 tenże Wybierał pieniądze Puszkarskie pro Mensibus Julio, Aug., 7bre, 8bre, 9bre et Xbre: 19 / 11\n"
            "W tymże Roku 1735 tenże Wybierał Pogłowne Wrześniowe: 107 / 0\n"
            "[Suma:] 204 / 4"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "83",
        "pagina": "pag. 38v",
        "data_rok": "1735–1737",
        "osoby_i_podmioty": (
            "Jan Czeley (wójt z Piasku); "
            "Wojciech Jasiowicz (dziesiętnik z Piasku); "
            "Szauł Wigdorowicz"
        ),
        "kategoria": "Regestr skarbowy (Przedmieście Piasek)",
        "opis_sprawy": "Rachunek z Przedmieścia Piasek za lata 1735–1737: Jan Czeley wójt (prowiant na wrzesień–październik 1735 r., pieniądze i zboże), Wojciech Jasiowicz dziesiętnik (prowiant 1735–1736, dług Szauła Wigdorowicza 79 zł 5 gr, suma 209 zł 25 gr) oraz powtórne wybieranie Jana Czeleja w latach 1736–1737 (furaż, pogłówne marcowe i wrześniowe, puszkarskie, dług moskiewski, suma 330 zł 14 gr).",
        "kwoty_i_podatki": "209 zł 25 gr (W. Jasiowicz); 330 zł 14 gr (J. Czeley)",
        "transkrypcja": (
            "38v\n"
            "Przedmieście Piasek\n"
            "Jan Czeley Wuyt z Piasku wybierał pieniądze y prowiant na Miesiąc 7ber 1735 Roku: Żyto 8/5, Krupy 11/3 1/2, Pieniądze 23 / 5\n"
            "Tenże Czeley Wybierał na Miesiąc 8ber na Siano y Mięso pieniądze y prowiant: Żyto 8/7, Krupy 14 1/2 / 12, Owies 7, Pieniądze 16 / 0\n"
            "Na tymże Przedmieściu Wybierał Wojciech Jasiowicz Dziesiętnik w Roku 1735 na Miesiąc 9ber: 62 / 0\n"
            "Tenże Jasiowicz Wybierał na Miesiąc Xber prowiant y pieniądze na Wóły w Roku 1735: Żyto 23, Krupy 6 1/2 / 22, Pieniądze 23 / 15\n"
            "Tenże Wybierał pieniądze Puszkarskie w Roku 1736 za Kwartał Nowego Roku: 20 / 15\n"
            "Tenże ma Wybierać Składkę na dług Szaułowi Wigdorowiczowi w Roku 1736 d. 10 Januarii: 79 / 5\n"
            "Tenże Wybierał na Prowiant Moskwie na Cztery Miesiące Februa. Martio Aprili et Maio 1736: 65 / 15\n"
            "Tenże Wybierał Owies na Racye na Miesiąc Febru.: 11 / 6 [kor.]\n"
            "[Suma Jasiowicza:] 209 / 25\n"
            "Powtórnie Wybieranie Jana Czeleja Składek\n"
            "W Roku 1736 Wybierał pieniądze Moskwie na Furaż na Miesiąc Marzec: 39 / 5\n"
            "W tymże Roku 1736 tenże Wybierał Pogłowne Marcowe: 67 / 6\n"
            "W tymże Roku Wybierał pieniądze Puszkarskie na Kwartał Środopostny: 13 / 19\n"
            "W tymże Roku Wybierał pieniądze Puszkarskie na Kwartał Święto Jański: 13 / 19\n"
            "W tymże Roku Wybierał Składkę Uchwaloną na dług po Moskwie dnia 10 Augusti: 21 / 17\n"
            "W tymże Roku Wybierał Pogłowne Wrześniowe: 57 / 18\n"
            "W tymże Roku Wybierał pieniądze Puszkarskie pro Mens. Julio Augusto et 7bre: 11 / 14\n"
            "W tymże Roku Wybierał Puszkarskie pro Mensibus 8bre 9bre et Xbre: 11 / 16\n"
            "W Roku 1737 Tenże Wybierał Pieniądze Puszkarskie pro Mensibus Januario Febr. et Martio: 11 / 16\n"
            "W tymże Roku Wybierał Pogłowne Marcowe: 59 / 20\n"
            "W tymże Roku Wybierał pieniądze na Puszkarzow na Kwartał Środopostny: 10 / 16\n"
            "Tenże Wybierał pieniądze na Pana Jaruchowicza Salarium y Puszkarzow na Kwartał Św. Jański: 20 / 28\n"
            "[Suma Czeleja:] 330 / 14"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "84",
        "pagina": "pag. 39",
        "data_rok": "1737",
        "osoby_i_podmioty": "Jan Czeley (poborca); Szauł Wigdorowicz",
        "kategoria": "Regestr skarbowy (Przedmieście Piasek)",
        "opis_sprawy": "Zakończenie rachunku Jana Czeleja z Przedmieścia Piasek za 1737 r.: pogłówne wrześniowe (61 zł) oraz składka na dług Szauła Wigdorowicza (69 zł), razem 130 zł. (Strona odwrotna 39v pusta niefilmowana według Karty Informacyjnej).",
        "kwoty_i_podatki": "130 zł (61 zł + 69 zł)",
        "transkrypcja": (
            "39.\n"
            "Tenże Jan Czeley Wybierał Pogłowne Wrześniowe w Roku 1737: 61 / 0\n"
            "Tenże Wybierał na Saułowe Wigdorowiczow dług Składkę w Roku 1737: 69 / 0\n"
            "[Suma:] 130 / 0"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "85",
        "pagina": "pag. 40",
        "data_rok": "1737",
        "osoby_i_podmioty": (
            "Bartosz Rzadkowski (poborca); Pan Jaruchowicz (pisarz Trybunału Zamoyskiego); "
            "Szauł Wigdorowicz"
        ),
        "kategoria": "Regestr skarbowy (Przedmieście Zarzecze)",
        "opis_sprawy": "Rachunek Bartosza Rzadkowskiego za 1737 r.: składki puszkarskie za II kwartał (13 zł 26 gr), składka na Pana Jaruchowicza pisarza Trybunału Zamoyskiego i puszkarzy za III–IV kwartał (26 zł 3 gr), pogłówne wrześniowe (70 zł), dług Szauła Wigdorowicza (80 zł 15 gr) oraz składka puszkarska jesienna i na kamień do młyna (20 zł 28 gr), łącznie 211 zł 12 gr. (Strona odwrotna 40v pusta niefilmowana).",
        "kwoty_i_podatki": "211 zł 12 gr (13 zł 26 gr + 26 zł 3 gr + 70 zł + 80 zł 15 gr + 20 zł 28 gr)",
        "transkrypcja": (
            "40.\n"
            "W Roku 1737 Bartosz Rzadkowski Wybierał Składkę na Puszkarzow pro Mensibus April, Maio et Junio: 13 / 26\n"
            "Tenże Wybierał Składkę na Pana Jaruchowicza Pisarza Tryb: Zamoy: y na Puszkarzow pro mensib. Julio Aug: et 7bre w Roku 1737: 26 / 3\n"
            "Tenże Wybierał Pogłowne Wrześniowe 1737: 70 / 0\n"
            "Tenże Wybierał na Saula Wigdorowicza na dług jego: 80 / 15\n"
            "Tenże Wybierał Składkę na Puszkarzow pro mensibus 8bre 9bre et Xbre y na kamień do Młyna: 20 / 28\n"
            "[Suma:] 211 / 12"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "86",
        "pagina": "pag. 41",
        "data_rok": "1735–1737",
        "osoby_i_podmioty": (
            "Wojciech Jazdyk (wójt z Zarzecza); "
            "Kazimierz Łyssak (dziesiętnik z Zarzecza); "
            "Szauł Wigdorowicz"
        ),
        "kategoria": "Regestr skarbowy (Przedmieście Zarzecze)",
        "opis_sprawy": "Rachunek Wojciecha Jazdyka (wójta z Zarzecza, prowiant za IX–X 1735 r.) oraz dziesiętnika Kazimierza Łyssaka z Zarzecza za lata 1735–1737: składki na prowiant moskiewski, dług Szauła Wigdorowicza (95 zł 10 gr), siano do Kocka (53 zł 14 gr), pogłówne marcowe i wrześniowe 1736–1737, puszkarskie oraz długi po Moskwie (suma 671 zł 23 gr).",
        "kwoty_i_podatki": "36 zł 15 gr + 24 zł 10 gr (W. Jazdyk); 671 zł 23 gr (K. Łyssak)",
        "transkrypcja": (
            "41.\n"
            "Przedmieście Zarzecze\n"
            "Wojciech Jazdyk Wuyt z Zarzecza Wybierał w Roku 1735 na Miesiąc 7ber prowiant y pieniądze: Żyto 8/10, Krupy 14 1/2 / 8, Owies 3, Pieniądze 36 / 15\n"
            "Tenże Jazdyk Wybierał na Miesiąc 8ber w Roku 1735 prowiant y pieniądze na Siano: Żyto 9/4, Krupy 17 1/2 / 3, Owies 3/1, Pieniądze 24 / 10\n"
            "Na tymże Przedmieściu Wybierał Kazimierz Łyssak Dziesiętnik na Miesiąc 9ber 1735 R.: 70 / 0\n"
            "Tenże Łyssak Wybierał prowiant na Miesiąc Xber a pieniądze na dwa Miesiące na 7ber y Xber w Roku 1735: Żyto 1/9, Krupy 6 1/2 / 5, Owies 3, Pieniądze 38 / 5\n"
            "Tenże Łyssak Wybierał pieniądze Puszkarskie za półtrzecia Kwartału: 23 / 7\n"
            "Tenże miał Wybierać Składkę na dług Szaulowi Wigdorowiczowi d. 10 Janua: 1736 R. Uchwaloną: 95 / 10\n"
            "Tenże ma Wybierać Pieniądze w Roku 1736 pro Mens. Febru. Martio Maio et Aprili y Owies za Febru.: Owies 2/3/5, Pieniądze 70 / 0\n"
            "W tymże Roku 1736 tenże Łyssak ma Wybierać pieniądze na Siano Moskwie na Marzec: 53 / 14\n"
            "W tymże Roku tenże Wybierał Pogłowne Marcowe: 85 / 24\n"
            "W tymże Roku Tenże Wybierał na Puszkarzow pieniądze na Kwartał Środopostny: 18 / 2\n"
            "W tymże Roku 1736 Wybierał pieniądze na Kwartał Święto Jański Puszkarzowi: 18 / 2\n"
            "W tymże Roku 1736 Wybierać ma pieniądze na długi po Moskwie Dnia 10 Augusti: 28 / 27\n"
            "W tymże Roku 1736 Tenże Łyssak Wybierał Pogłowne Wrześniowe: 84 / 18\n"
            "Tenże Wybierał Puszkarzom pieniądze na Kwartał Świętego Michała: 15 / 21\n"
            "Tenże Wybierał pieniądze Puszkarskie pro Mensibus Januario Febr. et Martio in Anno 1737mo: 15 / 20\n"
            "Tenże Wybierał Pogłowne Marcowe w Roku 1737: 74 / 0\n"
            "[Suma:] 671 / 23"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "87",
        "pagina": "pag. 41v",
        "data_rok": "1735–1736",
        "osoby_i_podmioty": "Tomasz Młynarczyk (dziesiętnik na Górach i Podlesiu); Szauł Wigdorowicz",
        "kategoria": "Regestr skarbowy (Góry i Podlesie)",
        "opis_sprawy": "Rachunek dziesiętnika Tomasza Młynarczyka na Górach i Podlesiu za lata 1735–1736: pieniądze na siano i prowiant (XI–XII 1735), składka na dług Szauła Wigdorowicza (55 zł 15 gr — z adnotacją „Składki nie Wybierano”), prowiant na II–IV 1736 i siano do Kocka (29 zł 25 gr), pogłówne marcowe i wrześniowe 1736, puszkarskie oraz długi po Moskwie (suma 377 zł 25 gr).",
        "kwoty_i_podatki": "377 zł 25 gr (rachunek T. Młynarczyka 1735–1736)",
        "transkrypcja": (
            "41v\n"
            "Na Górach y Podlesiu po drugi raz Wybierał Tomasz Młynarczyk Dziesiętnik w Roku 1735 na Miesiąc 9ber na siano pieniędzy: 55 / 25\n"
            "Tenże Thomasz Młynarczyk Wybierał prowiant na Miesiąc Xber a pieniędzy za dwa Miesiące za 7ber y za Xber 1735 Roku: Żyto 1/7 1/2, Krupy 4/23, Owies 2/2, Pieniądze 31 / 20\n"
            "Tenże Wybierał pieniądze Puszkarskie za półtrzecia Kwartału za pułtora Kwartału w Roku 1735 a w Roku 1736 za ieden Kw.: 13 / 15\n"
            "Tenże na dług Szaulowi ma Wybierać Składki Uchwaloney d. 10 Janua. 1736 tey [Składki nie Wybierano]: 55 / 15\n"
            "W Roku 1736 Tenże Młynarczyk Wybierał pieniądze dla Moskwy pro Mensibus Februario Martio et Aprilis, Owies na Miesiąc February: Owies 2/5, Pieniądze 41 / 10\n"
            "W tymże Roku 1736 Tenże Młynarczyk Wybierał pieniądze Moskwie na Miesiąc Marzec do Kocka: 29 / 25\n"
            "W tymże Roku Tenże Młynarczyk Wybierał Pogłowne Marcowe 1736: 63 / 0\n"
            "W tymże Roku 1736 Tenże Młynarczyk Wybierał pieniądze Puszkarskie na Kwartał Środopostny: 7 / 16\n"
            "W tymże Roku 1736 Tenże Młynarczyk Wybierał pieniądze Puszkarskie na Kwartał Święto Jański: 8 / 16\n"
            "W tymże Roku 1736 Tenże Młynarczyk Wybierał pieniądze na długi Dnia 10 Augusti po Moskwie: 16 / 9\n"
            "W Roku 1736 Tenże wybierał Pogłowne Wrześniowe: 52 / 24\n"
            "[Suma:] 377 / 25"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "88",
        "pagina": "pag. 42",
        "data_rok": "1736–1737",
        "osoby_i_podmioty": (
            "Tomasz Młynarczyk (poborca); "
            "Pan Jaruchowicz (pisarz Trybunału Zamoyskiego); Szauł Wigdorowicz"
        ),
        "kategoria": "Regestr skarbowy (Góry i Podlesie)",
        "opis_sprawy": "Kontynuacja rachunku Tomasza Młynarczyka z Gór i Podlesia za lata 1736–1737: kwartały puszkarskie (10 zł 12 gr, 10 zł 17 gr, 9 zł 27 gr), pogłówne marcowe i wrześniowe 1737 (59 zł 10 gr i 53 zł 20 gr), salarium dla Pana Jaruchowicza pisarza Trybunału Zamoyskiego (19 zł 3 gr), składka na dług Szauła Wigdorowicza (50 zł 25 gr) oraz puszkarskie za X–XII 1737 i na kamień pożyczony do młyna (19 zł 3 gr), razem 232 zł 27 gr.",
        "kwoty_i_podatki": "232 zł 27 gr (rachunek T. Młynarczyka 1736–1737)",
        "transkrypcja": (
            "42.\n"
            "W Roku 1736 Tenże Młynarczyk Wybierał pieniądze na Kwartał Św. Michała Puszkarzom: 10 / 12\n"
            "W Roku 1737mym Tenże Młynarczyk Wybierał pieniądze Puszkarzom pro Mensibus Januario Febr. et Martio: 10 / 17\n"
            "W Roku 1737 Tenże Młynarczyk Wybierał Pogłowne Marcowe: 59 / 10\n"
            "W Roku 1737 Tenże Młynarczyk Wybierał pieniądze Puszkarskie pro Mensibus Aprili Maio et Junio: 9 / 27\n"
            "W tymże Roku Tenże Młynarczyk Wybierał Pieniądze na Salarium Panu Jaruchowiczowi Pisarzowi Tryb. Zamoyskiego Puszkarzow pro Mensibus Junio Aug. et 7bre: 19 / 3\n"
            "W Roku 1737 Tenże Wybierał Pogłowne Wrześniowe: 53 / 20\n"
            "W tymże Roku Tenże Wybierał Składkę na dług Saula Wigdorowicza: 50 / 25\n"
            "W Roku 1737 Tenże Młynarczyk Wybierał pieniądze Puszkarskie pro Mensibus 8bre 9bre et Xbre y na Kamień pożyczanych zło: 15: 19 / 3\n"
            "[Suma:] 232 / 27"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "89",
        "pagina": "pag. 42v",
        "data_rok": "1737–1738",
        "osoby_i_podmioty": (
            "Mikołaj Grzymek (szafarz); Grzegorz Pilaszkiewicz (szafarz); "
            "Jan Czeley (poborca z Piasku); Bartosz Rzadkowski (poborca z Zarzecza); "
            "Maciej Wilczek (poborca z Gór i Podlesia)"
        ),
        "kategoria": "Regestr skarbowy (Gwardycerowie i Puszkarze)",
        "opis_sprawy": "Uchwała składki na gwardycerów (7 miesięcy zimowych 1737 r.) i na dwa kwartały puszkarskie od Nowego Roku 1738: Miasto i Około Miasta (Mikołaj Grzymek i Grzegorz Pilaszkiewicz — 35 zł 10 gr), Przedmieście Piasek (Jan Czeley — 69 zł 5 gr), Zarzecze (Bartosz Rzadkowski — 79 zł 15 gr) oraz Góry i Podlesie (Maciej Wilczek — 52 zł 5 gr). Summa: 236 zł 5 gr (zbilansowana w 100%).",
        "kwoty_i_podatki": "Summa: 236 zł 5 gr (bilans kontrolny 100% zgodny)",
        "transkrypcja": (
            "42v\n"
            "Uchwała Składki na Gwardycerow na Siedem Miesięcy Zimowych w Roku 1737 y na dwa Kwartały Puszkarskie poczynając się Od Nowego Roku 1738\n"
            "Na Mieście y Około Miasta Wybierali Szafarze Mikołay Grzymek z Grzegorzem Pilaszkiewiczem: 35 / 10\n"
            "Na Przedmieściu Piasku Wybierał Jan Czeley: 69 / 5\n"
            "Na Zarzeczu Wybierał Bartosz Rzadkowski: 79 / 15\n"
            "Na Górach y Podlesiu Wybierał Maciey Wilczek: 52 / 5\n"
            "Summa: 236 / 5"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "90",
        "pagina": "pag. 43",
        "data_rok": "1738",
        "osoby_i_podmioty": (
            "Mikołaj Biegay (szafarz); Grzegorz Pilaszkiewicz (szafarz); "
            "Wojciech Wilczyński (szafarz)"
        ),
        "kategoria": "Regestr skarbowy (Miasto i Około Miasta)",
        "opis_sprawy": "Uchwała składek i pogłównego po elekcji 10 stycznia 1738 r. dla Miasta i Około Miasta: poborcy Mikołaj Biegay, Grzegorz Pilaszkiewicz i Wojciech Wilczyński (sympla 7: 124 zł 19 gr, pogłówne marcowe 117 zł 10 gr, sympla 3 z 28 V: 53 zł 21 gr, pogłówne wrześniowe 129 zł, nowa sympla 6 po 110 zł/9: 185 zł). Suma 609 zł 20 gr (bilans 100% zgodny). (Strona odwrotna 43v pusta niefilmowana).",
        "kwoty_i_podatki": "Summa (Miasto 1738): 609 zł 20 gr (bilans kontrolny 100% zgodny)",
        "transkrypcja": (
            "43.\n"
            "Uchwała Składek y Pogłownego po Elekcyey w Roku 1738 Dnia 10 Januarii\n"
            "Miasto y Około Miasta\n"
            "Wybierali Szafarze Sławetni Mikołay Biegay z Grzegorzem Pilaszkiewiczem na Sympel Siedm: 124 / 19\n"
            "Ciż Szafarze Wybierali Pogłowne Marcowe w Roku 1738: 117 / 10\n"
            "Ciż Wybierali Składkę na Sympel trzy d. 28 Maia: 53 / 21\n"
            "Tenże Mikołay Biegay Wybierał z Wojciechem Wilczyńskim [pogłówne wrześniowe]: 129 / 0\n"
            "Ciż Szafarze Wybierali Składkę powtórnie postanowioną Symplę na Sympel sześć a Sympla wynosi zł 10 gr 9: 185 / 0\n"
            "Summa: 609 / 20"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "91",
        "pagina": "pag. 44",
        "data_rok": "1738",
        "osoby_i_podmioty": "Matyasz Taraszkiewicz (poborca z Piasku)",
        "kategoria": "Regestr skarbowy (Przedmieście Piasek)",
        "opis_sprawy": "Rachunek Matyasza Taraszkiewicza dla Przedmieścia Piasek za 1738 r.: sympla 7 (134 zł 26 gr), pogłówne marcowe (55 zł 10 gr), sympla 3 (56 zł 9 gr), pogłówne wrześniowe (64 zł 20 gr) oraz nowo uchwalona sympla 6 (171 zł 18 gr). Summa: 482 zł 23 gr (bilans 100% zgodny). (Strona odwrotna 44v pusta niefilmowana).",
        "kwoty_i_podatki": "Summa (Piasek 1738): 482 zł 23 gr (bilans kontrolny 100% zgodny)",
        "transkrypcja": (
            "44.\n"
            "Przedmieście Piasek\n"
            "Na tymże Przedmieściu Wybierał Matyasz Taraszkiewicz na Sympel Siedm: 134 / 26\n"
            "Tenże Wybierał Pogłowne Marcowe w Roku 1738: 55 / 10\n"
            "Tenże Wybierał Składkę na Sympel Trzy: 56 / 9\n"
            "Tenże Wybierał Pogłowne Wrześniowe w Roku 1738: 64 / 20\n"
            "Tenże Wybierał Nowo Uchwaloną Składkę na Sympel 6: 171 / 18\n"
            "Summa: 482 / 23"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "92",
        "pagina": "pag. 45",
        "data_rok": "1738",
        "osoby_i_podmioty": "Bartosz Rzadkowski (poborca z Zarzecza)",
        "kategoria": "Regestr skarbowy (Przedmieście Zarzecze)",
        "opis_sprawy": "Rachunek Bartosza Rzadkowskiego dla Przedmieścia Zarzecze za 1738 r.: sympla 7 (120 zł 12 gr), pogłówne marcowe (88 zł 20 gr), sympla 3 (51 zł 18 gr), pogłówne wrześniowe (73 zł) oraz sympla 6 (175 zł 12 gr). Suma wpisana: 489 zł 2 gr (suma przeliczona pozycji wynosi 509 zł 2 gr — różnica 20 zł). (Strona odwrotna 45v pusta niefilmowana).",
        "kwoty_i_podatki": "Suma wpisana (Zarzecze 1738): 489 zł 2 gr (bilans pozycji: 509 zł 2 gr)",
        "transkrypcja": (
            "45.\n"
            "Przedmieście Zarzecze\n"
            "Na tym Przedmieściu Wybierał Bartosz Rzadkowski na Sympel Siedm: 120 / 12\n"
            "Tenże Wybierał Pogłowne Marcowe w Roku 1738: 88 / 20\n"
            "Tenże Wybierał Składkę na Sympel Trzy: 51 / 18\n"
            "Tenże Wybierał Pogłowne Wrześniowe w Roku 1738: 73 / 0\n"
            "Tenże Wybierał Składkę na Nową Symplę na Sympel Sześć: 175 / 12\n"
            "[Suma wpisana:] 489 / 2"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "93",
        "pagina": "pag. 46",
        "data_rok": "1738",
        "osoby_i_podmioty": "Matyasz Wilczek (poborca z Gór i Podlesia)",
        "kategoria": "Regestr skarbowy (Góry i Podlesie)",
        "opis_sprawy": "Rachunek Matyasza Wilczka dla Przedmieścia Góry i Podlesie za 1738 r.: sympla 7 (87 zł 29 gr), pogłówne marcowe (61 zł 10 gr), sympla 3 (37 zł 22 gr), pogłówne wrześniowe (66 zł) oraz nowo uchwalona sympla 6 (129 zł 24 gr). Summa: 382 zł 25 gr (bilans 100% zgodny).",
        "kwoty_i_podatki": "Summa (Góry i Podlesie 1738): 382 zł 25 gr (bilans kontrolny 100% zgodny)",
        "transkrypcja": (
            "46.\n"
            "Przedmieście Góry y Podlesie\n"
            "Na tym Przedmieściu Wybierał Matyasz Wilczek Składkę na Sympel Siedm: 87 / 29\n"
            "Tenże Wybierał Pogłowne Marcowe w Roku 1738: 61 / 10\n"
            "Tenże Wybierał na Sympel Trzy: 37 / 22\n"
            "Tenże Wybierał Pogłowne Wrześniowe 1738 R.: 66 / 0\n"
            "Tenże Wybierał Nowo Uchwaloną na Sympel Sześć: 129 / 24\n"
            "Summa: 382 / 25"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "94",
        "pagina": "pag. 46v",
        "data_rok": "1738–1741",
        "osoby_i_podmioty": "Stanisław Sidacz (poborca); Antoni Petrykowski (poborca)",
        "kategoria": "Regestr skarbowy (Miasto i Około Miasta)",
        "opis_sprawy": "Regestr uchwał składkowych i pogłównego dla Miasta i Około Miasta uchwalonych 31 grudnia 1738 r. na lata 1739–1741: symple 4 (po 95 zł 6 gr) i 3 (71 zł 12 gr), pogłówne marcowe i wrześniowe (131 zł, 132 zł 10 gr, 105 zł 2 gr, 139 zł 10 gr, 123 zł), pieniądze na podwody po sól białą (6 zł) oraz pogłówne wrześniowe 1741 r. wybierane przez Stanisława Sidacza i Antoniego Petrykowskiego (106 zł 20 gr).",
        "kwoty_i_podatki": "1101 zł 22 gr (łączna suma 11 pozycji z lat 1739–1741)",
        "transkrypcja": (
            "46v\n"
            "Regestr Uchwał Składkowych y Pogłownego Dnia Ostatniego Grudnia w Roku 1738 po Elekcyey Uchwalonych\n"
            "Miasto y Około Miasta\n"
            "Szafarze Mieyscy Wybierali Składkę na Sympel 4 d. 10 Januarii 1739 A[nn]o Uchwaloną w Mieście y Około Miasta: 95 / 6\n"
            "Ciż Szafarze Wybierali Pogłowne Marcowe w Roku 1739tym: 131 / 0\n"
            "Ciż Szafarze Wybierali Składkę na Sympel 3 d. 10 Aprilis 1739 A[nn]o Uchwaloney: 71 / 12\n"
            "Ciż Szafarze Wybierali Pogłowne Wrześniowe w Roku 1739tym: 132 / 10\n"
            "Ciż Szafarze Wybierali Składkę na Sympel 4 d. 16 9bris 1739 A[nn]o Uchwaloney: 95 / 6\n"
            "Ciż Szafarze Wybierali Pogłowne Marcowe w Roku 1740: 105 / 2\n"
            "Ciż Szafarze Wybierali Pogłowne Wrześniowe w Roku 1740: 139 / 10\n"
            "Ciż Szafarze Wybierali Składkę na Sympel 4 Uchwaloną Dnia 2giego 9bris 1740 Roku: 95 / 6\n"
            "Ciż Szafarze Wybierali Pogłowne Marcowe w Roku 1741: 123 / 0\n"
            "Ciż Szafarze Wybierali pieniądze na podwody po sól białą: 6 / 0\n"
            "Ciż Szafarze Wybierali Składkę na Sympel 4 Uchwaloną d. 13 Czerwca w Roku 1741: 95 / 6\n"
            "W Roku 1741 Wybierali Pogłowne Wrześniowe w Mieście y Około Miasta Stanisław Sidacz y Antoni Petrykowski: 106 / 20"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "95",
        "pagina": "pag. 47",
        "data_rok": "1739–1740",
        "osoby_i_podmioty": (
            "Maciej Taraszkiewicz (wójt z Piasku); "
            "Maciej Łapka (wójt z Piasku); Zdyb (poborca z Piasku)"
        ),
        "kategoria": "Regestr skarbowy (Przedmieście Piasek)",
        "opis_sprawy": "Rachunek wójtów Przedmieścia Piasek za lata 1739–1740: Maciej Taraszkiewicz (sympla 4 z 10 I 1739 — 96 zł 24 gr, pogłówne marcowe 64 zł 20 gr), Maciej Łapka (sympla 3 — 72 zł 18 gr, pogłówne wrześniowe — 68 zł 20 gr, sympla 4 — 96 zł 24 gr, marcowe 1740 — 60 zł 26 gr) oraz Zdyb (pogłówne wrześniowe 1740 — 63 zł).",
        "kwoty_i_podatki": "523 zł 12 gr (suma 7 pozycji 1739–1740 na Piasku)",
        "transkrypcja": (
            "47.\n"
            "Przedmieście Piasek\n"
            "Maciey Taraszkiewicz Woyt Wybierał Składkę na Sympel 4 d. 10 Januarii 1739 A[nn]o Uchwaloney: 96 / 24\n"
            "Tenże Taraszkiewicz Wybierał Pogłowne Marcowe w Roku 1739tym: 64 / 20\n"
            "Na tymże Przedmieściu Piasku Wybierał Maciey Łapka Woyt d. 10 Aprilis 1739 A[nn]o Składki Uchwaloney na Sympel 3: 72 / 18\n"
            "Tenże Łapka Wybierał Pogłowne Wrześniowe w Roku 1739tym: 68 / 20\n"
            "Tenże Łapka Wybierał Składkę na Sympel 4 d. 16 9bris 1739 A[nn]o: 96 / 24\n"
            "Tenże Łapka Wybierał Pogłowne Marcowe w Roku 1740: 60 / 26\n"
            "Tenże Zdyb Wybierał Pogłowne Wrześniowe w Roku 1740: 63 / 0"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "96",
        "pagina": "pag. 47v",
        "data_rok": "1739–1740",
        "osoby_i_podmioty": "Bartłomiej Rzadkowski (poborca z Zarzecza)",
        "kategoria": "Regestr skarbowy (Przedmieście Zarzecze)",
        "opis_sprawy": "Rachunek Bartłomieja Rzadkowskiego z Przedmieścia Zarzecze za lata 1739–1740: symple 4 (po 117 zł 22 gr) i 3 (88 zł 9 gr) oraz pogłówne marcowe i wrześniowe (69 zł, 75 zł 20 gr, 57 zł 15 gr, 80 zł 10 gr).",
        "kwoty_i_podatki": "606 zł 8 gr (suma 7 pozycji 1739–1740 na Zarzeczu)",
        "transkrypcja": (
            "47v\n"
            "Przedmieście Zarzecze\n"
            "Na tymże Przedmieściu Bartłomiey Rzadkowski Wybierał Składkę na Sympel 4 Uchwaloną d. 10 Januarii 1739 A[nn]o: 117 / 22\n"
            "Tenże Rzadkowski Wybierał Pogłowne Marcowe w Roku 1739tym: 69 / 0\n"
            "Tenże Rzadkowski Wybierał Składkę na Sympel 3 Uchwaloną d. 10 Aprilis 1739 A[nn]o: 88 / 9\n"
            "Tenże Rzadkowski Wybierał Pogłowne Wrześniowe w Roku 1739tym: 75 / 20\n"
            "Tenże Rzadkowski Wybierał Składkę na Sympel 4 Uchwaloną d. 16 9bris 1739 A[nn]o: 117 / 22\n"
            "Tenże Rzadkowski Wybierał Pogłowne Marcowe w Roku 1740: 57 / 15\n"
            "Tenże Rzadkowski Wybierał Pogłowne Wrześniowe w Rok 1740: 80 / 10"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "97",
        "pagina": "pag. 48",
        "data_rok": "1739–1740",
        "osoby_i_podmioty": "Maciej Wilczek (wójt z Gór i Podlesia); Bartłomiej Zdyb (wójt z Gór i Podlesia)",
        "kategoria": "Regestr skarbowy (Góry i Podlesie)",
        "opis_sprawy": "Rachunek wójtów Przedmieścia Góry i Podlesie za lata 1739–1740: Maciej Wilczek (sympla 4 — 86 zł 8 gr, pogłówne marcowe 60 zł) oraz Bartłomiej Zdyb (sympla 3 — 64 zł 21 gr, pogłówne wrześniowe 58 zł, sympla 4 — 86 zł 8 gr, marcowe 1740 — 56 zł, wrześniowe 1740 — 63 zł).",
        "kwoty_i_podatki": "474 zł 7 gr (suma 7 pozycji 1739–1740 na Górach i Podlesiu)",
        "transkrypcja": (
            "48.\n"
            "Przedmieście Góry y Podlesie\n"
            "Na tymże Przedmieściu Maciey Wuyt Wilczek Wybierał Składkę na Sympel 4 Uchwaloną d. 18 Januarii 1739 A[nn]o: 86 / 8\n"
            "Tenże Wilczek Wybierał Pogłowne Marcowe w Roku 1739tym: 60 / 0\n"
            "Na tymże Przedmieściu Bartłomiey Zdyb Wybierał Składkę na Sympel 3 Uchwaloną d. 10 9bris w Roku 1739tym: 64 / 21\n"
            "Tenże Zdyb Woyt Wybierał Pogłowne Wrześniowe w Roku 1739tym: 58 / 0\n"
            "Tenże Zdyb Woyt Wybierał Składkę na Sympel 4 Uchwaloną d. 16 9bris 1739 A[nn]o: 86 / 8\n"
            "Tenże Zdyb Wybierał Pogłowne Marcowe w Roku 1740: 56 / 0\n"
            "Tenże Zdyb Wybierał Pogłowne Wrześniowe w Roku 1740: 63 / 0"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "98",
        "pagina": "pag. 48v",
        "data_rok": "1740–1741",
        "osoby_i_podmioty": (
            "Mikołaj Nowaczek (poborca z Piasku); "
            "Andrzej Rymarczyk (poborca z Zarzecza)"
        ),
        "kategoria": "Regestr skarbowy (Piasek i Zarzecze)",
        "opis_sprawy": "Rachunki skarbowe z lat 1740–1741: 1) Przedmieście Piasek — Mikołaj Nowaczek (symple 4 po 96 zł 24 gr, marcowe 74 zł 25 gr, podwody po sól białą 20 zł 24 gr, wrześniowe 53 zł 24 gr); 2) Przedmieście Zarzecze — Andrzej Rymarczyk (symple 4 po 117 zł 22 gr, marcowe 70 zł, podwody po sól białą 18 zł 26 gr, wrześniowe 55 zł 2 gr).",
        "kwoty_i_podatki": "Piasek (M. Nowaczek): 342 zł 7 gr; Zarzecze (A. Rymarczyk): 379 zł 12 gr",
        "transkrypcja": (
            "48v\n"
            "Na Przedmieściu Piasek Wybierał Składkę Mikołay Nowaczek Uchwaloną na Sympel 4 d. 2 9bris 1740: 96 / 24\n"
            "Tenże Nowaczek Wybierał Pogłowne Marcowe w Roku 1741: 74 / 25\n"
            "Tenże Nowaczek Wybierał pieniądze na podwody po sól białą: 20 / 24\n"
            "Tenże Nowaczek Wybierał Składkę na Sympel 4 Uchwaloną d. 13 Czerwca 1741: 96 / 24\n"
            "Tenże Nowaczek Wybierał Pogłowne Wrześniowe w Roku 1741: 53 / 24\n"
            "Na Przedmieściu Zarzeczu Andrzej Rymarczyk Wybierał Składkę na Sympel 4 Uchwaloną d. 2 9bris 1740: 117 / 22\n"
            "Tenże Rymarczyk Wybierał Pogłowne Marcowe w Roku 1741: 70 / 0\n"
            "Tenże Wybierał pieniądze na podwody po sól białą: 18 / 26\n"
            "Tenże Wybierał Składkę na Sympel 4 Uchwaloną d. 13 Czerwca 1741: 117 / 22\n"
            "Tenże Rymarczyk Wybierał Pogłowne Wrześniowe w Roku 1741: 55 / 2"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "99",
        "pagina": "pag. 49",
        "data_rok": "1740–1741",
        "osoby_i_podmioty": "Jakub Troyczak (poborca z Gór i Podlesia)",
        "kategoria": "Regestr skarbowy (Góry i Podlesie)",
        "opis_sprawy": "Rachunek Jakuba Troyczaka dla Przedmieścia Góry i Podlesie z lat 1740–1741: symple 4 (po 86 zł 8 gr), pogłówne marcowe 1741 (67 zł 10 gr), składka na podwody po sól białą (19 zł 4 gr) oraz pogłówne wrześniowe 1741 (56 zł 25 gr).",
        "kwoty_i_podatki": "315 zł 25 gr (suma 5 pozycji 1740–1741 na Górach i Podlesiu)",
        "transkrypcja": (
            "49.\n"
            "Na Przedmieściu Górach y Podlesiu Wybierał Składkę na Sympel 4 Jakub Troyczak Uchwaloną d. 2 9bris 1740: 86 / 8\n"
            "Tenże Troyczak Wybierał Pogłowne Marcowe w Roku 1741: 67 / 10\n"
            "Tenże Troyczak Wybierał pieniądze na podwody po sól białą: 19 / 4\n"
            "Tenże Troyczak Wybierał Składkę na Sympel 4 Uchwaloną d. 13 Czerwca 1741: 86 / 8\n"
            "Tenże Troyczak Wybierał Pogłowne Wrześniowe w Roku 1741: 56 / 25"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "100",
        "pagina": "pag. 49v",
        "data_rok": "1742–1744",
        "osoby_i_podmioty": (
            "Antoni Petrykowski (poborca); "
            "Michał Sołoniak (poborca); Adam Sołoniak (rezydent); "
            "Jan Fiszer [Jan Fisier] (poborca); "
            "Maciej Łaszkowicz [Maciey Łaszkowic] (poborca)"
        ),
        "kategoria": "Regestr skarbowy (Miasto i Około Miasta)",
        "opis_sprawy": "Regestr składek uchwalonych i pogłównego w Mieście i Około Miasta z lat 1742–1744: poborcy Antoni Petrykowski, Michał Sołoniak (za rezydencji Adama Sołoniaka), Jan Fisier oraz Maciej Łaszkowic — pojedyncze symple po 23 zł 24 gr, potrójne po 71 zł 12 gr / 69 zł 27 gr, poczwórne po 95 zł 6 gr / 95 zł 2 gr oraz pogłówne marcowe i wrześniowe (108–114 zł).",
        "kwoty_i_podatki": "1163 zł 20 gr (suma 14 pozycji 1742–1744 w Mieście)",
        "transkrypcja": (
            "49v\n"
            "Regestr Składek Uchwalonych y Pogłownego w Roku 1742\n"
            "Miasto y Około Miasta\n"
            "Szafarze Wybierali Składkę na Symplę 1 d. 2 Januarii: 23 / 24\n"
            "Ciż Szafarze Wybierali Składkę na Sympel 3 d. 4 Februarii: 71 / 12\n"
            "W tymże Roku 1742 Antoni Petrykowski Wybierał Pogłowne Marcowe: 109 / 15\n"
            "Wybierał Składkę na Sympel 4 Michał Sołoniak za Rezydencyi Sław: Adama Sołoniaka d. 26 Marca: 95 / 6\n"
            "Item Szafarze Wybierali Składkę na Symplę 1 d. 18 Czerwca w Roku 1742: 23 / 24\n"
            "Ciż Szafarze Wybierali Pogłowne Wrześniowe 1742: 113 / 17\n"
            "Ciż Szafarze Wybierali Składkę na Sympel 3 d. 24 8bris: 69 / 27\n"
            "W Roku 1743 d. 23 Januarii Ciż Szafarze Wybierali Składkę na Symplę 1: 23 / 24\n"
            "W tymże Roku 1743 Jan Fissier wybierał Pogłowne Marcowe: 109 / 12\n"
            "Item Szafarze Wybierali Pogłowne Wrześniowe 1743: 108 / 13\n"
            "Ciż Szafarze Wybierali Składkę na Sympel 4 d. 29 Października 1743 Roku: 95 / 6\n"
            "W Roku 1744 d. 15 Stycznia Wybierali Antoni Petrykowski y Maciey Łaszkowic Składkę na Sympel 4: 95 / 2\n"
            "W Roku 1744 Wybierali Szafarze Pogłowne Marcowe: 124 / 14"
        ),
        "link_swa": LINK_SWA,
    },
]

combined = part3 + records_part4
with open("/home/ubuntu/workspace/Gen/main_data_j30_part4.json", "w", encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(combined)} rekordów (#1-#100) do main_data_j30_part4.json")
