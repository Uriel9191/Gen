import json

with open('main_data_j22_part5.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989946"

part6_records = [
    {
        "nr_skanu": 126,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 84v (k. 164)",
        "data_rok": "1793",
        "data_szczegolowa": "1793-06-14",
        "kategoria": "Wykaz długów i zestawienie zbiorcze",
        "osoby_i_podmioty": [
            "Franciszek Franowski",
            "Sebastian Szubartowski",
            "Jan Frankiewicz"
        ],
        "kwoty_podatki": "Extrait z długów: 7985 złp 7 gr (7381 złp 16 gr 2 + 604 złp); sprzęty 102 złp 28 gr",
        "opis_pozycji": "Extrait z długów i zestawienie zbiorcze majątku (domostwo 4050, winiarnia 405, niwki, ogród ze stodołą, gotówka, kocioł, rzeczy Frankiewiczowskie) na łączną sumę 7985 złp 7 gr z adnotacją o dekrecie z 14 VI 1793 r.",
        "transkrypcja": (
            "164. fol. 84v. Extrait z Długów.\n"
            "1mo. Na Domostwie — 4050 (3982 gr 6 + 67).\n"
            "2do. Winiarnia — 405.\n"
            "3tio. Niwka Słomkowska — 500.\n"
            "4to. Niwka Bańkowska — 243.\n"
            "5to. Niwka Wolakowska — 540 (440 + 100).\n"
            "6to. Niwka Madejska — 370 (262 + 108).\n"
            "7mo. Niwka Marszałkowska — 733 (539 + 194).\n"
            "8vo. Ogród Suliczyński z Stodołą — 415 (220 + 32).\n"
            "9no. Gotowych Pieniędzy — 293 gr 14 (261 + 32).\n"
            "10. Kocioł — 152 gr 25.\n"
            "11. Rzeczy Frankiewiczowskie — 282 gr 20 (180 + 102 gr 20).\n"
            "Summa — 7985 złp 7 gr (7381 złp 16 gr 2 + 604).\n"
            "Dopisek pionowy: Dekret odpisany dnia 14 Junii J. Franowski Oeconom.\n"
            "Dopisek w lewym dolnym rogu: sprzęty 12, kufer 12, ... 36, obrączka 12, zameczek 1, flaszki/torby 29 gr 28 — razem 102 złp 28 gr."
        ),
        "uwagi": "Odwrocie karty z podziałem sched (#125).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 127,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 85r",
        "data_rok": "1771",
        "data_szczegolowa": "1771-07",
        "kategoria": "Akta sądowe / Obdukcja i przekazanie chałupy",
        "osoby_i_podmioty": [
            "Józef Paszkiewicz",
            "Maciej Rycyk",
            "Jakób Gąska",
            "Franciszka Zającowa",
            "Łukasz Zdybiel",
            "Teresa z Młynarczyków Zdybielowa",
            "Sebastian Szubartowski",
            "J. Śliwiński"
        ],
        "kwoty_podatki": "36 złp na pogrzeb i suplementowanie Franciszki Zającowej",
        "opis_pozycji": "Ekstrakt z protokołu miejskiego z lipca 1771 r.: obdukcja spustoszałej chałupy na podwalu blisko kierkutu starego po zmarłej Franciszce Zającowej i przekazanie jej Łukaszowi i Teresie z Młynarczyków Zdybielom za 36 złp.",
        "transkrypcja": (
            "fol. 85r.\n"
            "Actum in Officio et coram Actis ... Crasniciensibus Feria ... post Pentecosten Proxima Anno Domini Millesimo Septingentesimo Septuagesimo Primo Die ... Julii.\n"
            "Przed Urzędem y Aktami ninieyszemi... stanąwszy... Józef Paszkiewicz na ten czas Prezydent Kraśnicki y Maciej Rycyk z Jakóbem Gąską Ławnicy Przysięgli Kraśniccy zeznali, iż oni dnia dzisiejszego... do bliznicy śmierci Franciszki Zającowey Wdowy y... Chałupki z kawałkiem gruntu na podwalu blisko kierkutu starego zostałą... spustoszała chałupa... spadły na pożywienie swoie przy prezencyi tych Panów wyrażonych ten grunt y Chałupinę... przedała Uczciwym Łukaszowi y Teresie z Młynarczyków Małżonkom Mieszczanom Kraśnickim... za Summę Złotych Polskich Trzydzieści Sześć... z których pieniędzy... pochowanie ciała... przy Opatrzności Łukasza Zdybiela...\n"
            "Józef Paszkiewicz na ten czas Prezydent, Maciej Rycyk y Jakób Gąska Ławnicy.\n"
            "Sebestyan Szubartowski Wóyt MK, Józef Paszkiewicz Prezydent †.\n"
            "Z Protokołu Aktów Mieyskich Pospolitych wypisał y wydał J. Śliwiński mpp."
        ),
        "uwagi": "Wklejka dokumentu z 1771 r. (wcześniejszego niż akta spadkowe z lat 1792–1807).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 128,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 85v (k. 166)",
        "data_rok": "1771",
        "data_szczegolowa": "1771",
        "kategoria": "Akta sądowe / Kwitacja pogrzebowa",
        "osoby_i_podmioty": [
            "Łukasz Zdybiel",
            "Teresa z Młynarczyków Zdybielowa",
            "Franciszka Zającowa",
            "Sebastian Szubartowski",
            "Józef Paszkiewicz",
            "Piotr Potokiewicz",
            "Sebastian Sienkiewicz",
            "Maciej Rycyk",
            "Jakób Gąska",
            "Wojciech Latosiewicz",
            "J. Śliwiński"
        ],
        "kwoty_podatki": "Ekspensa pogrzebowa 36 złp (m.in. do cechu kuśnierskiego 7 złp 15 gr, pisarzowi 27 gr)",
        "opis_pozycji": "Kontynuacja aktu z 1771 r.: przedłożenie przez Łukasza i Teresę Zdybielów rejestru kosztów pogrzebu Franciszki Zającowej (36 złp) i urzędowe pokwitowanie przez sąd wójtowsko-radziecki.",
        "transkrypcja": (
            "166. fol. 85v.\n"
            "Actum in Officio et coram Actis Compositis Civitatis Crasniciensis Feria Sabbathi post Dominicam ... Anno Domini Millesimo Septingentesimo Septuagesimo Primo.\n"
            "Przed Urzędem y Aktami ninieyszemi osobiście stanąwszy Uczciwy Łukasz Zdybiel y Teresa z Młynarczyków Małżonka swoia żony stosując się do zakupieństwa swego... od Franciszki Zającowey za Summę złp 36... przedłożyli Regestr expensy tey summy wydaney na pogrzeb... do Cechu Kuśnierskiego złp 7 gr 15, za trunek dla ubogich na pogrzebie złp 2 gr 4, jałmużny szpitalnym gr 6, pisarzowi od pisania regestru gr 27, na mszę świętą...\n"
            "Urząd Kraśnicki w Summie złp 36 kwituje w osobach Sławetnych Sebestyana Szubartowskiego Wóyta Miasta Kraśnika, Józefa Paszkiewicza Prezydenta, Piotra Potokiewicza, Sebestyana Sienkiewicza Burmistrzów, Macieja Rycyka, Jakóba Gąski, Wojciecha Latosiewicza Ławników Przysięgłych Kraśnickich.\n"
            "Sebestyan Szubartowski Wóyt MK, Józef Paszkiewicz Prezydent †.\n"
            "Z Protokołu Aktów Mieyskich Pospolitych wypisał y wydał J. Śliwiński Pisarz Mieyski mpp."
        ),
        "uwagi": "Pełny skład sądu miejskiego Kraśnika z 1771 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 129,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 86v (k. 168)",
        "data_rok": "1771",
        "data_szczegolowa": "1771",
        "kategoria": "Adnotacja kancelaryjna",
        "osoby_i_podmioty": [
            "Łukasz Zdybiel",
            "Teresa z Młynarczyków Zdybielowa"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Grzbietowa notatka kancelaryjna na dokumencie z 1771 r. dotycząca zakupieństwa chałupki na Podwalu przez Łukasza i Teresę z Młynarczyków Zdybielów.",
        "transkrypcja": (
            "168. fol. 86v.\n"
            "Zakupieństwo Chałupki na Podwalu przez Uczciwego Łukasza y Teresę z Młynarczyków Zdybielów Mieszczan Kraśnickich Małżonków w roku 1771..."
        ),
        "uwagi": "Zewnętrzna strona złożonego ekstraktu z 1771 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 130,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 87r (k. 169)",
        "data_rok": "1790",
        "data_szczegolowa": "1790-04-15",
        "kategoria": "Kontrakt kupna-sprzedaży",
        "osoby_i_podmioty": [
            "Grzegorz Żyb",
            "Katarzyna Żybowa [Małgorzata Kadeńska?]",
            "Agnieszka Wilkowa",
            "Błażej Chruścielewski",
            "Walenty Pielaszkiewicz",
            "Jakób Gąska",
            "Stanisław Sadowski",
            "Marcin Wilczyński",
            "Paweł Pielaszkiewicz",
            "Grzegorz Latusiewicz",
            "Kasper Kotłan",
            "Jan Marczyński",
            "Wojciech Lubliński"
        ],
        "kwoty_podatki": "Cena chałupki z zapłóciem 210 złp; opłata zapisu i intromisji 6 złp 20 gr",
        "opis_pozycji": "Akt sprzedaży chałupki z zapłóciem na przedmieściu Podlesiu z 15 kwietnia 1790 r. przez Grzegorza i Katarzynę Żybów na rzecz Agnieszki Wilkowej wdowy za 210 złp, wraz z intromisją przez woźnego Wojciecha Lublińskiego.",
        "transkrypcja": (
            "169. fol. 87r.\n"
            "Działo się w Urzędzie Mieyskim Kraśnickim Dnia 15 Miesiąca Kwietnia Roku Pańskiego Tysiąc Siedmset Dziewięćdziesiątego.\n"
            "Przed Urzędem y Aktami ninieyszemi osobą swoią przytomni Grzegorz y Katarzyna Żybowie Przedmieszczanie Kraśniccy z Podlesia, zdrowi na ciele y umyśle... chałupkę z zapłóciem na Przedmieściu Podlesiu leżącą... Agnieszce Wilkowey wdowie będącey y sukcesorom jey, za summę umówioną Złotych Dwieście Dziesięć (złp 210) sprzedali, dali, darowali... dopuszczaiąc do spokoyney possessyi y intromissyi... Na którey zacnie obecni Mężowie byli: Błażey Chruścielewski Wóyt, Walenty Pielaszkiewicz na tedy Prezydent, Jakób Gąska, Stanisław Sadowski, Marcin Wilczyński Prezydent, Paweł Pielaszkiewicz, Grzegorz Latusiewicz, Kasper Kotłan, Jan Marczyński Ławnicy; którzy podług prawa Maydeburskiego przez Opatrznego Wojciecha Lublińskiego Woźnego Mieyskiego po trzykroć obwoławszy w urzędową possessyą oddali.\n"
            "Podpisy krzyżykami: Grzegorz Żyb †, Małgorzata Kadeńska [Katarzyna Żybowa?] †.\n"
            "Około Zapisu i Intromissyi... Expensy na złp 6 gr 20. Co się zapisało y extraktem wydało."
        ),
        "uwagi": "Pełny skład sądu miejskiego Kraśnika z 15 IV 1790 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 131,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 88r (k. 171)",
        "data_rok": "1793",
        "data_szczegolowa": "1793-11",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Sebastian Szubartowski",
            "Jan Frankiewicz",
            "Jakób Gąska",
            "Barbara z Busiów Frankiewiczowa"
        ],
        "kwoty_podatki": "Summa Percepty 8087 złp (dla sukcesorów Szubartowskiego 3843 złp 12 gr, dla wierzycieli Frankiewicza i sukcesorów obojga 4244 złp)",
        "opis_pozycji": "Percepta pieniędzy za grunta, budynki i rzeczy ruchome sprzedane po Sebastianie Szubartowskim i Janie Frankiewiczu z listopada 1793 r. (8087 złp) z podziałem masy na dwie części.",
        "transkrypcja": (
            "171. fol. 88r.\n"
            "Percepta Pieniędzy za Gronta, Budynki, Rzeczy ruchome sprzedane po Sebestyanie Szubartowskim y Janie Frankiewiczu Dekretem zamienione 9bris 1793:\n"
            "Za Domostwo od Jakóba Gąski — 4050 złp; za Winiarnię — 405; za Niwkę Wolakowską — 540; za Niwkę Madejską — 370; za Niwkę Słomkowską — 500; za Niwkę Bańkowską — 243; za Niwkę Marszałkowską — 733; za Stodołę — 150; za Kocioł gorzałczany — 152 gr 25,5; za Ogród Suliczyński — 265; za Rzeczy Szubartowskie (170 gr 5 + 166 gr 20) i Frankiewiczowskie (225 gr 1 + 116 gr 8) — 678 gr 4.\n"
            "Summa Percepty — 8087 złp.\n"
            "Notandum: Z tey Summy perceptowey wyznaczono na Sukcessorów Sebestyana Szubartowskiego złp 3843 gr 12; dla Wierzycielów Jana Frankiewicza y dla Sukcessorów Oboyga z żoną Barbarą z Busiów — złp 4244."
        ),
        "uwagi": "Początek finalnego bilansu z listopada 1793 r. (ciąg dalszy na #132–#139).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 132,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 88v (k. 170/172)",
        "data_rok": "1793",
        "data_szczegolowa": "1793-11",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Jan Frankiewicz",
            "Barbara z Busiów Frankiewiczowa",
            "Janowa Szubartowska",
            "Tomasz Bańka",
            "Wojciech Kępa",
            "Wojciech Nowak",
            "Błażej Chruścielewski",
            "Wojciech Latosiewicz",
            "Dworka Symchowa",
            "Józef Paszkiewicz",
            "Herszko Pawłowicz",
            "Rywka Szmuklerka",
            "Berko Judkowicz",
            "Abram Herszkowicz",
            "Izrael Czapnik",
            "Berko Krawiec",
            "Dawid Beniusiewicz",
            "Herszko Krawiec",
            "Abram Kosymowicz",
            "Moszek Naftulewicz",
            "Rywka Dziewka",
            "Konwent Kraśnicki",
            "Berek Leyzerowicz",
            "Jakób Gąska",
            "Szmul Łyskowicz"
        ],
        "kwoty_podatki": "Latus ekspensy (poz. 1–27) = 2806 złp 7 gr",
        "opis_pozycji": "Expensa na wierzycieli Frankiewicza z żoną Barbarą z Busiów (poz. 1–27, Latus 2806 złp 7 gr).",
        "transkrypcja": (
            "170 / 172. fol. 88v. Expensa na Wierzycielów Frankiewicza z Żoną Jego Barbarą z Busiów.\n"
            "1–2. Janowey Szubartowskiey wdowie (150 + 35) — 185; 3. Tomaszowi Bańce — 171; 4. Wojciechowi Kępie — 205 gr 22; 5. Wojciechowi Nowakowi — 769; 6. Błażejowi Chruścielewskiemu — 664; 7. Parobkowi zasług — 25; 8. Podparobczemu zasług — 24; 9. Wojciechowi Latosiewiczowi — 20; 10. Symchowey Dworce Żydówce — 8; 11. Józefowi Paszkiewiczowi — 12; 12. Herszkowi Pawłowiczowi — 48; 13. Rywce Szmuklerce — 12; 14. Berkowi Judkowiczowi — 10; 15. Abramowi Herszkowiczowi — 263; 16. Izrael Czapnik oddalony; 17. Berkowi Krawcowi — 3 gr 16; 18. Dawidowi Beniusiewiczowi — 50; 19. Herszkowi Krawcowi — 50; 20. Abramowi Kosymowiczowi — 40; 21. Moszkowi Naftulewiczowi — 6; 22. Rywce Dziewce — 34; 23. Konwentowi Kraśnickiemu — 210; 24. Legowana summa Konwentowi oddalona; 25. Berkowi Leyzerowiczowi — 5; 26. Jakóbowi Gąsce — 25 gr 22,5; 27. Szmulowi Łyskowiczowi — 45.\n"
            "Latus — 2806 złp 7 gr."
        ),
        "uwagi": "Kontynuacja z fol. 88r (#131).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 133,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 89r (k. 173)",
        "data_rok": "1793",
        "data_szczegolowa": "1793-11",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Błażej Chruścielewski",
            "Leybusiowa Wdowa",
            "Icek Lewkowicz",
            "Leyba Arendarz Gorzeladowski",
            "Hercykowa Leyzorowiczowa",
            "Ela Baran [Rzeźnik]",
            "Icek Rabinowicz",
            "Wojciech Zaręba z Potoka",
            "Hercyk Ziemski",
            "Tomasz Grądka z Suchyni",
            "Józef Ryzikowski",
            "W. Słupski",
            "Maryanna [żona Mielcarza]",
            "Izrael Łyskowicz Czapnik",
            "Berko Judkowicz",
            "Piotr Szydłowski",
            "Tomasz Kędziora",
            "Janowa Szubartowska",
            "Antoni Koza",
            "Łukasz Koza",
            "Jakób Biegaj",
            "Jakób Ciesielski",
            "Agnieszka Ciesielska"
        ],
        "kwoty_podatki": "Transport 2806 złp 7 gr; Latus końcowy 3951 złp 11,5 gr",
        "opis_pozycji": "Dalsza ekspensa na wierzycieli Frankiewiczowskich przez Błażeja Chruścielewskiego (poz. 28–50 oraz dopiski dla Kozów, Biegaja i Ciesielskich, Latus 3951 złp 11,5 gr).",
        "transkrypcja": (
            "173. fol. 89r. Item Expensa na Wierzycielów Frankiewiczowskich przez Błażeja.\n"
            "Transport — 2806 złp 7 gr.\n"
            "28. Leybusiowey Wdowie — 4; 29. Icek Lewkowicz y Abram Herszkowicz oddaleni; 30–31. Ickowi Lewkowiczowi — 20 + 8; 32. Leybie Arendarzowi Gorzeladowskiemu — 15; 33. Hercykowey Leyzorowiczowey — 4; 34. Ela Baranowi Rzeźnikowi — 2 gr 15; 35. Ickowi Rabinowiczowi — 9; 36. Wojciechowi Zarębie z Potoka — 90; 37. Hercykowi Ziemskiemu — 1 gr 15; 38. Tomaszowi Grądce z Suchyni — 72; 39. Pawłowicz z pretensyą uchylony; 40. Józefowi Ryzikowskiemu — 10; 41. Wmu Słupskiemu — 32; 42. Maryannie żonie Mielcarza za żniwo — 5; 43. Izraelowi Łyskowiczowi Czapnikowi — 2; 44. Berkowi Judkowiczowi — 15; 45. Piotrowi Szydłowskiemu — 25; 46. Tomaszowi Kędziorze — 8 gr 15; 47. U Zięby obrazy do licytacyi; 48. Na dzieci Oszyi; 49–50. Szubartowskiej wdowie (z tym 180 złp dla Bańków) — 300; Antoniowej Kozinie — 90 (z tych 10 dla Ciesielskiej); Łukaszowi Kozie — 220 (z tych 20 dla Ciesielskiej); Na dzieci Jakóba Biegaja — 131 gr 10 (z tych 30 dla Ciesielskiej, które oddał Błażej Jakóbowi Ciesielskiemu na Agnieszkę Ciesielską).\n"
            "Latus — 3951 złp 11,5 gr."
        ),
        "uwagi": "Ujawnia tożsamość Maryanny od żniwa (żona Mielcarza) oraz szczegóły działu Ciesielskich.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 134,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 89v (k. 174)",
        "data_rok": "1806",
        "data_szczegolowa": "ok. 1806",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Błażej Chruścielewski",
            "Jakób Gąska",
            "Franciszek Franowski",
            "Sebastian Szubartowski",
            "Jakób Biegaj"
        ],
        "kwoty_podatki": "Summa Expensy Błażejowej 7351 złp 11,5 gr (z 8087 złp); reszta przy Błażeju 735 złp 18,5 gr + prowizja za 13 lat 477 złp 22,5 gr = 1213 złp 11 gr",
        "opis_pozycji": "Zamknięcie ekspensy Błażeja Chruścielewskiego (7351 złp 11,5 gr) z wyliczeniem remanentu (735 złp 18,5 gr) i prowizji za 13 lat (477 złp 22,5 gr = 1213 złp 11 gr).",
        "transkrypcja": (
            "174. fol. 89v. Item Expensa Błażeja z Percepty założonej.\n"
            "Transport — 3951 złp 11,5 gr.\n"
            "Jakób Gąska z domostwa 4050 złp oddał 2443, a zostało przy nim — 1607 złp.\n"
            "JP. Pan Franowski na wypłacenie Sukcessorom Sebestyana Szubartowskiego wziął od Błażeja — 1792 złp.\n"
            "Summa Expensy Błażejowej — 7351 złp 11,5 gr (z 8087 złp).\n"
            "Wreszcie przy Błażeju zostaje — 735 złp 18,5 gr.\n"
            "Prowizyi od tey reszty za Lat 13 po 5 od sta wypada — 477 złp 22,5 gr.\n"
            "Razem — 1213 złp 11 gr.\n"
            "Item u Błażeja obrączka złota, pszczół pni trzy u Gąski, pustych ulów cztery u Biegaja, zameczek żelazny u Błażeja."
        ),
        "uwagi": "Okres 13 lat od 1793 r. wskazuje na ok. 1806 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 135,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 90r (k. 175)",
        "data_rok": "1806",
        "data_szczegolowa": "1794–1805",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Jakób Gąska",
            "Łukasz Koza",
            "Antoni Koza",
            "Jakób Biegaj",
            "Wiatek [Wiatrek]",
            "Franciszka Drążanówna",
            "Agnieszka Drążanówna",
            "Jan Majewski",
            "Janowa Szubartowska",
            "Tomasz Szubartowski",
            "Walenty Szubartowski",
            "Franciszek Franowski"
        ],
        "kwoty_podatki": "Expensa Gąskowa 1480 złp 21 gr (z 1607 złp); reszta przy Gąsce 126 złp 9 gr + prowizja 81 złp 27 gr + 310 złp 1 gr = 526 złp 17 gr",
        "opis_pozycji": "Eksplikacja Jakóba Gąski z pozostałych u niego za domostwo 1607 złp: szczegółowe wypłaty z datami dziennymi z lat 1794–1805 (m.in. na pogrzeb Janowej Szubartowskiej w 1805 r.) i wyliczenie prowizji.",
        "transkrypcja": (
            "175. fol. 90r. Jakóba Gąski Explikacya z pozostałych u niego za Domostwo złp 1607.\n"
            "5 Jan. 1794 Łukaszowi Kozie na żonę — 100;\n"
            "5 Jan. 1794 Antoniowej Kozinie — 50;\n"
            "12 Feb. 1794 Jakubowi Biegajowi na dzieci Wiatka — 100 (prowizja 20);\n"
            "18 Jan. 1797 Franciszce Drążanównie — 40 (za lat 3 — 6);\n"
            "25 Jun. 1800 teyże Drążanównie — 140 (za lat 6 — 44 gr 12);\n"
            "30 9br. 1799 Agnieszce Drążanównie — 60 + na wesele 10 = 70 (15);\n"
            "21 Jul. 1800 teyże Drążanównie — 120 (za lat 6 — 38 gr 12);\n"
            "6 Xbr. 1802 Janowi Majewskiemu — 145 (za lat 9 — 65 gr 7,5);\n"
            "1805 Na Pogrzeb Janowey Szubartowskiey — 145 (za lat 11 — 80 gr 22,5);\n"
            "8 Jul. 1798 Tomaszowi Szubartowskiemu — 50 (za lat 4,5 — 11 gr 7,5);\n"
            "8 Jul. 1800 temuż Szubartowskiemu — 190 (za lat 6 — 57);\n"
            "Na Egzekucyą — 37 gr 6; Walentemu Szubartowskiemu — 40.\n"
            "Złożone z 132: Antoniowej Kozinie — 80, Franciszce Drążanównie — 52 gr 15 (razem 132).\n"
            "Summa Expensy Gąskowej — 1480 złp 21 gr. Zostaje przy Gąsce w reszcie — 126 złp 9 gr (prowizya od reszty za 13 lat 81 złp 27 gr, od wypłaconych 310 złp 1 gr = razem 526 złp 17 gr)."
        ),
        "uwagi": "Podaje dokładną datę roczną pogrzebu Janowej Szubartowskiej (1805 r.) oraz datę wesela Agnieszki Drążanówny (1799).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 136,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 90v (k. 176)",
        "data_rok": "1806",
        "data_szczegolowa": "ok. 1806",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Franciszek Franowski",
            "Antoni Łazarz",
            "Józef Szubartowski",
            "Paluchowa [żona]",
            "Sebastian Szubartowski",
            "Kazimierz Szubartowski",
            "Jakób Bańka",
            "Maciej Szubartowski",
            "Agnieszka Drążanówna",
            "Katarzyna Drążanówna",
            "Sebastian Majewski"
        ],
        "kwoty_podatki": "Pobrane 1792 złp; Summa wydanych 1792 złp 15,5 gr",
        "opis_pozycji": "Eksplikacja wydanych przez Franciszka Franowskiego pieniędzy z kwoty 1792 złp pobranej z urzędu (wypłaty dla Łazarza, Szubartowskich, Paluchowej, żony Jakóba Bańki, córek Drążana i dzieci Majewskiego).",
        "transkrypcja": (
            "176. fol. 90v. J. Pan Franowski wziął z Urzędu złp 1792. Explikacya wydanych:\n"
            "Antoniemu Łazarzowi — 200 złp 6,5 gr;\n"
            "Józefowi Szubartowskiemu — 240 złp 6,5 gr;\n"
            "Paluchowey żonie — 200 złp;\n"
            "Sebestyanowi Szubartowskiemu — 320 złp 8,5 gr;\n"
            "Kazimierzowi Szubartowskiemu — 320 złp 8,5 gr;\n"
            "Jakuba Bańki żonie — 240 złp 6,5 gr;\n"
            "Na Córki Macieja Szubartowskiego — 240 złp 1/3 gr;\n"
            "Córkom Drążana Agnieszce y Katarzynie — 2 złp;\n"
            "Sebestyanowi Majewskiemu na dzieci (28 złp 9 gr) y do Zamościa (2 złp) — 30 złp 9 gr.\n"
            "Summa wydanych — 1792 złp 15,5 gr."
        ),
        "uwagi": "Wskazuje dwie córki Drążana (Agnieszkę i Katarzynę) oraz córki Macieja Szubartowskiego; zob. dublet #137.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 137,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 90v (k. 176) [dublet]",
        "data_rok": "1806",
        "data_szczegolowa": "ok. 1806",
        "kategoria": "Dublet mikrofilmu",
        "osoby_i_podmioty": [
            "Franciszek Franowski"
        ],
        "kwoty_podatki": "1792 złp 15,5 gr (dublet skanu #136)",
        "opis_pozycji": "Dublet mikrofilmowy karty fol. 90v (k. 176) — identyczna treść jak na skanie #136.",
        "transkrypcja": (
            "[Dublet mikrofilmowy skanu #136 — fol. 90v, k. 176]\n"
            "J. Pan Franowski wziął z Urzędu złp 1792. Explikacya wydanych: Antoniemu Łazarzowi 200 złp 6,5 gr, Józefowi Szubartowskiemu 240 złp 6,5 gr, Paluchowey żonie 200 złp, Sebestyanowi Szubartowskiemu 320 złp 8,5 gr, Kazimierzowi Szubartowskiemu 320 złp 8,5 gr, Jakuba Bańki żonie 240 złp 6,5 gr, na Córki Macieja Szubartowskiego 240 złp 1/3 gr, Córkom Drążana Agnieszce y Katarzynie 2 złp, Sebestyanowi Majewskiemu na dzieci 30 złp 9 gr. Summa wydanych — 1792 złp 15,5 gr."
        ),
        "uwagi": "Podwójne zdjęcie mikrofilmowe tej samej karty.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 138,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 91r (k. 177)",
        "data_rok": "1806",
        "data_szczegolowa": "ok. 1806",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Drążan [córki 3]",
            "Antoni Koza",
            "Kozina [matka]",
            "Sebastian Majewski",
            "Jan Majewski",
            "Tekla Majewska"
        ],
        "kwoty_podatki": "Córki Drążana: 564 złp 15 gr (wybrane 478, reszta + prowizja 283 złp 16 gr); Antoni Koza: 320 złp 8,5 gr (wybrane 220, reszta + prowizja 165 złp); Dzieci Majewskiego Jan i Tekla: 320 złp 8,5 gr (wybrane 175 złp 9 gr, reszta + prowizja 304 złp 15 gr)",
        "opis_pozycji": "Zestawienie końcowych dopłat z prowizjami dla trzech grup sukcesorów: trzech córek Drążana (283 złp 16 gr), Antoniego Kozy z matką (165 złp) oraz dzieci Majewskiego Jana i Tekli (304 złp 15 gr).",
        "transkrypcja": (
            "177. fol. 91r.\n"
            "...lub wiele wypłacono, a wiele wreszcie dopłacić należy.\n"
            "Drążana Córki 3 mają Dekretem oznaczone — 564 złp 15 gr; wybrały różnemi czasami — 478 złp 15 gr; reszty im należy 116 złp, prowizyi 90 złp 12 gr i od reszty za lat 13 — 72 złp 24 gr = 283 złp 16 gr.\n"
            "Antoni Koza na Córki dwie y Syna przysądzone ma — 320 złp 8,5 gr; z Matką żyjącą Koziną wybrali — 220 złp; zostaje reszty do odebrania 100 złp + prowizyi za lat 13 (65 złp) = 165 złp.\n"
            "Na Dzieci Majewskiego Jana y Teklę przysądzone — 320 złp 8,5 gr; wybrał Majewski Ociec dla dzieci 30 złp 9 gr, Jan Syn wziął 145 złp = razem 175 złp 9 gr; restuie dla Tekli 145 złp + prowizyi za lat 13 (94 złp 7,5 gr) y za lat 9 od wybranych przez Jana (65 złp 7,5 gr) = 304 złp 15 gr."
        ),
        "uwagi": "Obejmuje okres 13 lat od 1793 r. (ok. 1806 r.).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 139,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 91v (k. 178)",
        "data_rok": "1806",
        "data_szczegolowa": "ok. 1806",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Franciszek Frankiewicz",
            "Wojciechowa Łukasikowa",
            "Busiowie",
            "Franciszek Franowski",
            "Jakób Gąska",
            "Błażej Chruścielewski",
            "Janowa Szubartowska",
            "Walenty Szubartowski"
        ],
        "kwoty_podatki": "Dla Franciszka Frankiewicza 100 złp; Obrachunek sukcesorów 3843 złp (odebrane 3485 złp 8,5 gr, reszta 357 złp 21,5 gr)",
        "opis_pozycji": "Zamknięcie rachunku sukcesorów (3843 złp, odebrane 3485 złp 8,5 gr, reszty 357 złp 21,5 gr) z podziałem na Busiów i siostrę ich Wojciechową Łukasikową, podpisane przez Franciszka Franowskiego.",
        "transkrypcja": (
            "178. fol. 91v.\n"
            "Na karcie Nr 25 restujące pieniądze od wypłaconych Wierzycielów Frankiewiczowskich należą Sukcessorom Frankiewicza z żony jego Barbary z Busiów, to jest Franciszkowi Frankiewiczowi złp 100. Busiom braciom, siostrze ich Wojciechowey Łukasikowey do podziału reszta (tymże Busiom obrączka złota, zameczek żelazny, obrazy u Zięby do licytacyi).\n"
            "Obrachunek Sukcessorów mających Summę złp 3843:\n"
            "Odebrali z rąk J. Pana Franowskiego — 1792 złp 15,5 gr; z rąk Jakuba Gąski — 1850 złp 5 gr; z rąk Błażeja — 441 złp 10 gr. Summa wybranych — 3485 złp 8,5 gr.\n"
            "Należy Sukcessorom reszty — 357 złp 21,5 gr (w tym: na wypłacenie sukcesorom u Gąski 126 złp 9 gr, na pogrzeb Szubartowskiej 145 złp 10 gr, na egzekucyą 37 złp 6 gr, za Walentego Szubartowskiego 40 złp).\n"
            "Fr. Franowski."
        ),
        "uwagi": "Ostatnia zapisana karta akt właściwych księgi (nr 178).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 140,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 92r",
        "data_rok": "1793",
        "data_szczegolowa": "1793-05-24",
        "kategoria": "Kwitacja / Ważenie miedzi",
        "osoby_i_podmioty": [
            "Jan Frankiewicz",
            "Sebastian Szubartowski",
            "Paweł Pielaszkiewicz",
            "Andrzej Zdybiel",
            "Paweł Herszkowicz [Herszko Lawelowicz?]",
            "Feliks Hierosz [?]"
        ],
        "kwoty_podatki": "Kocioł gorzałczany 103,5 funta (czystej miedzi 93,5 funta po 4 złp 15 gr za funt); dopłata Frankiewicza 36 złp",
        "opis_pozycji": "Protokół ważenia kotła gorzałczanego z 24 maja 1793 r. (93,5 funta czystej miedzi), wymienionego przez Jana Frankiewicza za starą miedź Sebastiana Szubartowskiego w obecności ławników Pawła Pielaszkiewicza i Andrzeja Zdybiela.",
        "transkrypcja": (
            "fol. 92r.\n"
            "Dnia 24 Miesiąca Maia 1793 Roku w Kraśniku.\n"
            "Odważono Kocioł Gorzałczany z czapką i trzema rurami, który w sobie ważył funtów 103,5. Z tych funtów odtrąciwszy na brud funtów 10, zostanie samej miedzi funtów 93,5; oszacowanie jednego funta po złp 4 gr 15 z lutowaniem.\n"
            "Ten kocioł zreparowany jest zdatny do używania. Ten kocioł Pan Frankiewicz za starą miedź Sebestyana Szubartowskiego przemienił, tylko w zadłużeniu swoim dołożył pieniędzy złp 36.\n"
            "Ten kocioł ważony był przy Sławetnych Pawle Pielaszkiewiczu y Andrzeju Zdybielu Ławnikach, przy przytomności Pawła Herszkowicza [Herszka Lawelowicza?] Obywatela Miasta Kraśnika.\n"
            "Connotavit Felix Hierosz [?] M.K. Cancell."
        ),
        "uwagi": "Zob. dublet mikrofilmowy na skanie #141.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 141,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 92r [dublet]",
        "data_rok": "1793",
        "data_szczegolowa": "1793-05-24",
        "kategoria": "Dublet mikrofilmu",
        "osoby_i_podmioty": [
            "Jan Frankiewicz",
            "Sebastian Szubartowski"
        ],
        "kwoty_podatki": "93,5 funta miedzi po 4 złp 15 gr, dopłata 36 złp (dublet skanu #140)",
        "opis_pozycji": "Dublet mikrofilmowy kartki z 24 maja 1793 r. o ważeniu kotła gorzałczanego (identyczna treść jak na skanie #140).",
        "transkrypcja": (
            "[Dublet mikrofilmowy skanu #140 — fol. 92r]\n"
            "Dnia 24 Maia 1793 w Kraśniku. Odważono kocioł gorzałczany (103,5 funta - 10 funtów na brud = 93,5 funta miedzi po 4 złp 15 gr), przemieniony przez Pana Frankiewicza za starą miedź Sebestyana Szubartowskiego z dopłatą 36 złp, w obecności ławników Pawła Pielaszkiewicza i Andrzeja Zdybiela."
        ),
        "uwagi": "Podwójne zdjęcie mikrofilmowe.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 142,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 93r",
        "data_rok": "1827",
        "data_szczegolowa": "1827-07-14",
        "kategoria": "Metryka archiwalna",
        "osoby_i_podmioty": [
            "Sąd Pokoju Powiatu Kraśnickiego",
            "Fr. Doliński"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Końcowa klauzula uwierzytelniająca Sądu Pokoju Powiatu Kraśnickiego z 14 lipca 1827 r. (Nr 3076), zamykająca zszytą księgę Nr 43 (strony 1–178).",
        "transkrypcja": (
            "fol. 93r.\n"
            "Ninieyszą Księgę Nr 43. Miasta Kraśnika Różne Transakcye iako to: z Roku 1664, trzy zaś z Roku 1667, Stronic 25, i z innych lat późnieyszych 1799, 1807, 1795. Sztuk 25. Obeymującą — razem zebrane y zszyte od Stronicy Nr 1 do 178 liczbą oznaczyłem — z nadmienieniem — że ta Księga bez Tytułu widzieć się daie, że z pozbieranych tylko Akt, z ksiąg różnych przez dawność y złe utrzymywanie wypadłych złożoną została. Co wskutek polecenia Wysokiego Trybunału Województwa Lubelskiego z dnia 14 Lipca 1827 Nr 3076 przy podpisaniu i przyłożeniu pieczęci Sądu Pokoju Ptu Kraśnickiego dopełniono.\n"
            "Fr. Doliński S.P.P. Kraś."
        ),
        "uwagi": "Urzędowe zamknięcie woluminu w 1827 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 143,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "Metryka końcowa",
        "data_rok": "1959",
        "data_szczegolowa": "1959-10-11",
        "kategoria": "Metryka mikrofilmu",
        "osoby_i_podmioty": [
            "Wojewódzkie Archiwum Państwowe w Lublinie"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Końcowa metryka mikrofilmowa Wojewódzkiego Archiwum Państwowego w Lublinie z 11 października 1959 r. (Nr tomu 43, Nr mikrofilmu 110392).",
        "transkrypcja": (
            "WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 43\n"
            "NR MIKROFILMU 110392\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\n"
            "Koniec\n"
            "DN. 11 M-C 10 ROK 1959 r."
        ),
        "uwagi": "Ostatni skan jednostki (143 / 143).",
        "link_swa": SWA
    }
]

data.extend(part6_records)
with open('main_data_j22_part6.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j22_part6.json: {len(data)} rekordów (skany 1–{data[-1]['nr_skanu']}).")
