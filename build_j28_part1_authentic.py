#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 1 Jednostki 28 (skany 1-25 z 237, metryki, okładka, fol. 1r-12r, lata 1708-1711).
Zapisuje 25 rekordow (#1-#25) do main_data_j28_part1.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228"

records = [
    {
        "nr_skanu": "1",
        "pagina": "Metryka początkowa",
        "data_rok": "1959",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — metryka mikrofilmu WAP Lublin]",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Karta tytułowa mikrofilmu nr 110361 Wojewódzkiego Archiwum Państwowego w Lublinie (Akta Miasta Kraśnika, nr tomu 12), sporządzona w Laboratorium Mikrofilmowym Archiwum Dokumentacji Mechanicznej dnia 11 IX 1959 r.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 12\n"
            "NR MIKROFILMU 110361\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\n"
            "POCZĄTEK\n"
            "DN. 11 M-C 9 ROK 1959 r."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "2",
        "pagina": "Metryka mikrofilmu",
        "data_rok": "1959",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — metryczka mikrofilmowa]",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Metryczka archiwalna przygotowania akt do mikrofilmowania z 2 IV 1959 r. (Księga Elekcjonalna m. Kraśnika, sygn. arch. 12, ilość zdjęć 228, nr mikrofilmu 110361).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Wojewódzkie Archiwum Państwowe w Lublinie\n"
            "METRYKA AKT\n"
            "1. Nazwa Archiwum: ...\n"
            "2. Nazwa zespołu lub zbioru: Księga Elekcjonalna m. Kraśnika\n"
            "3. Sygnatura archiwalna: 12\n"
            "4. Data przygotowania akt do mikrofilmowania: 2.IV.59 r.\n"
            "5. Ilość zdjęć: 228\n"
            "6. Nr książki kontrolnej: 110361"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "3",
        "pagina": "Karta informacyjna",
        "data_rok": "1959",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — karta informacyjna]",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Karta informacyjna dla jednostki Kraśnik 12: łączna ilość zdjęć 228, wykaz stron pustych niefilmowanych (7v, 11v, 15v, 22, 22v, 34v, 62v, 95v, 101, 118v), wymiary księgi 32 x 20 cm.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Kraśnik 12\n"
            "KARTA INFORMACYJNA\n"
            "Łączna ilość zdjęć: 228\n"
            "Wykaz stron pustych niefilmowanych: 7v, 11v, 15v, 22, 22v, 34v, 62v, 95v, 101, 118v.\n"
            "Wymiary dokumentu, obmiar jednostki archiwalnej w cm. wysokość x szerokość: 32 x 20"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "4",
        "pagina": "Okładka przednia",
        "data_rok": "1708",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — okładka przednia]",
        "kategoria": "Kodykologia / Oprawa",
        "opis_sprawy": "Zewnętrzna okładka przednia księgi elekcyjnej (klatka silnie niedoświetlona / ciemna okładka skórzana lub tekturowa).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": "[Okładka przednia księgi — klatka niemal całkowicie ciemna, bez czytelnego tekstu]",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "5",
        "pagina": "Wyklejka przednia",
        "data_rok": "1708",
        "osoby_i_podmioty": "[Wojciech Frankiewicz]",
        "kategoria": "Kodykologia / Zapiska własnościowa",
        "opis_sprawy": "Wewnętrzna strona okładki przedniej (wyklejka) z podpisem Wojciecha Frankiewicza i ołówkową notą archiwalną «str. 6 - pieczęć». Po prawej brzeg karty tytułowej.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Woyciech Frankiewicz\n"
            "[dopisek ołówkowy archiwalny:] str. 6 - pieczęć\n"
            "[na widocznym brzegu sąsiedniej karty:] LIBER... MIASTA..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "6",
        "pagina": "fol. 1r",
        "data_rok": "1708",
        "osoby_i_podmioty": "[Tomasz Józef Zamoyski Ordynat na Zamościu]",
        "kategoria": "Karta tytułowa",
        "opis_sprawy": "Ozdobna karta tytułowa księgi: «Liber Electionum Miasta Kraśnika», założonej 27 VII 1708 r. za starostwa i ordynacji Tomasza Józefa Zamoyskiego (starosty płoskirowskiego, grodeckiego i knyszyńskiego, pułkownika wojsk Rzeczypospolitej).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "LIBER Electionum\n"
            "MIASTA KRAŚNIKA\n"
            "Za Starostwie Jaśnie Wielmożnego JMci Pana Thomasa Jozepha na Zamościu Ordynata, "
            "Płoskirowskiego, Grodeckiego, Knyszyńskiego Starosty, Pułkownika Woysk Rzeczypospolitej będącego,\n"
            "Die 27 Julij 1708 Anno Postanowiona"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "7",
        "pagina": "fol. 2r",
        "data_rok": "1708",
        "osoby_i_podmioty": "[Tomasz Józef Zamoyski Ordynat], [Jan Majowski], [Wojciech Grzymałowski]",
        "kategoria": "Elekcja / Prolog ordynacki",
        "opis_sprawy": "Wstęp komisarza ekonomicznego wyznaczonego przez ordynata Tomasza Józefa Zamoyskiego do przeprowadzenia elekcji nowego Magistratu w 1708 r. oraz rewizji percept i expens. Komisarz odnotowuje zaginięcie akt poprzedniej elekcji z 30 V 1706 r., którymi zawiadywali Majowski i Grzymałowski z pisarzem.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[fol. 2r]\n"
            "Działo się w Kraśniku... w Roku Pańskim Tysiącznym Siedmsetnym Ósmym.\n"
            "Lubom przy zatrudnionym czasie widziawszy jednakową opportunitatem abyśmy na dwie niedziele "
            "z Klubu boni regiminis wypadłe obrony Miasta... na siebie włożono prowincję ekonomiczną od "
            "Jaśnie Wielmożnego JMci Pana Thomasa Jozefa na Zamościu Ordynata Zamoyskiego, Płoskirowskiego, "
            "Grodeckiego, Knyszyńskiego Starosty, Woysk Rzeczypospolitej Pułkownika... nie tylko Obranie Nowego "
            "Magistratu ale też ad exequendas rationes Perceptorum et Expensorum z prowentów Miasta... "
            "od przeszłorocznej Elekcji d. 30 Maij 1706... żadnej nie mogłem mieć informacji... że Sławetni "
            "Majowski y Grzymałowski z Pisarzem Papierami zawiadowali..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "8",
        "pagina": "fol. 2v",
        "data_rok": "1708",
        "osoby_i_podmioty": "[Szczepan Kłęk?], [Pan Mokotowski? Podczaszy Winnicki], [Pan Wietrzychowski?], [Pan Moszyński], [Żydówka Dubińska?], [Pan Sobiecki?], [Pan Dzierzgowski], [Gorzkowski], [Pan Jan?], [Nowacki], [Piotrowicz?], [Tomasz Zadecki?], [Biegaj], [Matyasz Solanowicz?], [Marcin Grzymała], [Paweł Rymarczyk], [Wojtek Panek], [Organista], [Grymuzka Budzichowa?], [Jan Grymuła], [Pielaszkowicz], [Umiastowski?], [Michał?]",
        "kategoria": "Rejestr długów i pretensji",
        "opis_sprawy": "Dokończenie wstępu komisarza (wzmianka o Szczepanie Kłęku? i karze 50 grzywien) oraz pierwsza część dwukolumnowego rejestru długów i pretensji Miasta Kraśnika (lewa kolumna: kwota zgłoszona, prawa: kwota zredukowana / uznana), suma łączna 1412 zł.",
        "kwoty_i_podatki": "Suma pretensji 1412 zł (m.in. 500/300 zł Podczaszy Winnicki, 220 zł Jan, 130/65 zł Sobiecki, 92 zł Dzierzgowski, 90/38 zł J. Grymuła, 75/37 zł Pielaszkowicz)",
        "transkrypcja": (
            "[fol. 2v]\n"
            "...Ubogich ludzi y zrujnowanego Pospólstwa... Pan Szczepan [Kłęk?] nazwany Magister... po grzywien pięćdziesiąt na Skarb irremissibiliter.\n"
            "A tak żadnej nie mogąc mieć inkwizycji w Perceptach y Expensach...\n"
            "IMCi Panu [Mokotowskiemu?] Podczaszemu Winnickiemu summa Miasta: 500 zł | [prawa:] 300 zł\n"
            "IMCi Panu [Wietrzychowskiemu?]: 80 zł | 80 zł\n"
            "IMCi Panu Moszyńskiemu osobiście...\n"
            "[Dubiskiemu?]: 60 zł | 60 zł; Panu [Sobieckiemu?]: 130 zł | 65 zł; Panu Dzierzgowskiemu: 92 zł | 92 zł; "
            "Gorzkowskiemu juramento comprob.: 35 zł | 17 zł 15 gr; Panu Janowi: 220 zł | 110 zł?; Nowackiemu: 20 | 20; "
            "[Piotrowiczowi?]: 10 | 5; Tomaszowi [Zadeckiemu?]: 6 | 6; Biegajowi: 6 | 6; [Matyaszowi?]: 20 | 10; "
            "Marcinowi Grzymale: 6 | 6; Pawłowi Rymarczykowi: 30 | 15; Wojtkowi Pankowi: 20 | 10; Organista: 50 | 25; "
            "Grymuzka [Budzichowa?]: 18 | 9; Janowi Grymule: 90 | 38; Pielaszkowiczowi: 75 | 37; "
            "[Umiastowskiemu?]: 24 | 12; Michałowi: 12 | 6. Summa: 1412 zł."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "9",
        "pagina": "fol. 3r",
        "data_rok": "1708",
        "osoby_i_podmioty": "[Czapka?], [Stanisław Andrzejczyk?], [Połokowicz], [Maciej Prostek?], [Jan Kępa], [Wolakowa z Podlesia], [Maziarzyk], [Dzierlatka], [Matyasz Połokowicz], [Wojciech Boszkiewicz?], [Michał Pełka?], [Majowski], [Pani Biernacka?], [Grzymałowski], [Szymon Moszkowicz], [Pinkwas Arendarz], [Wigdor], [Moszko Rubinowicz], [Herszko Żyd], [Szmul Żyd], [Izaak Gorajski?], [Abram Erzyk?], [Lewek Maziarzyk?], [Rabusz Gąsior?], [Boruch], [Manias?], [Eliasz Żyd], [Herszko Moszkowicz], [Berdo Moszkowicz]",
        "kategoria": "Rejestr długów i pretensji",
        "opis_sprawy": "Druga część rejestru długów Miasta Kraśnika z podziałem na wierzycieli chrześcijańskich (m.in. Połokowicz 60 zł, Majowski 90 zł, Biernacka 50 zł) oraz wierzycieli żydowskich (Pinkwas Arendarz 2313 zł 11 gr, Herszko 903 zł, Moszko Rubinowicz 622 zł, Synagoga 633 zł 22 gr); suma ogólna 10 472 zł (z dopiskiem 11 465 zł 27 gr).",
        "kwoty_i_podatki": "Suma 10 472 zł / 11 465 zł 27 gr (w tym Pinkwas Arendarz 2313 zł 11 gr, Moszko Rubinowicz 622 zł, Synagoga 633 zł 22 gr)",
        "transkrypcja": (
            "[fol. 3r]\n"
            "[Czapce?]: 20 | 10; Stanisławowi [Andrzejczykowi?]: 20 | 10; Wojciechowej: 20 | 10; Połokowiczowi: 60 | 30; "
            "[Mawrowskiemu?]: 12 | 6; Maciejowi: 60 | 30; Maciejowi [Prostkowi?]: 25 | 12; Młynarzowi: 50 | 25; "
            "Chudzikowi: 15 | 7; Janowi Kępie: 20 | 10; Marcinkowi: 25 | 12; Janowi [Cieszkowiczowi?]: 5 | 5; "
            "Wolakowej z Podlesia: 15 | 7; Maziarzykowi: 40 | 20; Chmarzynie: 2 | 2; Dzierlatce: 30 | 15; "
            "Stanisławowi Chmielowi: 16 | 8; Matyaszowi Połokowiczowi: 16 | 8; Wojciechowi [Boszkiewiczowi?]: 20 | 10; "
            "Rymarzowi: 15 | 7; Michałowi [Pełce?]: 24 | 12; Majowskiemu: 90 | 45; Pani [Biernackiej?]: 50 | 25; "
            "Grzymałowskiemu: 12.29 | 6; Szymonowi Moszkowiczowi: 20 | 10.\n"
            "Żydowie:\n"
            "Pinkwasowi Arendarzowi: 2313.11 | 200; Wigdorowi: 400 | 206; Moszkowi Rubinowiczowi: 622 | 622; "
            "[Herszkowi?]: 903 | 200; Szmulowi: 70 | 30; Izaakowi [Gorajskiemu?]: 160 | 70; Abramowi [Erzykowi?]: 40 | 20; "
            "Lewkowi [Maziarzykowi?]: 29 | 12; Rabuszowi [Gąsiorowi?]: 8 | 8; Boruchowi: 127 | 63; Maniasowi: 15 | 7; "
            "Feydes: 15 | 7; Eliaszowi: 140 | 70; Szmukowi: 50 | 25; Herszkowi Moszkowiczowi: 100 | 50; "
            "Berdowi Moszkowiczowi: 100 | 50; Synagodze całej Żydowskiej: 633.22 | 316.\n"
            "Summa: 10472 [993 -> 11465.27]."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "10",
        "pagina": "fol. 3v",
        "data_rok": "1708",
        "osoby_i_podmioty": "[Pan Stefanowicz?], [Stefan Boszkowicz?], [Wawrzyniec Błaszkowicz], [Jan Zminda?], [Matyasz Rzewacki?], [Kasper Frankiewicz], [Sławetny Pan Jan Majowski], [Matyasz Rzepecki?], [Szmul Żyd], [Elias Żyd]",
        "kategoria": "Elekcja Magistratu / Ordynacja miejska",
        "opis_sprawy": "Protokół elekcji nowego Magistratu Kraśnika w 1708 r.: wójt (Stefanowicz?), czterej burmistrzowie/ławnicy (Stefan Boszkowicz?, Wawrzyniec Błaszkowicz, Jan Zminda?, Matyasz Rzewacki?), pisarz Kasper Frankiewicz, deputat do Trybunału Zamoyskiego Jan Majowski oraz szafarze (Matyasz Rzepecki? z chrześcijan oraz Żydzi Szmul i Elias). Poniżej odnowienie przysięgi i punkt 1 ordynacji (zgoda w urzędzie).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[fol. 3v]\n"
            "...per Magistratum... ad vota bene sentientium et communi bono...\n"
            "Na Urząd Wójtowski Sławetnego Pana [Stefanowicza?]\n"
            "Na Burmistrzów / Scabinów: 1. Stefana [Boszkowicza?] Pierwszego, 2. Wawrzyńca Błaszkowicza Drugiego, "
            "3. Jana [Zmindy?] Trzeciego, 4. Matyasza [Rzewackiego?] Czwartego\n"
            "Na Pisarzstwo: Kaspra Frankiewicza\n"
            "Na Deputację do Trybunału Zamoyskiego: Sławetnego Pana Majowskiego\n"
            "Na Szafarstwo: Matyasza [Rzepeckiego?] z Chrześcijan, Szmula et Eliasa z Żydów.\n"
            "Których wszystkich Renovatio Juramenti z Starej Rady... 1mo: O zgodzie y jedności w Magistracie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "11",
        "pagina": "fol. 4r",
        "data_rok": "1708",
        "osoby_i_podmioty": "[Pan Administrator], [Grzymałowski], [Kasper Frankiewicz Notarius]",
        "kategoria": "Ordynacja miejska",
        "opis_sprawy": "Punkty 2–4 ordynacji z 1708 r.: ochrona ubogich przed niesprawiedliwymi składkami, nakaz rzetelnych rejestrów podatkowych pod nadzorem Administratora oraz powierzenie nowemu pisarzowi Kasprowi Frankiewiczowi spisania inwentarza praw i papierów miejskich (po zaniedbaniach poprzednika Grzymałowskiego).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[fol. 4r]\n"
            "2do. Nowo Obrany Magistrat... aby ubogich ludzi nie ujmowali...\n"
            "3tio. W żadnym razie Pospólstwo ani Hultajstwo na przeładowanie... salvo jure do Pana Administratora...\n"
            "4to. Statuta tutejsze obserwować... iż pisarz dawny Grzymałowski... teraz wybrany Notarius Kasper Frankiewicz "
            "wszystkich Praw Miejskich y Papierów porządny Inwentarz spisać ma..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "12",
        "pagina": "fol. 4v",
        "data_rok": "1708",
        "osoby_i_podmioty": "[Pan Administrator]",
        "kategoria": "Ordynacja miejska",
        "opis_sprawy": "Dokończenie punktu 4 (przechowywanie ksiąg pod kluczami w skrzynce u wójta) oraz punkty 5–8 ordynacji: kontrola percept i expens, udział Synagogi Żydowskiej w podatkach miejskich (pół grosza z grosza / połowa do składek publicznych), składka 20 zł na puszkarzy oraz spłata kredytorów.",
        "kwoty_i_podatki": "pół grosza z grosza (Synagoga); 20 zł na puszkarzy",
        "transkrypcja": (
            "[4v]\n"
            "...skrzynce należycie zamykać sub clavibus u Sławetnego Wójta...\n"
            "5to. Rzetelne percepty y expensy przed Panem Administratorem rachować...\n"
            "6to. Z powodu wielkiej ruiny... Synagoga Żydowska pół grosza do składek miejskich przykładać się powinna...\n"
            "7mo [Duo]. Puszkarzom tutejsze Miasto wypłacać ma złotych dwadzieścia wraz z Synagogą...\n"
            "8vo [Imo]. Ponieważ za tym Aktem odezwało się tak wiele kredytorów..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "13",
        "pagina": "fol. 5r",
        "data_rok": "1708",
        "osoby_i_podmioty": "[Heyzyk Żyd?], [Pan Podczaszy Winnicki]",
        "kategoria": "Ordynacja miejska",
        "opis_sprawy": "Dokończenie punktu 8/9 oraz punkty 10–12 ordynacji: zakaz bezprawnego więzienia mieszczan w ratuszu i wieży (kara 50 grzywien), obowiązek kontroli miar i wag co miesiąc po domach (kara 30 grzywien za fałszywe garce i kwaterki) oraz sprawa pretensji Żyda Heyzyka? z Podczaszym Winnickim.",
        "kwoty_i_podatki": "kary: 50 grzywien; 30 grzywien za fałszywe miary",
        "transkrypcja": (
            "[5.]\n"
            "...kredytorów... na Świątki y św. Bartłomiej...\n"
            "10mo. Skargi pospólstwa na Magistrat o rozkwaterowanie wojsk Moskwy y Kozaków... kto by bez przyczyny "
            "do ratusza brał, grzywien 50 y siedzeniem w turmie karany będzie.\n"
            "11mo. Dla nieporządku Miasta... co miesiąc rewizja po domach miar y wag, aby garców y kwaterków fałszywych "
            "nie było, pod karą grzywien trzydziestu na Skarb.\n"
            "12mo. Pretensja [Heyzyka?] z Pana Podczaszego Winnickiego o Ratusz Miejski..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "14",
        "pagina": "fol. 5v",
        "data_rok": "1708",
        "osoby_i_podmioty": "[Stefan Nawrocki], [Michał Piotrowski], [Panna Zamoyska]",
        "kategoria": "Ordynacja miejska / Fundacje kościelne",
        "opis_sprawy": "Punkty 13–16 ordynacji: uregulowanie długu 400 zł po Stefanie Nawrockim, obowiązek płacenia wyderkafu 82 zł rocznie Konwentowi Kanoników Regularnych z ogrodu Michała Piotrowskiego, przypomnienie o dziesięcinie snopowej i konopnej dla Konwentu oraz fundacji klasztoru Panien św. Klary, a także zalecenie przyciągania rzemieślników do prawa miejskiego.",
        "kwoty_i_podatki": "400 zł długu S. Nawrockiego; 82 zł rocznie wyderkafu dla Konwentu",
        "transkrypcja": (
            "[5v]\n"
            "13tio. Ponieważ Stefan Nawrocki zostawił dług z Miasta złotych czterysta...\n"
            "14to. Z ogrodu Michała Piotrowskiego należy wyderkaf do Konwentu Kraśnickiego po złotych 82...\n"
            "15to. Quod est Dei Deo, Caesari Caesaris... dziesięciny snopowej y konopnej Konwentowi oddawać "
            "y o fundacji Panny Zamoyskiej pamiętać...\n"
            "16to. Aby popularitas w Mieście znajdowała się, rzemieślników do prawa miejskiego przyjmować..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "15",
        "pagina": "fol. 6r",
        "data_rok": "1708",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — punkty 17–20 ordynacji]",
        "kategoria": "Ordynacja miejska / Morowe powietrze",
        "opis_sprawy": "Punkty 17–20 ordynacji: zakaz podkupowania i fałszowania miar przez rzeźników i piekarzy (kara 10 grzywien), obowiązek podatkowy wszystkich domów żydowskich, ochrona szpitalika ubogich pod Bramą oraz nakaz naprawy murów, palisad, bram i baszt oraz ścisłej straży przed szerzącym się w sąsiedztwie morowym powietrzem (pestis).",
        "kwoty_i_podatki": "kara 10 grzywien",
        "transkrypcja": (
            "[6.]\n"
            "17mo. Rzeźnikom y piekarzom pod karą grzywien dziesięciu wagi nie fałszować...\n"
            "18vo. Synagoga ze wszystkich domów podatki do rąk szafarzy oddawać powinna...\n"
            "19no. Ubóstwo w chałupce pod Bramą od podatków wolne być ma...\n"
            "20mo. Konserwacja Murów, Palisad, Bram y Baszt... a w teraźniejszym czasie grasującego in vicinia "
            "morowego powietrza (pestis) ostrożność zachować y ludzi nieznajomych bez paszportów nie przyjmować."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "16",
        "pagina": "fol. 6v",
        "data_rok": "1708",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — punkty 21–25 ordynacji]",
        "kategoria": "Ordynacja miejska / Finanse wojenne",
        "opis_sprawy": "Punkty 21–25 ordynacji: zakaz wykupu domów na przedmieściach przez Żydów, wynagrodzenie deputatów i sług miejskich (100 zł i 8 zł), uchwalenie składki 2000 zł na długi miejskie oraz rozliczenie wydatków wojennych Synagogi Żydowskiej dla generałów i wojsk na kwotę 5833 zł 28 gr (prócz 3000 zł w towarach: suknie, korzeniach i żelazie).",
        "kwoty_i_podatki": "składka 2000 zł; 100 zł i 8 zł dla deputatów; expensy wojenne Synagogi 5833 zł 28 gr + 3000 zł",
        "transkrypcja": (
            "[6v]\n"
            "21mo. Zakaz wykupowania domów chrześcijańskich na przedmieściach przez Żydów...\n"
            "22do. Na deputatów y sługi miejskie złotych 100 y złotych 8...\n"
            "23tio. Uchwalić składkę na złotych dwa tysiące na spłatę długów miejskich...\n"
            "24to. Oprócz wyrażonych Żydowskich długów Synagoga cała produxit Expensy gotowiznami realnymi "
            "na różnych wojsk generałów y dywizje na złotych pięć tysięcy ośmset trzydzieści trzy y groszy dwadzieścia ośm, "
            "prócz zaciągów sukna, korzeni y żelaza na trzy tysiące złotych...\n"
            "25to. Nowo obrany Magistrat unanimem curam mieć powinien..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "17",
        "pagina": "fol. 7r",
        "data_rok": "1708",
        "osoby_i_podmioty": "[Gordol rzeźnik?], [Krzysztof Mycielski Komisarz]",
        "kategoria": "Ordynacja miejska (zakończenie)",
        "opis_sprawy": "Punkty 26–30 ordynacji z 1708 r.: zakaz prześladowania ubogich, rozliczenie rzeźnika Gordola? z kredytów żołnierskich, opieka nad wdowami i sierotami, ochrona prowentu ratuszowego oraz zatwierdzenie podpisem i pieczęcią lakową komisarza Krzysztofa Mycielskiego. Na dole dopisek o zakazie obierania doktorów przez Synagogę bez wiedzy Superintendencji Ekonomicznej.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[7.]\n"
            "...26to. Aby jeden na drugiego nienawiści nie miał, pod karą więzienia...\n"
            "27mo. [Gordol?] rzeźnik ma wypłacić należność za żołnierzy y wykupić zastawy...\n"
            "28vo. Wdowy y sieroty w osobliwym mieć respekcie...\n"
            "29no. Prowent do Ratusza należący bez impedimentu oddawać...\n"
            "30mo. Które to punkta wszystkie sub rigorosissima poena obserwowane być mają. Krzysztof Mycielski [pieczęć].\n"
            "Synagoga tameczna Kraśnicka aby się nie ważyła bez wiadomości Superintendencji Ekonomicznej obierać Doktorów... Krzysztof Mycielski."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "18",
        "pagina": "fol. 8r",
        "data_rok": "1709",
        "osoby_i_podmioty": "[Tomasz Józef Zamoyski Ordynat na Zamościu]",
        "kategoria": "Elekcja / Prolog ordynacki",
        "opis_sprawy": "Wstęp komisarza ekonomicznego z 12 VII 1709 r. (piątek przed św. Małgorzatą) na mocy plenipotencji ordynata Tomasza Józefa Zamoyskiego: zapowiedź przeprowadzenia elekcji nowego Magistratu oraz rozliczenia rachunków miejskich (percept i expens) za miniony rok 1708/1709.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[8.]\n"
            "Działo się w Kraśniku Feria Sexta ante Festum Sanctae Margaritae Virginis et Martyris "
            "Anno Millesimo Septingentesimo Nono.\n"
            "Czyniąc dosyć włożonej na mnie Plenipotencji od Jaśnie Wielmożnego JMci Pana Thomasa Jozefa "
            "Ordynata na Zamościu Zamoyskiego, Płoskirowskiego, Grodeckiego, Knyszyńskiego Starosty, "
            "Pułkownika Woysk Cudzoziemskich Polskich Rzeczypospolitej... zjechałem tu do Kraśnika "
            "abym uczynił należyty Porządek y Elekcję Magistratu tutejszego postanowił... "
            "od Rachunków Miejskich Publicznych które się przed Elekcją powinny expedować..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "19",
        "pagina": "fol. 8v",
        "data_rok": "1709",
        "osoby_i_podmioty": "[Pan Zminda]",
        "kategoria": "Rachunki przedelekcyjne",
        "opis_sprawy": "Rachunek przedelekcyjny Miasta Kraśnika za rok 1708/1709: Percepty (składki z 6 VIII 1708 — 300 zł, z 8 XI 1708 — 400 zł, Pana Zmindy — 200 zł, tegoroczna — 300 zł, na puszkarzy — 70 zł, podymne ze 114 dymów: 8 żydowskich po 30 zł = 240 zł i 84 chrześcijańskich = 609 zł 24 gr?, palety 19 zł 14 gr, pożyczka 72 zł 20 gr; razem 2230 zł 20 gr) oraz Expensa (1760 zł 29 gr 12 den., egzekucje 134 zł 6 gr, podymne 856 zł 26 gr 3 den.; razem 2751 zł 26 gr 3 den.; superata wydana przez Żydów 510 zł 20 gr 3 den.).",
        "kwoty_i_podatki": "Summa Percepty: 2230 zł 20 gr; Summa Expens: 2751 zł 26 gr 3 den.; Superata Żydów: 510 zł 20 gr 3 den.",
        "transkrypcja": (
            "[8v]\n"
            "RACHUNEK PRZEDELEKCYJNY\n"
            "Percepty:\n"
            "1mo. Składka d. 6 Augusti 1708: fl. 300\n"
            "2do. Składka d. 8 9bris eiusdem Anni: fl. 400\n"
            "3tio. Składka Pana Zmindy: fl. 200\n"
            "4ta. Składka tegoroczna: fl. 300\n"
            "5to. Składka na Puszkarzów: fl. 70\n"
            "6to. Uchwalone Podymne z Dymów in N. 114 (Żydzi z dymów 8 po fl. 30 = 240; Chrześcijanie z dymów 84 = 609.24?): fl. 869. 24.\n"
            "7mo. Z Paletów na Zatory: fl. 19. 14.\n"
            "8vo. Długu zaciągnionego gotowizną: fl. 72. 20.\n"
            "Summa Percepty czyni: fl. 2230. 20.\n"
            "Expensa z tej Summy:\n"
            "1mo. Regestr wydany na różne Expensa wespół z Żydami: fl. 1760. 29. 12\n"
            "2do. Drugi Regestr na różne Exekucje: fl. 134. 6.\n"
            "3tio. Podymnego wypłacili z Żydami: fl. 856. 26. 3\n"
            "Summa Expens czyni: fl. 2751. 26. 3.\n"
            "Superaty jest którą Żydzi nad Mieszczan wydali: fl. 510. 20. 3."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "20",
        "pagina": "fol. 9r",
        "data_rok": "1709",
        "osoby_i_podmioty": "[Szafarz Matyasz Rzewiński], [Jan Zminda], [Berek Szajka?], [Tomasz Wójt z Piasku], [Żyd Muszny?]",
        "kategoria": "Rachunki przedelekcyjne / Długi",
        "opis_sprawy": "Dystynkcja podatków Żydów (1/3 = 743 zł 11 gr) od Chrześcijan (2/3 = 1487 zł 8 gr 12 den.) w rachunku za rok 1709 (Percepty 2230 zł 20 gr, Expensy 2751 zł 26 gr 3 den.). Poniżej wykaz długów bieżących Miasta: Matyasz Rzewiński 18 zł 23 gr, Jan Zminda 29 zł 17 gr, Berek Szajka? 15 zł, Tomasz Wójt z Piasku Żydowi Musznemu? 14 zł (razem 77 zł 10 gr; retenta 107 zł 6 gr).",
        "kwoty_i_podatki": "Żydzi: 743 zł 11 gr; Chrześcijanie: 1487 zł 8 gr 12 den.; Długi: 77 zł 10 gr; Retenta: 107 zł 6 gr",
        "transkrypcja": (
            "[9.]\n"
            "DYSTYNKCJA ŻYDÓW OD CHRZEŚCIJAN ratione Percepty y Expensy w Roku 1709:\n"
            "Percepty 2230. 20. (Żydzi dają fl. 743. 11., Chrześcijanie fl. 1487. 8. 12)\n"
            "Expensy 2751. 26. 3 (Superaty Żydzi wydali fl. 510. 28. 3)\n"
            "Długi komu co winni Miasto:\n"
            "Szafarz Matyasz Rzewiński z Żydem Szafarzem winien ludziom: fl. 18. 23.\n"
            "Winni Janowi Zmindzie: fl. 29. 17.\n"
            "Pospólstwo winno Berkowi [Szajce?]: fl. 15.\n"
            "Tomasz Wójt z Piasku Żydowi [Musznemu?]: fl. 14.\n"
            "Summa Długów: fl. 77. 10.\n"
            "Nad które to długi jest Retent pozostałych: fl. 107. 6."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "21",
        "pagina": "fol. 9v",
        "data_rok": "1709",
        "osoby_i_podmioty": "[Sławetny Pan Jan Majowski], [Sławetny Jan Barankowicz], [Sławetny Wawrzyniec Pielaszkowicz], [Sławetny Banaszek], [Sławetny Stanisław Luterek], [Sławetny Adam Połokowicz]",
        "kategoria": "Elekcja Magistratu / Ordynacja miejska",
        "opis_sprawy": "Elekcja Magistratu Miasta Kraśnika z 12 VII 1709 r.: wójt Jan Majowski, burmistrzowie Jan Barankowicz, Wawrzyniec Pielaszkowicz, Banaszek i Stanisław Luterek, deputat Adam Połokowicz, pisarz i szafarze dawni zatwierdzeni. Poniżej odnowienie przysięgi i punkty 1–3 ordynacji (zachowanie akt, sprawiedliwy rozkład ciężarów przez Magistrat, udział Żydów trzecim groszem).",
        "kwoty_i_podatki": "Żydzi dokładają trzecim groszem (1/3)",
        "transkrypcja": (
            "[9v]\n"
            "Po skończonej tedy jako wyżej kalkulacji przystąpiono do Obrania Nowego Magistratu "
            "per vota całego pospólstwa podanych:\n"
            "Na Wójtostwo: Sławetnego P. Majowskiego\n"
            "Na Burmistrze: Sławetnego Barankowicza, Sławetnego Wawrzyńca Pilaszkowica, Sławetnego Banaszka, Sławetnego Luterka\n"
            "Na Deputacją: Sław. Połokowicz\n"
            "Pisarz dawny constituitur; Szafarze itidem dawni approbantur.\n"
            "1mo. Zachowanie dawnych instrukcji... 2do. Aby bogatsi nie uciekali od składek a Magistrat połowę płacił... "
            "3tio. Z Synagogą zwyczaj dokładania się trzecim groszem do Chrześcijan potwierdza się..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "22",
        "pagina": "fol. 10r",
        "data_rok": "1709",
        "osoby_i_podmioty": "[JMć X. Proboszcz], [JMć Pan Sosnowski], [JMć Pan Wierzbowski], [Pinkwas]",
        "kategoria": "Ordynacja miejska",
        "opis_sprawy": "Punkty 4–9 ordynacji z 1709 r.: zakaz wydawania pieniędzy bez asygnacji, naprawa palisad, bram i dachów miejskich, zakaz prywatnych miar i wag po kamienicach, ochrona prowentu ratuszowego od wódki i żelaza, zakaz pędzenia gorzałki przez Żydów w niedziele i święta na skargę proboszcza oraz spłata długów Sosnowskiego, Wierzbowskiego i rozliczenie Pinkwasa.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[10.]\n"
            "4to. Szafarze bez asygnacji Magistratu nic wydawać nie mają...\n"
            "5to. Palisady koło miasta, bramy y baszty naprawiać...\n"
            "6to. Zakaz prywatnych miar y wag po kamienicach...\n"
            "7mo. Prowent od wódki y żelaza do Ratusza należący...\n"
            "8vo. JMć X. Proboszcz uskarżał się na Żydów że podczas Świąt y Dni Niedzielnych gorzałki palą y kurzą... "
            "zakazuje się pod karą grzywien...\n"
            "9no. Długi zapisane w przeszłej elekcji spłacić, w tym JMci Pana Sosnowskiego y JMci P. Wierzbowskiego, "
            "y Pinkwas stawać ma do rozliczeń..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "23",
        "pagina": "fol. 10v",
        "data_rok": "1709",
        "osoby_i_podmioty": "[Arendarz Skarbowy], [Grzymałowski], [Pinkwas], [Pisarz Miejski]",
        "kategoria": "Ordynacja miejska",
        "opis_sprawy": "Punkty 10–15 ordynacji z 1709 r.: uwolnienie domu arendarskiego od podwód (kara 20 grzywien), wykupienie zastawionego kożucha Grzymałowskiego, zasady szacowania przepadłych fantów w zastawach, oczyszczenie Pinkwasa i pisarza miejskiego z fałszywego zarzutu sfałszowania dekretu trybunalskiego oraz nakaz 6-niedzielnej kadencji każdego burmistrza.",
        "kwoty_i_podatki": "kara 20 grzywien",
        "transkrypcja": (
            "[10v]\n"
            "...10mo. Aby Arendarz Skarbowy nie miał impedimentu y dom arendarski wolny był od podwód pod karą dwudziestu grzywien.\n"
            "11mo. Kożuch Grzymałowskiego na potrzebę publiczną zastawiony Magistrat wykupić ma.\n"
            "12mo. O fantach w zastawach przepadłych...\n"
            "13tio. W wniesionej relacji Pinkwasa o imposturę niewinnego Grzymałowskiego... y pisarz miejski niewinnym się okazał...\n"
            "14to. Każdy z Burmistrzów po sześć niedziel rezydencję odprawować ma.\n"
            "15to. Wszystkie punkta dawnej y teraźniejszej elekcji Magistrat do skutku przywodzić powinien..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "24",
        "pagina": "fol. 11r",
        "data_rok": "1709",
        "osoby_i_podmioty": "[Krzysztof Mycielski Komisarz]",
        "kategoria": "Ordynacja miejska (zakończenie)",
        "opis_sprawy": "Zakończenie ordynacji z 1709 r. z rygorem karania urzędników za niedbalstwo oraz własnoręcznym podpisem komisarza Krzysztofa Mycielskiego.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[11.]\n"
            "...pro negligentia w przyszłym da Bóg czasie officiales karani będą... "
            "dla skuteczniejszej tej Elekcji powagi... podpisuję w Kraśniku ut supra.\n"
            "Krzysztof Mycielski [m.p.]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "25",
        "pagina": "fol. 12r",
        "data_rok": "1711",
        "osoby_i_podmioty": "[Tomasz Józef Zamoyski Ordynat na Zamościu]",
        "kategoria": "Elekcja / Prolog ordynacki",
        "opis_sprawy": "Prolog komisarza ekonomicznego z 24 III 1711 r. (wtorek po niedzieli Judica), zjeżdżającego z ramienia ordynata Tomasza Józefa Zamoyskiego w niespokojnych czasach wojny i zamieszania, aby na prośbę pospólstwa przeprowadzić w Kraśniku elekcję nowego Magistratu (ciąg dalszy na fol. 12v).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[12.]\n"
            "Działo się w Kraśniku Feria tertia post Dominicam Judica Quadragesimalem "
            "Millesimo Septingentesimo Undecimo Anno.\n"
            "Jeżeli kiedy to pod czas teraźniejszy niespokojny ciężko przychodzi ludziom prowadzić dobry porządek "
            "tak w Miastach, Miasteczkach iako y Wsiach... dla zamieszania wielkiego niemal na całym świecie... "
            "Jasnie Wielmożnego JMci Pana Thomasa Jozefa Ordynata na Zamościu Zamoyskiego, Grodeckiego, "
            "Knyszyńskiego, Płoskirowskiego etc. Starosty, Pułkownika JKMci Woysk Cudzoziemskich Rzeczypospolitej... "
            "zjechałem tu chcąc w mieście tutejszym... Nowy Magistrat... juxta normam et praxim całej Ordynacji..."
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(records) == 25, f"Oczekiwano 25 rekordow, jest {len(records)}"

with open("main_data_j28_part1.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"OK: Zapisano {len(records)} rekordow do main_data_j28_part1.json")
