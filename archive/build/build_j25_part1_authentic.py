import json

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990171"

scans = [
    {
        "nr_skanu": 1,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "metryka mikrofilmu (początek)",
        "data_rok": "1959",
        "data_szczegolowa": "3 XI 1959",
        "kategoria": "Metryczka początkowa mikrofilmu AP Lublin (nr 110406, dawny tom 14)",
        "osoby_i_podmioty": "Wojewódzkie Archiwum Państwowe w Lublinie; Laboratorium Mikrofilmowe Archiwum Dokumentacji Mechanicznej",
        "kwoty_podatki": "—",
        "opis_pozycji": "Klatka tytułowa mikrofilmu nr 110406 z dnia 3 XI 1959 r., oznaczająca początek reprodukcji tomu 14 Akt Miasta Kraśnika (obecnie sygn. 35/40/0/1/25).",
        "transkrypcja": (
            "WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 14\n"
            "NR MIKROFILMU 110406\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\n"
            "POCZĄTEK\n"
            "DN. 3 M-C 11 ROK 1959 r."
        ),
        "uwagi": "Klatka techniczna mikrofilmu.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 2,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "metryczka akt",
        "data_rok": "1959",
        "data_szczegolowa": "13 IV 1959",
        "kategoria": "Metryczka archiwalna akt (Wzór Nr 1): Księga m. Kraśnika Wójtowska (167 zdjęć)",
        "osoby_i_podmioty": "Wojewódzkie Archiwum Państwowe w Lublinie",
        "kwoty_podatki": "—",
        "opis_pozycji": "Formularz archiwalny przygotowania akt do mikrofilmowania z dnia 13 IV 1959 r.: Księga m. Kraśnika Wójtowska, sygn. archiwalna 14, ilość zdjęć 167, nr książki kontrolnej 110.406.",
        "transkrypcja": (
            "Wojewódzkie Archiwum Państwowe w LUBLINIE ul. Narutowicza 10, tel. 37-18 | Wzór Nr. 1\n"
            "METRYCZKA AKT\n"
            "Wypełnia archiwum\n"
            "1. Nazwa Archiwum: [pieczęć WAP Lublin]\n"
            "2. Nazwa zespołu lub zbioru: Księga m. Kraśnika Wójtowska\n"
            "3. Sygnatura archiwalna: 14\n"
            "4. Data przygotowania akt do mikrofilmowania: 13. IV. 1959 r.\n"
            "5. Ilość zdjęć: 167\n"
            "6. Nr. książki kontrolnej: 110.406"
        ),
        "uwagi": "Metryczka archiwalna poprzedzająca właściwą księgę.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 3,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "karta informacyjna",
        "data_rok": "1959",
        "data_szczegolowa": "1959",
        "kategoria": "Karta informacyjna mikrofilmu: wykaz stron pustych niefilmowanych i wymiary woluminu (29 × 19 cm)",
        "osoby_i_podmioty": "Archiwum Państwowe w Lublinie",
        "kwoty_podatki": "—",
        "opis_pozycji": "Karta informacyjna dla tomu Kraśnik 14: łączna ilość zdjęć 167, wykaz stron pustych niefilmowanych (51v, 52, 54v, 55v, 62), wymiary dokumentu 29 × 19 cm.",
        "transkrypcja": (
            "Kraśnik 14 | [dopis:] r. 2\n"
            "KARTA INFORMACYJNA\n"
            "Łączna ilość zdjęć: 167\n"
            "Wykaz stron pustych niefilmowanych:\n"
            "51v, 52, 54v, 55v, 62,\n"
            "Wymiary dokumentu, obmiar jednostki archiwalnej w cm. wysokość x szerokość: 29 x 19"
        ),
        "uwagi": "Ważna wskazówka kodykologiczna przy sprawdzaniu ciągłości foliacji księgi.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 4,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "okładka przednia",
        "data_rok": "1689–1690",
        "data_szczegolowa": "1689–1690",
        "kategoria": "Okładka przednia woluminu: Księga wójtowska miasta Kraśnika 1689–1690 Nr 14",
        "osoby_i_podmioty": "Sąd Wójtowski Miasta Kraśnika",
        "kwoty_podatki": "—",
        "opis_pozycji": "Kartonowa okładka ochronna woluminu z tytułem rękopiśmiennym z epoki/XIX w.: 'Księga wójtowska miasta Kraśnika 1689–1690 Nr 14'.",
        "transkrypcja": (
            "Księga wójtowska\n"
            "miasta Kraśnika\n"
            "1689–1690\n"
            "Nr 14"
        ),
        "uwagi": "Okładka zewnętrzna księgi.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 5,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "karta tytułowa",
        "data_rok": "1689",
        "data_szczegolowa": "1689",
        "kategoria": "Ozdobna karta tytułowa: Promptuarium Causarum et Inscriptionum za wójta Walentego Floriana Janaszkiewicza",
        "osoby_i_podmioty": "Walenty Florian Janaszkiewicz (wójt i sędzia ordynaryjny); Paweł Słomkowski (senior ławników); Stanisław Solecki (ławnik); Stanisław Skurzkiewicz [Skurkiewicz?] (ławnik); Tomasz Paszkowicz [Paszkovic?] (ławnik)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Oryginalna ozdobna karta tytułowa z 1689 r. ('Promptuarium Causarum & Inscriptionum coram Iudicio Aduocatali & Scabinali Iurato Crasnicensi peragi solitarum') wymieniająca prezydenta sądu wójta Walentego Floriana Janaszkiewicza oraz zasiadających ławników przysięgłych: Pawła Słomkowskiego seniora, Stanisława Soleckiego, Stanisława Skurzkiewicza i Tomasza Paszkowicza.",
        "transkrypcja": (
            "Nr 14\n"
            "PROMPTVARIUM\n"
            "Causarum & Inscriptionum coram Iudicio\n"
            "Aduocatali & Scabinali Iurato Cras[nicensi]\n"
            "peragi solitar[um] [dopisek atramentem:] Nr onucen A 465 [?]\n"
            "Spectabili ac Famato Dno Valentino Floriano [Janaszkiewicz]\n"
            "Aduocato et Iudici Ordinario Praesidente.\n"
            "Assidentibus\n"
            "Famatis Viris Paulo Słomkowski Seniore,\n"
            "Stanislao Solecki, Stanislao Skurzkiewicz [Skurkiewicz?],\n"
            "Thoma Paszkowicz [Paszkovic?], ... Scabinis Juratis\n"
            "in officio ordinario Casimiro [?] ...\n"
            "Crasnicen[si] A[nn]o D[omi]ni 1689."
        ),
        "uwagi": "Karta tytułowa mocno przetarta w dolnej części.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 6,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 1r (pag. 1)",
        "data_rok": "1689",
        "data_szczegolowa": "10 I 1689 (Feria Secunda post Festum S. Trium Regum)",
        "kategoria": "Otwarcie księgi wójtowskiej na rok 1689 (Novus Annus Domini 1689); skład sądu i sprawa Paszkowskiej z Janem Lisem",
        "osoby_i_podmioty": "Walenty Florian Janaszkiewicz (wójt i sędzia ordynaryjny); Paweł Słomkowski (senior ławników); Stanisław Solecki (ławnik); Stanisław Skurzkiewicz (ławnik); Stanisław Grymuza (ławnik); Szymon Kosiński (rajca rezydent); Jan Barankiewicz (rajca rezydent); P. Paszkowska; Jan Lis; Sado",
        "kwoty_podatki": "—",
        "opis_pozycji": "Uroczyste otwarcie nowego roku sądowego 1689 ('Novus Annus Domini 1689. Utinam feliciter et prospere inchoatur'). Sesja sądu wójtowsko-ławniczego z 10 I 1689 r. w składzie: wójt Walenty Florian Janaszkiewicz, senior ławników Paweł Słomkowski, ławnicy Stanisław Solecki, Stanisław Skurzkiewicz, Stanisław Grymuza oraz rajcy rezydenci Szymon Kosiński i Jan Barankiewicz. U dołu zapisek sprawy P. Paszkowskiej przeciw Janowi Lisowi i jego wspólnikowi.",
        "transkrypcja": (
            "NOVUS\n"
            "ANNUS DOMINI\n"
            "1.6.8.9.\n"
            "Utinam feliciter & prospere inchoatur.\n"
            "Actum Crasnicii coram Iudicio Bannito Aduocatali et Scabinali legitime celebrato per Famatum Dnum Valentinum Florianum Janaszkiewicz Aduocatum & Iudicem Ordinarium Crasnicen[sem] & per Famatos Paulum Słomkowski Seniorem Scabinum, Stanislaum Solecki, Stanislaum Skurzkiewicz Scabinos Juratos, praesen[tibus] Famatis Stanislao Grymuza Scabino, sub Residente Simone Kosiński & Ioanne Barankiewicz Consulibus Crasnicen[sibus] Feria Secunda post Festum Sanctorum Trium Regum Proxima 1689 [10 I 1689].\n"
            "P. Paszkowska ct. Ioannem Lis & Consortem eius atq[ue] Sado..."
        ),
        "uwagi": "Paginacja 1; początek właściwych wpisów księgi z 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 7,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 1v",
        "data_rok": "1689",
        "data_szczegolowa": "21 I 1689 (die 21ma Januarii 1689)",
        "kategoria": "Dekret kompromisarski w sporze sukcesyjnym P. Paszkowskiej z Janem Lisem i Sado o rolę w Budzyniu po Tomaszowej i Serafinie Świdniku",
        "osoby_i_podmioty": "P. Paszkowska; Jan Lis; Sado (Sado Świdnik?); Tomasz Świdnik (zm.); Serafina Świdnikowa (zm.); Kazimierz Paszkowski (ojciec aktorki); Wawrzyniec (stryj aktorki, rajca kraśnicki); Stanisław Kępa (zm.); Zofia Kępina (zm.); Stanisław Grymuza (kompromisarz); Paweł Słomkowski (ławnik, kompromisarz); Franciszek Opalski (pisarz kraśnicki)",
        "kwoty_podatki": "12 zł / czynsze i podatki budzyńskie",
        "opis_pozycji": "Obszerny dekret kompromisarski z 21 I 1689 r. w wieloletnim sporze granicznym i spadkowym między Paszkowską (córką Kazimierza Paszkowskiego, bratanicą rajcy Wawrzyńca) a Janem Lisem i Sado o ćwierć roli w Budzyniu po zmarłych Tomaszu Świdniku i jego żonie Serafinie (wzmianka o zapisie z 1632 r. oraz bracie Tomasza Stanisławie Kępie z żoną Zofią). Kompromisarze ze strony Paszkowskiej (Stanisław Grymuza) i Lisa/Sado (Paweł Słomkowski) oraz pisarz Franciszek Opalski doprowadzili do ugody: Lis i Sado pozostają na roli i w domu w Budzyniu, przyjmując Paszkowską do zgody i zrzekając się wzajemnych pretensji.",
        "transkrypcja": (
            "Inter Paszkowska & Lis ac Sado Compromissinale Decretum.\n"
            "Ad off[iciu]m et Acta praesen[tia] H. Ioannes Lis Vladavin[us?] de Villa Budzyń obediens ad off[iciu]m Decretum Compromissinale inter se et P. Paszkowska... cuius tenor talis:\n"
            "Między sławetnym Janem Lisem, Władysławem [?] Budzyńskim y Sado Świdnikiem na stronie iedney a między sławetną Panią Paszkowską, córką niegdyś Tomasza y Serafiny Świdników... o sukcesyą po niegdyś Tomaszu Świdniku y Serafinie Świdnikowey z iedney strony a Sławetney Paszkowskiey, córce niegdyś Sławetnego Kazimierza Paszkowskiego W. C. pierwszego małżeństwa, a teraz z powtórnego małżeństwa dzieci... przez kompromisarzy Stanisława Grymuzę z iedney strony a Pawła Słomkowskiego z drugiey strony, przy Franciszku Opalskim Pisarzu Kraśnickim... Wzmianka o zapisie z roku 1632... Nieboszczyk Tomasz Świdnik a brat rodzony Zofiey Kępowey... Strony obie kontentowały się y tę zgodę dobrowolnie przyjęły... Działo się w Budzyniu u domu... die 21ma Januarii 1689. Stanisław Grymuza, Paweł Słomkowski, Franciszek Marcin Opalski Pisarz."
        ),
        "uwagi": "Na skanie #8 znajduje się dublet fotograficzny tej samej karty (fol. 1v).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 8,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 1v (dublet fotograficzny skanu #7)",
        "data_rok": "1689",
        "data_szczegolowa": "21 I 1689",
        "kategoria": "Dublet mikrofilmowy karty fol. 1v: Dekret kompromisarski Paszkowskiej z Janem Lisem i Sado",
        "osoby_i_podmioty": "P. Paszkowska; Jan Lis; Sado; Stanisław Grymuza; Paweł Słomkowski; Franciszek Opalski",
        "kwoty_podatki": "—",
        "opis_pozycji": "Druga klatka fotograficzna tej samej karty fol. 1v co skan #7 (dekret kompromisarski z 21 I 1689 r. między Paszkowską a Janem Lisem i Sado z Budzynia). Dublet techniczny mikrofilmu.",
        "transkrypcja": (
            "[Dublet fotograficzny karty fol. 1v — pełna treść tożsama ze skanem #7]:\n"
            "Inter Paszkowska & Lis ac Sado Compromissinale Decretum.\n"
            "... Działo się w Budzyniu die 21ma Januarii 1689. Stanisław Grymuza, Paweł Słomkowski, Franciszek Marcin Opalski Pisarz."
        ),
        "uwagi": "Klatka podwójna (dublet mikrofilmu nr 110406) powtarzająca skan #7.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 9,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 2r (pag. 2)",
        "data_rok": "1689",
        "data_szczegolowa": "12–14 I 1689 (Feria 4ta et 6ta post Festum S. Trium Regum)",
        "kategoria": "Dekret Majera Lejbowicza przeciw Stanisławowi Skurzkiewiczowi o długi; dylacja Jakuba Lisa z Ewą Moszczyńską i Wojciechem Łapczyńskim o dwie świnie",
        "osoby_i_podmioty": "Majer Lejbowicz [Wydor Lejbowicz?] (niewierny); Stanisław Skurzkiewicz (ławnik); Jakub Lis; Ewa Moszczyńska [Moszczykówna?]; Kielianka (zm.); Wojciech Łapczyński [Łęcki?]",
        "kwoty_podatki": "20 zł; 36 zł; 16 zł (razem długi z karty)",
        "opis_pozycji": "1) Sesja z 12 I 1689 r.: wyrok w sprawie Niewiernego Majera Lejbowicza przeciw sławetnemu Stanisławowi Skurzkiewiczowi o dług z karty (20 zł na św. Tomasza, 36 zł na Trzy Króle i 16 zł pożyczonych; nakaz spłaty 16 zł w ciągu 2 tygodni). 2) Sprawa Jakuba Lisa przeciw Ewie Moszczyńskiej o pozew o nieboszczykę Kieliankę (dylacja do niedzieli). 3) Sesja z 14 I 1689 r.: sprawa Jakuba Lisa przeciw Wojciechowi Łapczyńskiemu o zabranie dwóch świń w szkodzie w pszenicy (dylacja do soboty).",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Iurato Crasnicen[si] plenis Famatis Proconsule cu[m] Consulibus Crasnicen[sibus] Feria Quarta post Festum S. Trium Regum p[ro]x[ima] 1689 [12 I 1689].\n"
            "Inter Infidum Wydor Lejbowicz [Majer Lejbowicz?] ct. Fam. Stanislaum Skurzkiewicz.\n"
            "Skarżył się aktor na pozwanego że on długu na kartę rączkę napisany dług... miał wypłacić to iest na ś. Tomasz zł 20 na Trzy Króle zł 36, a w tem długu nie wypłacił tylko złotych 20 a reszty na ś. Tomasza zł 20 a na Trzy Króle złotych dwadzieścia... co uczyni złotych szesnaście. Sąd tedy uważywszy takową kartę... nakazuie aby pozwany te zł 16 aktorowi oddał za niedziel dwie...\n"
            "Inter H. Iacobum Lis & Consortem eius ct. H. Euam Moszczykówną [Moszczyńską?].\n"
            "W sprawie między aktorem a pozwaną a to o tych... po nieboszczyce Kieliance... Sąd daie dylacyą do niedziel dwóch.\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta post Festum SS. Trium Regum p[ro]x[ima] 1689 [14 I 1689].\n"
            "Inter H. Iacobum Lis Actorem ct. H. Albertum Łapczyński [Łęcki?]...\n"
            "Skarżył się aktor na pozwanego że on mu wziął dwie świnie... Sąd daie dylacyą do soboty blisko przyszłey."
        ),
        "uwagi": "Paginacja 2; skan zawiera kontynuację sprawy Kielianki znanej z J24 (1682).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 10,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 2v",
        "data_rok": "1689",
        "data_szczegolowa": "19–20 I 1689 (Feria Quarta in die Festi S. Fabiani et Sebastiani)",
        "kategoria": "Pozwy ks. Walentego Malaczewskiego o czynsze roczne; sprawa Wojciecha Tokarczyka z Paluchową; Paweł Łożeński przeciw Marcinowi Siennickiemu",
        "osoby_i_podmioty": "ks. Walenty Malaczewski [Malarz?]; Stanisław Łakowski; Adam Bęzik; Wojciech Wardęga; Anna Tokarzowa; Agnieszka Zarzecka; Marcin Siennicki [Siewnicki?]; Wojciech Tokarczyk; Jakub Smosnowski (zm.); Paluchowa; Paweł Łożeński [Łosieński?]; Maryna Jankowa alias Kraśnicka; Andrzej Pieniążek [Pieniżek?]; Więczeszyn [Wierzeszyn?]",
        "kwoty_podatki": "czynsz roczny; 13 zł",
        "opis_pozycji": "1) Wpisy kontumacyjne z instancji ks. Walentego Malaczewskiego [Malarza?] o zaległy czynsz roczny przeciw Stanisławowi Łakowskiemu, Adamowi Bęzikowi, Wojciechowi Wardędze, Annie Tokarzowej, Agnieszce Zarzeckiej i Marcinowi Siennickiemu (na mocy rezygnacji z 21 I 1689). 2) Sesja w dzień św. Fabiana i Sebastiana (19/20 I 1689 r.): sprawa Wojciecha Tokarczyka zięcia śp. Jakuba Smosnowskiego przeciw Paluchowej o dwie ćwierci żyta bez słomy. 3) Kontumacja Pawła Łożeńskiego w imieniu Maryny Jankowej alias Kraśnickiej przeciw Marcinowi Siennickiemu o 13 zł. 4) Sprawa Andrzeja Pieniążka z instancji Więczeszyna.",
        "transkrypcja": (
            "Ex instantia Ad. Rnd. Malaczewski [Malarz?] Dni Praesb[iteri] r[aci]one Censuum.\n"
            "H. Stanislaus Łakowski, Adamus Bęzik, Albertus Wardęga... post oblatam primam... condemnati in quorum contumaciam decernitur executio tam de persona quam de bonis.\n"
            "Similiter Anna Tokarzowa et Agnes Zarzecka ex parte eiusdem Censuum... Marcinus Siennicki [Siewnicki?]...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta in die Festi S. Fabiani et Sebastiani 1689 [20 I 1689].\n"
            "Inter H. Albertum Tokarczyk ct. H. Paluchowa.\n"
            "Skarżył się aktor Wojciech Tokarczyk zięć nieboszczyka sławetnego Jakuba Smosnowskiego na pozwaną Paluchową że ona została winna iako iey brat nieb. rzekł... o dwie ćwierci żyta bez słomy...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Jurato.\n"
            "H. Paulus Łosieński [Łożeński?] ex parte H. Marynae Jankowa als Kraśnicka ct. Marcinum Siennicki contumax... o zł 13...\n"
            "H. Andreas Pieniżek [Pieniążek?] ex instantia H. Więczeszyn [Wierzeszyn?]..."
        ),
        "uwagi": "Liczne egzekucje czynszowe na rzecz kościoła/prebendy.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 11,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 3r (pag. 3)",
        "data_rok": "1689",
        "data_szczegolowa": "29 I – 4 II 1689",
        "kategoria": "Sprawy o pobicie: Ewa Łuszczyńska i Jakub Lis przeciw Łabęckim; Jadwiga Piekarska przeciw Wojciechowi Cudakowi; skarga Ewy Rączkowej przeciw Bartłomiejowi Dudkowi; Wawrzyniec Bieliński przeciw Bartłomiejowi Rodzonkowi",
        "osoby_i_podmioty": "Ewa Łuszczyńska; Jakub Lis; Łabęcki [Łabędka?]; Grzegorz Wolak; Maryna Dziewiątczyna [Dziewiątkówna?]; Jadwiga Piekarska [Pietrzak?]; Wojciech Cudak [Dudek?]; Ewa Katarzyna Rączkowa (żona Jana); Jan Rączka; Bartłomiej Dudek; Wawrzyniec Bieliński [Reliński?]; Bartłomiej Rodzonek",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Oświadczenie gotowości Ewy Łuszczyńskiej i Jakuba Lisa przeciw Łabęckim. 2) Kontumacja Grzegorza Wolaka z instancji Maryny Dziewiątczyny. 3) Sprawa Jadwigi Piekarskiej przeciw Wojciechowi Cudakowi o pobicie żony w domu (dylacja do piątku). 4) Sesja z 29 I 1689 r.: skarga Ewy Katarzyny żony Jana Rączki przeciw Bartłomiejowi Dudkowi o napaść i pobicie kijem dębowym nad uchem. 5) Sesja z 4 II 1689 r.: skarga Wawrzyńca Bielińskiego z żoną przeciw Bartłomiejowi Rodzonkowi o pobicie żony w polu.",
        "transkrypcja": (
            "H. Eua Łuszczyńska & Iacobus Lis eius Diligentia...\n"
            "H. Gregorius Wolak ex instantia H. Marynae Dziewiątczyna [Dziewiątkówna?]...\n"
            "Inter Infidum... [H. Jadwiga Piekarska?] ct. H. Albertum Cudak [Dudek?]. Skarżył się aktor na pozwanego że on żonę iego pobił w domu...\n"
            "Actum Crasnicii coram Officio Aduocatali et Scabinali Iurato Sabbato post Festum Conversionis S. Pauli Apostoli p[ro]x[ima] 1689 [29 I 1689].\n"
            "Do Urzędu SS. oblicznie przyszedszy Ewa Katarzyna uczciwego Jana Rączki żona z przytomnością męża swego pomienionego... protestowała przeciwko Bartłomiejowi Dudkowi o to iż on dnia dzisieyszego... przyszedłszy na podwórze z kijem dębowym... porwał za głowę... bił...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Iurato Feria Sexta post Festum Purificationis B. V. Mariae p[ro]x[ima] 1689 [4 II 1689].\n"
            "Inter H. Laurentium Bieliński [Reliński?] & Consortem eius ct. H. Bartholomaeum Rodzonek...\n"
            "Skarżył się aktor na pozwanego że on mu żonę pobił na polu..."
        ),
        "uwagi": "Paginacja 3; seria spraw kryminalno-obyczajowych z przełomu stycznia i lutego 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 12,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 3v",
        "data_rok": "1689",
        "data_szczegolowa": "4–5 II 1689 (Sabbato post Festum Purificationis BMV)",
        "kategoria": "Dokończenie sprawy Bielińskiego z Rodzonkiem; sprawa i dekret Józefa Sobóla z Tomaszem Feleyczykiem o szkodę w bydle i siekierę",
        "osoby_i_podmioty": "Wawrzyniec Bieliński [Reliński?]; Bartłomiej Rodzonek; Józef Soból [Kobylski?]; Tomasz Feleyczyk [Felenko?]; Jan Soból; Łukasz Feley",
        "kwoty_podatki": "9 zł",
        "opis_pozycji": "1) Dokończenie sprawy Wawrzyńca Bielińskiego z Bartłomiejem Rodzonkiem. 2) Sprawa Józefa Sobóla z żoną Agnieszki przeciw Tomaszowi Feleyczykowi o szkodę w bydle i zabraną siekierę (sąd nakazuje przysięgę na piątek). 3) Sesja z 5 II 1689 r.: wykonanie dekretu — Agnieszka Sobólowa z mężem Janem Sobólem staje do przysięgi przeciw Tomaszowi Feleyczykowi, a ten od przysięgi uwalnia, po czym sąd nakazuje Sobólowi oddać siekierę i zapłacić 9 zł długu Łukaszowi Feleyowi.",
        "transkrypcja": (
            "[ciąg dalszy sprawy Bieliński vs Rodzonek]: ...miedzy sobą sprawą... na piątek blisko przyszły...\n"
            "Inter H. Iosephum Soból [Kobylski?] & Filiam eius Agnetem ct. H. Thomam Feleyczyk [Felenko?].\n"
            "W sprawie miedzy Sobólem a synem jego z iedney a Tomaszem Feleyczykiem pozwanym o to iż on szkodę... w bydle... siekierę... Sąd nakazuie przysięgę na piątek...\n"
            "Actum Crasnicii Sabbato post Festum Purificationis B. Mariae p[ro]x[ima] 1689 [5 II 1689].\n"
            "Continuatio Decreti inter H. Soból & Thomam Feleyczyk.\n"
            "Na terminie dzisieyszym z dekretu do przysięgi Agnieszka Sobólowa nakazana stawiwszy się oblicznie... od przysięgi iest uwolniona... Sąd nakazuie aby siekierę oddał y złotych dziewięć Łukaszowi Feleyowi..."
        ),
        "uwagi": "Wyrok wykonawczy z 5 II 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 13,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 4r (pag. 4)",
        "data_rok": "1689",
        "data_szczegolowa": "7 II 1689 (Feria Secunda post Festum Purificationis BMV)",
        "kategoria": "Uroczysta Elekcja Magistratu Kraśnickiego na rok 1689 w domu Macieja Pilaszkiewicza (komisarze ordynata Marcina Zamoyskiego)",
        "osoby_i_podmioty": "Maciej Pilaszkiewicz (starszy burmistrz); Marcin Zamoyski (ordynat, kasztelan lwowski); Jakub Michał Łętowski (komisarz ordynata); Franciszek Zaborowski (komisarz ordynata); Szymon Kosiński (rajca rezydent); Jan Barankiewicz (rajca rezydent); Stanisław Grymuza (rajca); Grzegorz Gucki (rajca); Walenty Florian Janaszkiewicz (wójt i sędzia ordynaryjny); Paweł Słomkowski (ławnik); Stanisław Solecki (ławnik); Stanisław Skurzkiewicz (ławnik); Tomasz Paszkowicz (ławnik); Jan Węgrzynowicz (przysięgły/egzekutor); Tomasz Dębicki [Żebikowicz?] (przysięgły)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Uroczysta elekcja całego magistratu miasta Kraśnika z dnia 7 II 1689 r. odbyta w domu starszego burmistrza Macieja Pilaszkiewicza przez komisarzy ordynata Marcina Zamoyskiego (kasztelana lwowskiego) — Jakuba Michała Łętowskiego i Franciszka Zaborowskiego. Wybrano i zatwierdzono: rajców rezydentów Szymona Kosińskiego i Jana Barankiewicza oraz rajców Stanisława Grymuzę i Grzegorza Guckiego; wójtem potwierdzono Walentego Floriana Janaszkiewicza; ławnikami zostali Paweł Słomkowski, Stanisław Solecki, Stanisław Skurzkiewicz i Tomasz Paszkowicz; egzekutorami/urzędnikami publicznymi Jan Węgrzynowicz i Tomasz Dębicki.",
        "transkrypcja": (
            "ELECTIO SOLENNIS\n"
            "Totius Magistratus Civilis Crasniensis in Domo Famati Mathiae Pilaszkiewicz Consulis Antiqui Crasnicen[sis] Feria Secunda post Festum Purificationis Beatae Mariae p[ro]x[ima] 1689 [7 II 1689].\n"
            "Et in primis.\n"
            "Ex Brachio Ill[ustrissi]mi et Magn[ifi]ci Dni Dni Mart[ini] de Zamoście Zamoyski Castellani Leopolien[sis]... Gnosi Dni Iacobus Michael Łętowski et Franciscus Zaborowski elegerunt & constituerunt duos Consules Residentes uidelicet Famatum Simonem Kosiński & Ioannem Barankiewicz.\n"
            "Spectabilis uero Aduocatus cum sua Sede Iudiciaria ac tota Communitas elegerunt & constituerunt Famatum Stanislaum Grymuza Consulem, qui quidem tres Electi adsciuerunt sibi Quartum Consulem Residentem Famatum Gregorium Gucki.\n"
            "Aduocatum uero Spectabilem ac Famatum Valentinum Janaszkiewicz Iudicem Ordinarium ex Brachio confirmauerunt...\n"
            "Scabini autem Antiqui uidelicet FF. Paulus Słomkowski, Stanislaus Solecki, Stanislaus Skurzkiewicz... pro completo numero Thomas Paszkowicz est electus.\n"
            "Ad Exactiones publicas iuratas F. Ioannes Węgrzynowicz et Thomas Dębicki [Żebikowicz?] confirmati sunt..."
        ),
        "uwagi": "Paginacja 4; kluczowy akt ustrojowy Jednostki 25 — pełna obsada władz miejskich Kraśnika na rok 1689.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 14,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 4v",
        "data_rok": "1689",
        "data_szczegolowa": "7 II 1689",
        "kategoria": "Dokończenie elekcji 1689 r.: przysiężny asesor Szymon Różański, skarbnik Stanisław Grymuza oraz starsi cechowi (Archimagni)",
        "osoby_i_podmioty": "Szymon Różański [Kosiński?] (asesor); Stanisław Grymuza (rajca i skarbnik); Stanisław Solecki (cechmistrz szewców); Tomasz Paszkowicz (cechmistrz kuśnierzy/sukienników); Paweł Słomkowski (cechmistrz kowali); Stanisław Skurzkiewicz (cechmistrz tkaczy); Stanisław Skubiewicz (cechmistrz krawców)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Druga część protokołu elekcji z 7 II 1689 r.: zatwierdzenie asesora Szymona Różańskiego [Kosińskiego?], przekazanie kluczy do skarbu miejskiego Stanisławowi Grymuzie oraz wybór starszych cechowych (Archimagni): szewców (Sutorum) — Stanisław Solecki, kuśnierzy (Pellionum) — Tomasz Paszkowicz, kowali (Fabrorum) — Paweł Słomkowski, tkaczy (Textorum) — Stanisław Skurzkiewicz, krawców (Sartorum) — Stanisław Skubiewicz.",
        "transkrypcja": (
            "In Assessorem ad Iudicia Publica S. Simonem Różański [Kosiński?]...\n"
            "Absolata itaq[ue] Electione Famatus Stanislaus Grymuza Officium Proconsulatus una cu[m] Thesauri clauis suscepit...\n"
            "Archimagni:\n"
            "Sutorum: F. Stanislaus Solecki Scabinus\n"
            "Pellionum: F. Thomas Paszkowicz Scabinus\n"
            "Fabrorum: F. Paulus Słomkowski Scabinus\n"
            "Textorum: F. Stanislaus Skurzkiewicz\n"
            "Sartorum: F. Stanislaus Skubiewicz ad contubernio Pellionum admissus est et addictus."
        ),
        "uwagi": "Pełna lista cechmistrzów kraśnickich na 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 15,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 5r (pag. 5)",
        "data_rok": "1689",
        "data_szczegolowa": "22–25 II 1689 (Feria 3tia Carnis Privii et Feria 6ta in crastino S. Mathiae)",
        "kategoria": "Protestacja Wojciecha Krawczyka przeciw Stanisławowi Kłopocie i Reginie Adamiakowej o napaść w kościele; obdukcja Tomasza Dudkowicza pobitego przez Annę Łakowską w łaźni",
        "osoby_i_podmioty": "Wojciech Krawczyk (sławetny); Anna (żona Wojciecha Krawczyka); Stanisław Kłopota [Kłopot?]; Regina Adamiakowa [Adamowska?]; Tomasz Dudkowicz (szewc); Stanisław Skurzkiewicz (ławnik, deputowany); Paweł Słomkowski (ławnik, deputowany); Anna Łakowska",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sesja z 22 II 1689 r. (ostatki): skarga sławetnego Wojciecha Krawczyka i jego żony Anny przeciw Stanisławowi Kłopocie i Reginie Adamiakowej o napaść w kościele, szarpanie za głowę i znieważenie słowne. 2) Sesja z 25 II 1689 r.: skarga uczciwego Tomasza Dudkowicza szewca oraz wizja ran (deputowani ławnicy Stanisław Skurzkiewicz i Paweł Słomkowski) z pobicia w łaźni przez Annę Łakowską (rany na lewym oku i podbite palce).",
        "transkrypcja": (
            "Actum Crasnicii coram Officio Aduocatali et Scabinali Feria Tertia Carnis Privii 1689 [22 II 1689].\n"
            "Do Urzędu SS. oblicznie przyszedłszy Sławetny Wojciech Krawczyk z Anną małżonką swoją... protestowali przeciwko Stanisławowi Kłopocie [Kłopotowi?] y Reginie sławetnego Adamowskiego [Adamiakowej?] żonie... że oney dnia dzisieyszego przyszedłszy do kościoła... porwali ią za głowę... słowa nieuczciwe wołali...\n"
            "Actum Crasnicii coram Officio Aduocatali et Scabinali Feria Sexta in crastino Festi S. Mathiae Ap[osto]li 1689 [25 II 1689].\n"
            "Do Urzędu SS. oblicznie przyszedłszy uczciwy Tomasz Dudkowicz Szewc z miasta Kraśnika... żałował na Annę Łakowską... Deputowani byli od Urzędu Stanisław Skurzkiewicz y Paweł Słomkowski przysięgli... widzieli... lewe oko krwią zaszłe..."
        ),
        "uwagi": "Paginacja 5.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 16,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 5v",
        "data_rok": "1689",
        "data_szczegolowa": "25 II 1689",
        "kategoria": "Inkwizycja w sprawie Kłopoty przeciw Tomaszowi Dudkowi (Marcin Piekła, Jędrzej Kucharski); sprawy Charchały, Stanisławczyka i Soleckiego z Janaszkiewiczem",
        "osoby_i_podmioty": "Kłopota; Tomasz Dudek [Dudkowicz?]; Marcin Piekła [Pukła?] (świadek); Jędrzej Kucharski (świadek); Stanisław Krawczyk; Jan Charchała [Charchut?]; Piotr Stanisławczyk; Stanisław Solecki; Wojciech Janaszkiewicz",
        "kwoty_podatki": "3 zł 15 gr (zapis w sprawie Krawczyka)",
        "opis_pozycji": "1) Zeznania świadków na rzecz Kłopoty przeciw Tomaszowi Dudkowi (Marcin Piekła i Jędrzej Kucharski o awanturze przy piecu i rzucaniu drew). 2) Sprawa Stanisława Krawczyka przeciw Janowi Charchale i Tomaszowi Dudkowi (dylacja do piątku). 3) Sprawa Stanisława Krawczyka przeciw Piotrowi Stanisławczykowi o 3 zł 15 gr (dylacja do soboty). 4) Sprawa Stanisława Soleckiego przeciw Wojciechowi Janaszkiewiczowi o zniewagę na sądzie.",
        "transkrypcja": (
            "Testimonium ex parte Kłopota ct. H. Thomam Dudek.\n"
            "1 Testis H. Marcinus Piekła [Pukła?]... zeznał żem widział iak Dudek przyszedł do izby...\n"
            "2 Testis H. Andreas Kucharski... też słyszał...\n"
            "Inter H. Krawczyk cum H. Ioanne Charchała [Charchut?] & H. Thoma Dudek.\n"
            "W sprawie o pobicie... Sąd daie dylacyą do piątku...\n"
            "Inter F. Stanislaum Krawczyk ct. H. Petrum Stanisławczyk.\n"
            "Skarżył się aktor na pozwanego o zł 3 gr 15...\n"
            "Inter F. Stanislaum Solecki ct. F. Albertum Janaszkiewicz.\n"
            "W sprawie o zniewagę..."
        ),
        "uwagi": "Kontynuacja sesji z 25 II 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 17,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 6r (pag. 6)",
        "data_rok": "1689",
        "data_szczegolowa": "25 II – 2 III 1689 (Feria Quarta post Dominicam Invocavit)",
        "kategoria": "Sprawa Janaszkiewicza z Dudkiem; inkwizycja z instancji Jakubowej Kukliny przeciw Janaszkiewiczowi (Wojciech Łakowski, Stanisław Skubisz)",
        "osoby_i_podmioty": "Wojciech Janaszkiewicz; Józef Dudek [Soból?]; Jakubowa Kuklina; syn Kukliny; Wojciech Łakowski [Lisiecki?] (świadek); Stanisław Skubisz (świadek); Łukaszkiewicz",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sprawa Wojciecha Janaszkiewicza przeciw Józefowi Dudkowi o zniewagę w domu nieboszczki Katarzyny Żydówki. 2) Sesja z 2 III 1689 r.: zeznania świadków na instancję Jakubowej Kukliny i jej syna przeciw Janaszkiewiczowi o bójkę i obelgi (1. Wojciech Łakowski, 2. Stanisław Skubisz).",
        "transkrypcja": (
            "Inter F. Albertum Janaszkiewicz ct. H. Iosephum Dudek [Soból?] et alegiram...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta post Dominicam Invocavit Quadrages[imalis] 1689 [2 III 1689].\n"
            "Testimonium ex parte H. Kuklina et Filii eius ct. Janaszkiewicz.\n"
            "1 Testis H. Albertus Łakowski [Lisiecki?] A. H. aetatis... zeznał: wszedłem w ten dzień do Łukaszkiewicza... przyszedł Janaszkiewicz z żoną... bił Kuklinę...\n"
            "2 Testis Stanislaus Skubisz... zeznał żem widział iak Janaszkiewicz porwał Kuklinę za włosy..."
        ),
        "uwagi": "Paginacja 6.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 18,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 6v",
        "data_rok": "1689",
        "data_szczegolowa": "2 III 1689",
        "kategoria": "Dokończenie inkwizycji Jakubowej Kukliny (Anna Łakowska, Zofia Żurowska, Anna Rożkowa, Franciszek Słotwiński); pozew Janaszkiewicza z Kukliną i Sobólem",
        "osoby_i_podmioty": "Anna Łakowska (świadek); Zofia Żurowska (świadek); Anna Stanisławowa Rożkowa (świadek); Franciszek Słotwiński (świadek); Wojciech Janaszkiewicz; Jakubowa Kuklina; Soból",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dalszy ciąg inkwizycji na instancję Jakubowej Kukliny: zeznania 3. świadka Anny Łakowskiej, 4. świadka Zofii Żurowskiej, 5. świadka Anny Stanisławowej Rożkowej oraz 6. świadka Franciszka Słotwińskiego (szczegółowy opis szarpaniny na ulicy przed domem i w sklepie). 2) Odroczenie sprawy Janaszkiewicza z Kukliną i Sobólem na tydzień.",
        "transkrypcja": (
            "3 Testis H. Anna Łakowska ex parte H. Kuklina... zeznała...\n"
            "4 Testis H. Zofia Żurowska ex parte Kuklina... zeznała żem szła z kościoła...\n"
            "5 Testis H. Anna Stanislai Rożkowa... similia recognouit...\n"
            "6 Testis H. Franciscus Słotwiński... zeznał żem był u Szewca y słyszałem krzyk na ulicy... Janaszkiewicz z żoną wybiegł na Kuklinę...\n"
            "Inter Janaszkiewicz ct. Kuklina ac Soból.\n"
            "Ponieważ strony nie gotowe... Sąd odkłada do tygodnia..."
        ),
        "uwagi": "Sześciu świadków w sprawie sąsiedzkiej bójki.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 19,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 7r (pag. 7)",
        "data_rok": "1689",
        "data_szczegolowa": "2–7 III 1689 (Feria Secunda post Dominicam Reminiscere)",
        "kategoria": "Sprawy o pobicie i długi: Rzeźnik przeciw Laskowiczowi; Janaszkiewicz z Kukliną i Sobólem; Pliszka przeciw Babiarczykowi; Paszyka przeciw Laskowiczowi; Adam Pilaszkiewicz przeciw Stanisławowi Skurzkiewiczowi o 13 zł",
        "osoby_i_podmioty": "Szymon Rzeźnik [Kuchta?]; Tomasz Laskowicz; Wojciech Janaszkiewicz; Jakubowa Kuklina; Soból; Maciej Pliszka [Plinga?]; Stanisław Babiarczyk; Stanisław Paszyka; Adam Pilaszkiewicz; Stanisław Skurzkiewicz",
        "kwoty_podatki": "13 zł (z karty)",
        "opis_pozycji": "1) Sprawa Szymona Rzeźnika przeciw Tomaszowi Laskowiczowi o zniewagę (dylacja do poniedziałku). 2) Sesja z 7 III 1689 r.: sprawa Wojciecha Janaszkiewicza przeciw Jakubowej Kuklinie i Sobólowi o obelgę 'złodziej'. 3) Sprawa Macieja Pliszki przeciw Stanisławowi Babiarczykowi o napaść. 4) Sprawa Stanisława Paszyki przeciw Tomaszowi Laskowiczowi o zniewagę i pobicie żony. 5) Sprawa Adama Pilaszkiewicza przeciw Stanisławowi Skurzkiewiczowi o 13 zł z karty (dylacja do poniedziałku).",
        "transkrypcja": (
            "Inter H. Rzeźnik [Kuchta?] ct. H. Thomam Laskowicz.\n"
            "W sprawie między aktorem a pozwanym... Sąd daie dylacyą do poniedziałku...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda post Dominicam Reminiscere Quadrages[imalis] 1689 [7 III 1689].\n"
            "F. Albertus Janaszkiewicz ct. H. Kuklina et Soból.\n"
            "Do Urzędu y Akt SS. przyszedłszy F. Wojciech Janaszkiewicz...\n"
            "Inter H. Mathiam Plinga [Pliszka?] ct. H. Stanislaum Babiarczyk.\n"
            "Inter H. Stanislaum Paszyka ct. H. Thomam Laskowicz...\n"
            "Inter F. Adamum Pilaszkiewicz ct. F. Stanislaum Skurzkiewicz.\n"
            "W sprawie między aktorem o zł 13 z karty..."
        ),
        "uwagi": "Paginacja 7.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 20,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 7v",
        "data_rok": "1689",
        "data_szczegolowa": "9 III 1689 (Feria Quarta post Dominicam Reminiscere)",
        "kategoria": "Inkwizycja Anny Olesiowej i dekret między Janaszkiewiczem a Kukliną; sprawa Soleckiego z Janaszkiewiczem; zeznanie Kazimierza Mejki na rzecz Marcina Kępy",
        "osoby_i_podmioty": "Anna Olesiowa (świadek); Jakubowa Kuklina; Soból; Wojciech Janaszkiewicz; Stanisław Solecki; Marcin Kępa; Kazimierz Mejka [Meyka?] (świadek); Stanisław Babiarczyk; Kępianka (Anna Kępa)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sesja z 9 III 1689 r.: zeznanie Anny Olesiowej na instancję Kukliny i Sobóla o bójce pod kościołem między Kukliną a Janaszkiewiczową oraz wyrok sądu w tym sporze (Janaszkiewicz uwolniony od kary po przysiędze/zgodzie). 2) Sprawa Stanisława Soleckiego przeciw Janaszkiewiczowi. 3) Początek inkwizycji na rzecz Marcina Kępy: zeznanie Kazimierza Mejki o awanturze w kościele ze Stanisławem Babiarczykiem.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta post Dominicam Reminiscere Quadrages[imalis] 1689 [9 III 1689].\n"
            "Testimonium ex parte Kuklina et Soból.\n"
            "1 Testis Anna Olesiowa sub conscientia recognouit...\n"
            "Decretum inter F. Janaszkiewicz ct. H. Kuklina et Soból...\n"
            "Inter Solecki ct. Janaszkiewicz...\n"
            "Ex parte Martini Kępa Testimonium.\n"
            "1. H. Casimirus Mejka [Meyka?] sub conscientia recognouit żem widział w kościele..."
        ),
        "uwagi": "Wyrok w sporze Janaszkiewicz vs Kuklina.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 21,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 8r (pag. 8)",
        "data_rok": "1689",
        "data_szczegolowa": "9 III 1689",
        "kategoria": "Zeznania świadków i wyrok w sprawie Marcina Kępy i jego córki Anny przeciw Stanisławowi Babiarczykowi (kara 2 grzywien i areszt na ratuszu)",
        "osoby_i_podmioty": "Franciszek Kwaśnik (świadek); Agnieszka Adamowa Półchłopkowa [Babiarczykowa?] (świadek); Wojciech Pasiecki (świadek); Marcin Kępa; Anna Kępianka (córka Marcina); Stanisław Babiarczyk",
        "kwoty_podatki": "2 grzywny kary sądowej",
        "opis_pozycji": "1) Zeznania dalszych świadków w sprawie Marcina Kępy: Franciszka Kwaśnika (o bójce u żydowskiej karczmy), Agnieszki żony Adama Półchłopka [Babiarczyka?] oraz Wojciecha Pasieckiego. 2) Dekret w sprawie Marcina Kępy i jego córki Anny przeciw Stanisławowi Babiarczykowi o zniewagę i pobicie w kościele: sąd skazuje Babiarczyka na 2 grzywny kary (na szpital i na ratusz) oraz areszt.",
        "transkrypcja": (
            "2. H. Franciscus Kwaśnik sub conscientia recognouit...\n"
            "3. H. Agnes H. Adami Półchłopek [Babiarczyk?] consors recognouit...\n"
            "4. H. Albertus Pasiecki sub conscientia recognouit...\n"
            "Inter H. Martinum Kępa et Annam Filiam eius Actores ct. Stanislaum Babiarczyk.\n"
            "W sprawie między Marcinem Kępą y Anną córką iego aktorami a Stanisławem Babiarczykiem pozwanym o to iż on publicznie znieważył córkę aktora... Sąd skazuie pozwanego na dwie grzywny karania (iedną na szpital, drugą na ratusz) oraz więzienie w domu..."
        ),
        "uwagi": "Paginacja 8.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 22,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 8v",
        "data_rok": "1689",
        "data_szczegolowa": "9–11 III 1689 (Feria Sexta post Dominicam Reminiscere)",
        "kategoria": "Sprawy o długi: Marcin Kępa z Sobkiem Maziarczykiem; Paszyka z Tomaszem Pieńkowiczem; Majer Gołobek z Tomaszem Pezykiem; Franciszek Opalski imieniem Zofii Charzewskiej z Janem Świniarzem (12 zł); Jan Winiarz z Jakubem Smołą (28 gr)",
        "osoby_i_podmioty": "Marcin Kępa; Sebastian [Sobek] Maziarczyk; Paszyka; Tomasz Pieńkowicz; Majer Gołobek [Półchłopek?]; Tomasz Pezyk [Perzyk?]; Franciszek Opalski (pisarz przysięgły); Zofia Charzewska [Chmarowiczowa?]; Jan Świniarz; Jan Winiarz; Jakub Smoła",
        "kwoty_podatki": "1 zł 12 gr -> 24 gr; 12 zł długu; 28 gr",
        "opis_pozycji": "1) Wyrok w sprawie Marcina Kępy przeciw Sebastianowi Maziarczykowi o 24 gr długu (plus zwrot kosztów). 2) Sprawa Paszyki przeciw Tomaszowi Pieńkowiczowi. 3) Sesja z 11 III 1689 r.: sprawa Majera Gołobka przeciw Tomaszowi Pezykowi o wydanie butów za szwagrem. 4) Sprawa pisarza Franciszka Opalskiego w imieniu Zofii Charzewskiej przeciw Janowi Świniarzowi o 12 zł długu (nakaz spłaty 12 zł do niedzieli). 5) Sprawa Jana Winiarza przeciw Jakubowi Smole o 28 gr za dług w dopłacie.",
        "transkrypcja": (
            "Inter eundem Kępa ct. Sebastianum Maziarczyk.\n"
            "... nakazuie aby dał zł 1 gr 24...\n"
            "Inter H. Paszyka ct. F. Thomam Pieńkowicz Scabinum...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta post Dominicam Reminiscere Quadrages[imalis] 1689 [11 III 1689].\n"
            "Inter Infidum Majer Gołobek [Półchłopek?] ct. H. Thomam Pezyk [Perzyk?].\n"
            "Skarżył się aktor na pozwanego że on wziął buty za szwagrem...\n"
            "Inter F. Franciscum Opalski Notarium Iuratum Crasn[icensem] ex nomine H. Zophiae Charzewska [Chmarowiczowa?] agentem ct. H. Ioannem Świniarz.\n"
            "W sprawie o złotych dwanaście długu... nakazuie aby te zł 12 do niedzieli oddał...\n"
            "Inter H. Ioannem Winiarz ct. H. Iacobum Smoła & Consortem eius.\n"
            "Skarżył się aktor na pozwanych o gr 28..."
        ),
        "uwagi": "Liczne sprawy dłużne z marca 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 23,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 9r (pag. 9)",
        "data_rok": "1689",
        "data_szczegolowa": "11 III 1689",
        "kategoria": "Dekret w sprawie Bednarka przeciw Wojciechowi Tokarczykowi o 1 zł 24 gr czynszu dworskiego",
        "osoby_i_podmioty": "Bednarek [Bednarz?]; Wojciech Tokarczyk",
        "kwoty_podatki": "1 zł 24 gr (czynsz dworski); 1 zł 12 gr",
        "opis_pozycji": "Wyrok w sprawie Bednarka przeciw Wojciechowi Tokarczykowi o 1 zł 24 gr należności za czynsz dworski: pozwany przyznał 1 zł 12 gr, co sąd nakazuje uiścić wraz z rozliczeniem pozostałych groszy.",
        "transkrypcja": (
            "Inter H. Bednarek [Bednarz?] ct. H. Albertum Tokarczyk.\n"
            "Skarżył się aktor na pozwanego iż on wziąwszy od aktora czynszu dworskiego złoten ieden y groszy 24... Pozwany przyznał tylko zł 1 gr 12... Sąd tedy uważywszy nakazuie aby to aktorowi oddał..."
        ),
        "uwagi": "Paginacja 9; krótka karta zawierająca jeden pełny dekret.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 24,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 9v",
        "data_rok": "1689",
        "data_szczegolowa": "14 III 1689 (Feria Secunda post Dominicam Oculi)",
        "kategoria": "Sprawy: Wojciech Tokarczyk z Janem Nowaczkiem; Maciej Putoń z Janem Złotnikiem; Jan Rycerz z Piotrem Sulczakiem; Adam Półtorak z Wawrzyńcą Krupską; Jan Winiarz z Jakubem Smołą",
        "osoby_i_podmioty": "Wojciech Tokarczyk; Jan Nowaczek; Maciej Putoń [Puk?]; Jan Złotnik; Jan Rycerz; Piotr Sulczak [Łupczak?]; Adam Półtorak; Wawrzyniec Krupski [Krupska?]; Jan Winiarz [Wirius?]; Jakub Smoła",
        "kwoty_podatki": "2 zł 10 gr",
        "opis_pozycji": "Sesja z 14 III 1689 r.: 1) Sprawa Wojciecha Tokarczyka przeciw Janowi Nowaczkowi o ugodę. 2) Kontumacja Macieja Putonia z instancji Jana Złotnika. 3) Kontumacja Jana Rycerza z instancji Piotra Sulczaka. 4) Sprawa Adama Półtoraka przeciw Wawrzyńcowi Krupskiemu o pożyczone pieniądze. 5) Wyrok w sprawie Jana Winiarza przeciw Jakubowi Smole o dopłatę do 2 zł 10 gr.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda post Dominicam Oculi Quadrages[imalis] 1689 [14 III 1689].\n"
            "Inter F. Albertum Tokarczyk ct. Ioannem Nowaczek...\n"
            "H. Mathias Putoń [Puk?] ex instantia Infidi... [Ioannis Złotnik?]...\n"
            "H. Ioannes Rycerz ex instantia Infidi... Sulczak [Łupczak?]...\n"
            "Inter H. Adamum Półtorak ct. H. Laurentium Krupski...\n"
            "Inter H. Ioannem Winiarz [Wirius?] ct. H. Iacobum Smoła & Consortem eius.\n"
            "W sprawie między aktorem a pozwanymi o dopłatek zł 2 gr 10..."
        ),
        "uwagi": "Sesja z poniedziałku po niedzieli Oculi 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 25,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 10r (pag. 10)",
        "data_rok": "1689",
        "data_szczegolowa": "16 III 1689 (Feria Quarta post Dominicam Oculi)",
        "kategoria": "Rezygnacja i spłata legatu 40 zł z testamentu śp. Macieja Turzyńskiego przez egzekutorów Jana Barankiewicza i Pawła Słomkowskiego przeciw Szymonowi Olędzkiemu z Olbięcina",
        "osoby_i_podmioty": "Jan Barankiewicz (rajca, egzekutor testamentu); Paweł Słomkowski (ławnik, egzekutor testamentu); Maciej Turzyński (zm., testator); Szymon Olędzki [Bielski?] (z Olbięcina); Katarzyna Olędzka (żona Szymona); Szymon (bratanek Turzyńskiego?)",
        "kwoty_podatki": "40 zł (legat na bracką skrzynkę kościoła parafialnego)",
        "opis_pozycji": "Sesja z 16 III 1689 r.: ugoda i kwitacja między egzekutorami testamentu śp. Macieja Turzyńskiego — rajcą Janem Barankiewiczem i ławnikiem Pawłem Słomkowskim — a Szymonem Olędzkim [Bielskim?] z Olbięcina i jego żoną Katarzyną w sprawie legatu 40 zł zapisanego przez Turzyńskiego na bracką skrzynkę przy kościele parafialnym w Kraśniku (zabezpieczonego na domostwie i ogrodzie). Szymon Olędzki wypłaca egzekutorom sumę, uzyskując rezygnację i wpis do ksiąg.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta post Dominicam Oculi Quadrages[imalis] 1689 [16 III 1689].\n"
            "Inter Famatos Ioannem Barankiewicz & Paulum Słomkowski Executores Testamenti olim Mathiae Turzyński ct. H. Simonem Olędzki [Bielski?] de Villa Olbięcin & Catharinam Consortem eius...\n"
            "W Domu sławetnego W. Walentego Janaszkiewicza wójta przysięgłego kraśnickiego... przed Janem Barankiewiczem radcą kraśnickim y Pawłem Słomkowskim ławnikiem kraśnickim iako egzekutorami testamentu nieboszczyka Macieja Turzyńskiego... między uczciwym Szymonem Olędzkim y Katarzyną małżonką iego z iedney strony... o legat złotych czterdzieści na skrzynkę bracką kościoła parafialnego kraśnickiego... którą summę wypłaca... rezygnacyą czynią..."
        ),
        "uwagi": "Paginacja 10; ostatni skan Partii 1 J25.",
        "link_swa": SWA,
    },
]

assert len(scans) == 25, f"Oczekiwano 25 skanów, jest {len(scans)}"
assert [s["nr_skanu"] for s in scans] == list(range(1, 26))

with open("main_data_j25_part1.json", "w", encoding="utf-8") as f:
    json.dump(scans, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j25_part1.json:", len(scans), "skanów.")
