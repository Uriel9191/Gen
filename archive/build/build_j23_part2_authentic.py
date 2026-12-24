import json

with open('main_data_j23_part1.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990144"

part2_records = [
    {
        "nr_skanu": 26,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 11v",
        "data_rok": "1670",
        "data_szczegolowa": "1670",
        "kategoria": "Akta sądowe / Zeznania i protestacje",
        "osoby_i_podmioty": [
            "Marcin Sitarski",
            "Żyd Haim [Chain?]",
            "Żyd Kacper Pinkwas",
            "Krystyna Ćwiklina",
            "Paweł Swozey [?]",
            "Zofia Pankowa",
            "Wojciech Piasecki",
            "Jakub Lis"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Zeznanie Żyda Kacpra Pinkwasa i dekret w sprawie Żyda Haima przeciwko Marcinowi Sitarskiemu, protestacja Krystyny Ćwikliny w imieniu zięcia Pawła z 1670 r. przeciwko Zofii Pankowej i jej córce oraz sprawa Piaseckiego z Lisem.",
        "transkrypcja": (
            "fol. 11v.\n"
            "1. Relatio ex parte Martini Sitarski contra Infidum Judaeum Haim [Chain?]: Kacper Żyd Pinkwas zeznał o koniu kupionym u Sitarskiego.\n"
            "2. Inter Infidum Judaeum Haim [Chain?] Actorem ac Martinum Sitarski Cit.: Dekret nakazujący przysięgę Sitarskiemu i oddanie poduszki za dwie niedzieli.\n"
            "Actum Feria Secunda post Festum Ascensionis Anno Dni 1670:\n"
            "3. Protestatur Hnt. Christina Ćwiklina nomine Generi sui Pauli Swozey [?] contra Zophiam Pankową et Filiam Pankowa: O wyzwiska ('bekart').\n"
            "4. Inter Albertum Piasecki Actorem ac Jacobum Lis Cit.: Dylacja na świadki."
        ),
        "uwagi": "Wpis z 1670 r. wszyty między składkami z 1682/1684 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 27,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 12r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Dekrety i kontumacje",
        "osoby_i_podmioty": [
            "Wojciech Piasecki",
            "Jakub Lis",
            "Jan Grudniewicz",
            "Katarzyna Parsina",
            "Marcin Sitarski",
            "Wojciech Kominkowic",
            "Wojciech Krogaj",
            "Jakub Kowalik",
            "Krystyna Ćwiklina",
            "Zuzanna Pankowa",
            "Żyd Lemek [Lewek?]",
            "Grzegorz Gueka [Gniewek / Żebro?]"
        ],
        "kwoty_podatki": "Grzywny podwójne (duplex)",
        "opis_pozycji": "Wpisy z piątku przed Zielonymi Świątkami 1682 r.: dekret Piaseckiego z Lisem, sprawa Jana Grudniewicza i Katarzyny Parsiny przeciwko Marcinowi Sitarskiemu, kontumacja W. Kominkowica na instancję W. Krogaja oraz sprawa Żyda Lemka przeciwko Grzegorzowi Guce o żelazo.",
        "transkrypcja": (
            "fol. 12r. Actum Feria Sexta ante Festum Pentecostes proxima Anno Dni 1682:\n"
            "1. Dokończenie dekretu w sprawie Piaseckiego z Lisem (duplex grzywny, 2 niedziele do zgody).\n"
            "2. Inter Joannem Grudniewicz et Catharinam Parsina Actores ac Martinum Sitarski Cit.: O kondemnatę na Marcina Sitarskiego.\n"
            "3. Contumax Albertus Kominkowic ex Instantia Krogay: Relacja sługi miejskiego Jakuba Kowalika na instancję Wojciecha Krogaja.\n"
            "4. Inter Christinam Ćwiklina Actorem ac Susannam Pankowa Cit.: Dylacja na świadki.\n"
            "5. Inter Infidum Judaeum Lemek [Lewek?] Actorem ac Hnt. Gregorium Gueka [Gniewek / Żebro?] Cit.: O stargowanie żelaza."
        ),
        "uwagi": "Początek wielkiego sporu Katarzyny Parsiny i Jana Grudniewicza z Marcinem Sitarskim.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 28,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 12v",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Zeznania i dekret polowy",
        "osoby_i_podmioty": [
            "Wojciech Piasecki",
            "Jakub Lis",
            "Andrzej Skora",
            "Tomasz Parobek z Olzyników [Tomasz Kobus?]",
            "Żyd Josefowic",
            "Tomasz Koczanowski",
            "Marcin Rymarczyk",
            "Kacper Świecki",
            "Paweł Madej",
            "Tomasz Jagiełko"
        ],
        "kwoty_podatki": "2 złp (Josefowic); 5 złp (Rymarczyk)",
        "opis_pozycji": "Zeznania Andrzeja Skory i Tomasza Parobka w sprawie Piaseckiego z Lisem, dekret Żyda Josefowica przeciwko T. Koczanowskiemu (2 złp), sprawa M. Rymarczyka z K. Świeckim o ćwierć roli oraz dekret ogólny o szkodach polowych (wójt gromadzki Paweł Madej i Tomasz Jagiełko).",
        "transkrypcja": (
            "fol. 12v.\n"
            "1. Testimonium ex parte Alberti Piasecki: Andrzej Skora y Tomasz Parobek z Olzyników [Tomasz Kobus?] zeznali pod przysięgą, że Lis wołał na Piaseckiego 'złodzieju'.\n"
            "2. Inter Infidum Judaeum Josefowic Actorem ac Thomam Koczanowski Cit.: Nakaz oddania 2 złp.\n"
            "3. Inter Hnt. Martinum Rymarczyk Actorem ac Gasparem Świecki Cit.: O aresztowanie ćwierci roli i kontrakt na 5 złp.\n"
            "4. Decretum ratione szkody w żniwie: Wyrok dla przedmieszczan z zakazem pasienia bydła na polach bez pasterza (wymienieni Paweł Madej wójt gromadzki i Tomasz Jagiełko)."
        ),
        "uwagi": "Ważny dekret porządkowy o szkodach polowych.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 29,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 13r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Zeznania świadków",
        "osoby_i_podmioty": [
            "Jan Grudniewicz",
            "Ludwik Petek Paluszek [?]",
            "Marcin Kamiński",
            "Paweł Madej",
            "Jan Nowak",
            "Stanisław Szymanowski",
            "Wojciech Krogaj",
            "Wojciech Kominkowic",
            "Adam Potocki",
            "Maciej Lis"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Sprawa prokonsula Jana Grudniewicza o wypasienie zboża, zeznanie Jana Nowaka z Podlesia w sporze Marcina Kamińskiego z Pawłem Madejem oraz relacja rajcy Stanisława Szymanowskiego, Adama Potockiego i Macieja Lisa w sprawie Krogaja przeciwko Kominkowicowi.",
        "transkrypcja": (
            "fol. 13r.\n"
            "1. Inter Dnm Joannem Grudniewicz Proconsulem Actorem ac Ludvikum Petek Paluszek [?] et Consortem Cit.: O wypasienie zboża.\n"
            "2. Actum Feria Quarta post Solenne Pentecostes Anno Dni 1682: Testimonium ex parte Hnt. Martini Kamiński contra Hnt. Paulum Madej: Jan Nowak z Podlesia zeznał o spotkaniu na jarmarku.\n"
            "3. Relatio Dni Stanislai Szymanowski ex Instantia Alberti Krogaj contra Hnt. Albertum Kominkowic: Stanisław Szymanowski rajca kraśnicki, Adam Potocki i Maciej Lis zeznali o zwadzie u Filipa Jakuba z Kominkowicem."
        ),
        "uwagi": "Występuje Jan Grudniewicz jako prokonsul i Stanisław Szymanowski jako rajca.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 30,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 13v",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Relacje i dekrety",
        "osoby_i_podmioty": [
            "Aleksander Zachorowski",
            "Kazimierz Rożyński",
            "Sebastian Balusiewic",
            "Stanisław Nawrocki",
            "Wojciech Kowalik",
            "Żyd Lewek",
            "Grzegorz Gueka [Gniewek / Żebro?]",
            "Żyd Jakub Josefowic",
            "Zofia Grochowa",
            "Tomasz Koczanowski",
            "Jakub Kowalik"
        ],
        "kwoty_podatki": "5 łokci sukna",
        "opis_pozycji": "Relacja Aleksandra Zachorowskiego z ramienia proboszcza konwentu w sprawie Balusiewica i Rożyńskiego, relacja S. Nawrockiego o żelazo, dekret Żyda Lewka przeciwko Grzegorzowi Guce, dylacja Zofii Grochowej oraz kontumacja T. Koczanowskiego.",
        "transkrypcja": (
            "fol. 13v.\n"
            "1. Relatio Alexandri Zachorowski ex Instantia Casimiri Rożyński: Z ramienia Proboszcza Konwentu Kraśnickiego o sukno i Balusiewica.\n"
            "2. Actum Feria Sexta ante Festum SS. Trinitatis Anno Dni 1682:\n"
            "3. Relatio Hnt. Stanislai Nawrocki: O żelazo (wzmianka o Wojciechu Kowaliku).\n"
            "4. Decretum inter Infidum Judaeum Lewek Actorem ac Hnt. Gregorium Gueka [Gniewek / Żebro?] Cit.: Oddanie pieniędzy według targu.\n"
            "5. Inter Infidum Jacobum Josefowic Actorem ac Hnt. Sophiam Grochowa Cit.: Dylacja na 12 niedziel.\n"
            "6. Contumax Hnt. Thomas Koczanowski ex Instantia Judaei Josefowic: Relacja Jakuba Kowalika sługi miejskiego."
        ),
        "uwagi": "Wzmianka o Proboszczu Konwentu Kraśnickiego.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 31,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 14r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Zeznania i dekrety",
        "osoby_i_podmioty": [
            "Wojciech Piasecki",
            "Tomasz Jaszek",
            "Wojciech Krogaj",
            "Wojciech Kominkowic",
            "Katarzyna Parsina",
            "Andrzej Krogaj",
            "Sebastian Balusiewic",
            "Błażej Gołyszowic [Gołębiowic?]",
            "Kazimierz Rożyński"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Sprawa W. Piaseckiego przeciwko T. Jaszkowi o kulbakę, dekret zaoczny W. Krogaja przeciwko W. Kominkowicowi, termin K. Parsiny przeciwko A. Krogajowi oraz zeznanie Błażeja Gołyszowica w sprawie S. Balusiewica o pobycie w szpitalu.",
        "transkrypcja": (
            "fol. 14r.\n"
            "1. Relatio Hnt. Alberti Piasecki contra Thomam Jaszek: O kulbakę i szablę.\n"
            "2. Inter Albertum Krogaj Actorem ac Hnt. Albertum Kominkowic Cit.: Dekret zaoczny.\n"
            "3. Inter Catharinam Parsina Actorem ac Consortem Andreae Krogaj Cit.: Termin zawity.\n"
            "4. Actum Feria Secunda post Festum SS. Trinitatis Anno Dni 1682: Testimonium ex Instantia Hnt. Sebastiani Balusiewic: Błażej Gołyszowic [Gołębiowic?] młodzian tkacki zeznał o chorobie i pobycie w szpitalu z Kazimierzem Rożyńskim."
        ),
        "uwagi": "Ciąg dalszy zeznań o szpitalu na fol. 14v (#32).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 32,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 14v",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Zeznania świadków",
        "osoby_i_podmioty": [
            "Sebastian Balusiewic",
            "Stanisław Reszka",
            "Jakub Kowalik",
            "Zofia Słabyszówna [Słabyszkówna?]",
            "Kazimierz Rożyński",
            "Paweł Kozoń",
            "Zofia Dubikowa",
            "Jan Dubik",
            "Sebastian Dubik",
            "Katarzyna Parsina"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Zeznania Stanisława Reszki, Jakuba Kowalika i Zofii Słabyszówny w sprawie Sebastiana Balusiewica (wzmianki o szpitalu kraśnickim, Pawle Kozoniu i Kazimierzu Rożyńskim) oraz wpis spadkowy Zofii Dubikowej i Katarzyny Parsiny po Sebastianie Dubiku.",
        "transkrypcja": (
            "fol. 14v.\n"
            "1. Secundus Testis [ex parte Balusiewic]: Stanisław Reszka zeznał o pobycie w domu Balusiewica.\n"
            "2. Tertius Świadek: Jakub Kowalik sługa miejski zeznał o chorobie Kazimierza Rożyńskiego.\n"
            "3. Quartus Testis: Zofia Słabyszówna [Słabyszkówna?] zeznała o szpitalu i Pawle Kozoniu.\n"
            "4. Hnt. Zophiae Dubikowa Consortis Mariothka [?] et Joannis Dubik... et Catharinae Parsina: Spór spadkowy po Sebastianie Dubiku."
        ),
        "uwagi": "Ważna wzmianka o funkcjonowaniu szpitala w Kraśniku.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 33,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 15r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Zobowiązania i manifestacje",
        "osoby_i_podmioty": [
            "Marianna Grochowa",
            "Józef Groch",
            "Sebastian Komięga",
            "Marcin Maślarczyk",
            "Jakub Lis",
            "Zuzanna Pankowa",
            "Marcin Sitarski",
            "Marcin Dudzic [Dudek?]",
            "Wawrzyniec Zydkowic",
            "Jakub Kniek [Kmieć?]",
            "Jakub Kowalik",
            "Stanisław Rzączkowski",
            "Jan Grudniewicz",
            "Marcin Zdeb",
            "Jan Smołko",
            "Agnieszka Smołkowa"
        ],
        "kwoty_podatki": "24 złp (submisja Grochowej)",
        "opis_pozycji": "Submisja Marianny Grochowej na 24 złp dla Sebastiana Komięgi, skarga Maślarczyka na Lisa o pobicie żony, manifestacja Zuzanny Pankowej przeciwko prokonsulowi Marcinowi Sitarskiemu, kontumacje oraz początek kontraktu Marcina Zdeba z Janem Smołką.",
        "transkrypcja": (
            "fol. 15r.\n"
            "1. Submissio Hnt. Mariannae Grochowa Viduae olim Josephi Groch: Marianna Grochowa zeznaje dług 24 złp Sebastianowi Komiędze.\n"
            "2. Inter Martinum Maślarczyk Consortem Actorem ac Jacobum Lis Cit.: Skarga o pobicie żony.\n"
            "3. Manifestatio Hnt. Zuzannae Pankowa Viduae contra Dm Martinum Sitarski Proconsulem Crasn.: O zabranie dóbr po zmarłym Marcinie Dudzicu [Dudku?].\n"
            "4. Contumax Laurentius Zydkowic ex Instantia Jacobi Kniek [Kmieć?]: Relacja Jakuba Kowalika.\n"
            "5. Contumax Hnt. Stanislaus Rzączkowski ex Instantia Dni Joannis Grudniewicz.\n"
            "6. Actum Feria Secunda: Resignatio inter Laboriosos Martinum Zdeb... ex una et Joannem Smołko et Agnetem Consortes (ciąg dalszy na fol. 15v)."
        ),
        "uwagi": "Kontynuacja kontraktu Zdeba na fol. 15v (#34).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 34,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 15v",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Kontrakt kupna-sprzedaży / Protestacje",
        "osoby_i_podmioty": [
            "Marcin Zdeb",
            "Marianna Zdebowa",
            "Jan Smołko",
            "Agnieszka Smołkowa",
            "Stanisław Szymanowski",
            "Wojciech Krogaj",
            "Jakub Lis",
            "Jadwiga Kowalikowa",
            "Tomasz Kowalik",
            "Maślarczykowa"
        ],
        "kwoty_podatki": "26 złp",
        "opis_pozycji": "Kwitacja i sprzedaż ćwierci roli na przedmieściu przez Marcina i Mariannę Zdebów ze wsi Stróża na rzecz Jana i Agnieszki Smołków za 26 złp, protestacja S. Szymanowskiego przeciwko W. Krogajowi oraz skarga Jakuba Lisa przeciwko Maślarczykowej.",
        "transkrypcja": (
            "fol. 15v.\n"
            "1. Quietatio Laboriosi Martini Zdeb de Villa Stróża cum Consorte sua Marianna... erga Joannem Smołko et Agnetem Consortem ejus de Florenis Polonicalibus 26: Sprzedaż ćwierci roli między Biernatowską a Sierpińską za 26 złp.\n"
            "2. Protestatur Dnus Stanislaus Szymanowski contra Hnt. Albertum Krogaj.\n"
            "3. Protestatur Hnt. Jacobus Lis contra Consortem Maślarczyk: Jadwiga żona Tomasza Kowalika zeznała o śmierci dziecka Lisów i oskarżeniu Maślarczykowej."
        ),
        "uwagi": "Początek głośnego procesu o chorobę francuską dziecka Lisów.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 35,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 16r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Zeznania świadków",
        "osoby_i_podmioty": [
            "Maślarczykowa",
            "Anna Wrona",
            "Marianna Rymarczkowa",
            "Józef Babka",
            "Marcin Maślarczyk",
            "Jakub Lis",
            "Jan Szymanowski",
            "Kacper Świecki",
            "Zofia Gryzowa"
        ],
        "kwoty_podatki": "2 złp (Lis vs Szymanowski); 1 złp (Świecki vs Gryzowa)",
        "opis_pozycji": "Zeznania Anny Wrony, Marianny Rymarczkowej i Józefa Babki ze wsi Stróża w sprawie Maślarczykowej z Lisem, dylacje w sprawach Maślarczyka z Lisem i Lisa z Janem Szymanowskim (2 złp) oraz sprawa K. Świeckiego z Z. Gryzową.",
        "transkrypcja": (
            "fol. 16r.\n"
            "1. Testimonium ex parte Maślarczykowa: Anna Wrona, Marianna Rymarczkowa oraz Józef Babka ze wsi Stróża zeznali w sprawie między Maślarczykową a Lisem.\n"
            "2. Inter Martinum Maślarczyk Actorem ac Jacobum Lis Cit.: Dylacja na świadków.\n"
            "3. Inter Jacobum Lis Actorem ac Joannem Szymanowski Cit.: O 2 złp z kontraktu na mieszkanie.\n"
            "4. Inter Gasparem Świecki Actorem ac Sophiam Gryzowa Cit.: O 1 złp."
        ),
        "uwagi": "Kontynuacja procesu Maślarczyków i Lisów.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 36,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 16v",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Wizje i obdukcje",
        "osoby_i_podmioty": [
            "Szymon Skura",
            "Piotr Zabielski",
            "Tomasz Surobiak [?]",
            "Paweł Bąk",
            "Katarzyna Kozababa",
            "Paweł Chmarowic",
            "Sebastian Balusiewic",
            "Jan Grymuza",
            "Jan Okoń [Okun]",
            "Józef Balwierzowski [?]",
            "Raimund"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Sprawa Szymona Skury gospodarza folwarku Ojców Bonifratrów (wcześniej rajcy lubelskiego Piotra Zabielskiego) o szkodę w pszenicy, wizja w ogrodzie Katarzyny Kozababy przez S. Balusiewica i J. Grymuzę oraz obdukcja ran Jana Okonia.",
        "transkrypcja": (
            "fol. 16v.\n"
            "1. Inter Simonem Skura Gospodarz Bonfratrum Folwarku między Hnt. P. Piotrem Zabielskim Raycą Lubelskim a teraz ten Folwark przez Ojców Bonifratrów trzymany: Spór z Tomaszem Surobiakiem [?] i Pawłem Bąkiem o szkodę w pszenicy.\n"
            "2. Visio in horto Catharinae Kozababa: Wizja szkody wyrządzonej przez bydło Pawła Chmarowica (delegowani Sebastian Balusiewic i Jan Grymuza).\n"
            "3. Obductio Vulnerum Joannis Okun [Okoń?]: Obdukcja ran Jana Okonia pobitego przez Józefa Balwierzowskiego [?] i Raimunda."
        ),
        "uwagi": "Cenna wzmianka o folwarku Ojców Bonifratrów i rajcy lubelskim Piotrze Zabielskim.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 37,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 17r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Śledztwo w sprawie pożaru",
        "osoby_i_podmioty": [
            "Tomasz Skalski [Skarbek?]",
            "Andrzej Truskawka",
            "Andrzej Franowski",
            "Mikołaj Kuczmiański",
            "Żyd Kacper",
            "Marcin Sitarski"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Inkwizycja w sprawie nocnego pożaru koło domu wójta kraśnickiego (zeznania czterech strażników miejskich: Tomasza Skalskiego, Andrzeja Truskawki, Andrzeja Franowskiego i Mikołaja Kuczmiańskiego) oraz obdukcja Żyda Kacpra przeciwko Marcinowi Sitarskiemu.",
        "transkrypcja": (
            "fol. 17r. Actum Feria Sexta ante Dominicam Jubilate ante Festum Paschae Anno 1682:\n"
            "Inquisitio strony zapalić Dom P. Wójta Kraśnickiego:\n"
            "1. Tomasz Skalski [Skarbek?] strażnik miejski kraśnicki zeznał o gaszeniu nocnego ognia w zapuście domu wójta.\n"
            "2. Drugi Świadek: Andrzej Truskawka strażnik potwierdził zeznanie.\n"
            "3. Trzeci Świadek: Andrzej Franowski zeznał o biegu z wodą do pożaru.\n"
            "4. Czwarty Świadek: Mikołaj Kuczmiański mieszkający w domu Kuchniańskim zeznał o wołaniu strażnika Tomasza.\n"
            "5. Obductio Valini [?] Infidi Judaei Kacper contra Martinum Sitarski: Obdukcja ran Żyda Kacpra pobitego przez Marcina Sitarskiego."
        ),
        "uwagi": "Ważne źródło do dziejów straży nocnej i pożarnictwa w Kraśniku w 1682 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 38,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 17v",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Zeznania świadków",
        "osoby_i_podmioty": [
            "Jakub Lis",
            "Maślarczykowa",
            "Marzena Babiarzowa",
            "Ewa Szymkowa",
            "Wojciech Szymek",
            "Ewa Starzyńska alias Szalicha",
            "Katarzyna Złotowska Samuelowa Szalicha",
            "Sebastian Maślarczyk"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Zeznania czterech kobiet (Marzena Babiarzowa, Ewa Szymkowa, Ewa Starzyńska alias Szalicha, Katarzyna Złotowska) w sprawie Jakuba Lisa i Maślarczykowej o karmienie dziecka piersią i zarazę chorobą francuską.",
        "transkrypcja": (
            "fol. 17v. Testimonium ex parte Jacobi Lis:\n"
            "1. Marzena Babiarzowa zeznała, iż dziecię z piersi swoich karmiła i o zdrowiu jego nie widziała nic złego.\n"
            "2. 2dus Testis: Ewa Szymkowa żona Wojciecha Szymka zeznała o dziecku Lisowym.\n"
            "3. 3us Testis: Ewa Starzyńska alias Szalicha zeznała o dawnej i teraźniejszej Lisowej.\n"
            "4. Ex parte Maślarczykowa: Katarzyna Złotowska Samuelowa Szalicha zeznała o rozmowach między Maślarczykową a Lisową.\n"
            "5. Inter Consortem Sebastiani Maślarczyk Actorem ac Jacobum Lis Cit.: Odesłane do sądu.\n"
            "6. Protestatur Consors Sebastiani Maślarczyk contra Jacobum Lis."
        ),
        "uwagi": "Kontynuacja zeznań medyczno-obyczajowych.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 39,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 18r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Dekrety i protestacje",
        "osoby_i_podmioty": [
            "Tomasz Jajczyk",
            "Stanisław Kozieł",
            "Żyd Jakub Josefowic",
            "Stanisław Dubikowic",
            "Katarzyna Parsina",
            "Marcin Sitarski"
        ],
        "kwoty_podatki": "15 złp i 5 złp (arenda roli)",
        "opis_pozycji": "Dekret w sprawie Tomasza Jajczyka przeciwko Stanisławowi Kozłowi o arendę ćwierci roli za 15 złp i ogród za 5 złp, protestacja Żyda Jakuba Josefowica przeciwko Stanisławowi Dubikowicowi o szkło wybite podczas pożaru oraz sprawa Katarzyny Parsiny przeciwko M. Sitarskiemu.",
        "transkrypcja": (
            "fol. 18r.\n"
            "1. Inter Hnt. Thomam Jayczyk Patronum Surobowic [?] ac Hnt. Stanislaum Kozieł Cit.: O oddanie ćwierci roli za 15 złp i ogrodu za 5 złp na rzecz sukcesorów.\n"
            "2. Protestatur Infidus Jacobus Josefowic Judaeus contra Stanislaum Dubikowic: O wybicie kilku szybek podczas ognia przypadkowego.\n"
            "3. Protestatur Hnt. Catharina Parsina contra Dm Martinum Sitarski: W sprawie o sukcesję."
        ),
        "uwagi": "Wzmianka o szkodach pożarowych u Żyda Jakuba Josefowica.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 40,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 18v",
        "data_rok": "1682",
        "data_szczegolowa": "1682-04-22",
        "kategoria": "Akta sądowe / Protestacje i kontumacje",
        "osoby_i_podmioty": [
            "Tomasz Jajczyk",
            "Stanisław Derba",
            "Jakub Lis",
            "Jan Grudniewicz",
            "Marcin Sitarski",
            "Katarzyna Parsina",
            "Jan Kowalik",
            "Paweł Rożyński"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Wpisy z 22 IV 1682 r.: protestacja T. Jajczyka przeciwko S. Derbie o złodziejstwo, protestacja J. Lisa przeciwko J. Grudniewiczowi, kontumacja Marcina Sitarskiego na instancję Katarzyny Parsiny (relacja sługi Jana Kowalika) oraz protestacja przeciwko Pawłowi Rożyńskiemu.",
        "transkrypcja": (
            "fol. 18v.\n"
            "1. Protestatur Hnt. Thomas Jayczyk contra Stanislaum Derba: O zadanie słów o złodziejstwo.\n"
            "Actum Coram Judicio Advocatiali Feria Quarta ante Festum S. Adalberti Anno Dni 1682 [22 IV 1682]:\n"
            "2. Protestatur Hnt. Jacobus Lis contra Dm Joannem Grudniewicz.\n"
            "3. Contumax Dnus Martinus Sitarski ex Instantia Dnae Catharinae Parsina: Relacja sługi miejskiego Jana Kowalika o bezskutecznym pozwaniu Sitarskiego.\n"
            "4. Protestatio contra Paulum Rożyński: O niewykonanie dekretu sądu radzieckiego."
        ),
        "uwagi": "Data dzienna 22 kwietnia 1682 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 41,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 19r",
        "data_rok": "1682",
        "data_szczegolowa": "1682-04-24",
        "kategoria": "Akta sądowe / Zeznania cyrulików",
        "osoby_i_podmioty": [
            "Jan Grudniewicz",
            "Marcin Sitarski",
            "Wawrzyniec Rzeczycki [?]",
            "Tomasz Jaszek",
            "Jakub Młynarski",
            "Wojciech Piasecki",
            "Jan Chaliński [Chalibski?] Cyrulik",
            "Żyd Moszek Cyrulik"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Wpisy z 24 IV 1682 r.: protestacja J. Grudniewicza przeciwko M. Sitarskiemu oraz kluczowe zeznania dwóch cyrulików kraśnickich — Jana Chalińskiego i Żyda Mośka — w procesie Maślarczyków z Lisami o chorobę francuską dziecka.",
        "transkrypcja": (
            "fol. 19r.\n"
            "1. Protestatur Joannes Grudniewicz contra Martinum Sitarski (wzmianka o Wawrzyńcu Rzeczyckim [?]).\n"
            "Actum Feria Sexta post Festum S. Adalberti Anno 1682 [24 IV 1682]:\n"
            "2. Testimonium ex parte Maślarczykowa: Tomasz Jaszek, Jakub Młynarski i Wojciech Piasecki zeznali o chorobie dziecka.\n"
            "3. Relatio Joannis Chirurgi: Jan Chaliński [Chalibski?] cyrulik pod sumieniem zeznał o chorobie francuskiej i leczeniu białogłów oraz dzieci.\n"
            "4. Drugi Świadek: Żyd Moszek cyrulik słowo w słowo potwierdził zeznanie Jana cyrulika."
        ),
        "uwagi": "Unikatowa ekspertyza medyczna dwóch cyrulików (chrześcijanina i Żyda) z 1682 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 42,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 19v",
        "data_rok": "1682",
        "data_szczegolowa": "1682-04-24",
        "kategoria": "Akta sądowe / Dekret",
        "osoby_i_podmioty": [
            "Ewa Starzyńska",
            "Sebastian Maślarczyk",
            "Jakub Lis",
            "Jan Chaliński [Chalibski?] Cyrulik",
            "Żyd Moszek Cyrulik"
        ],
        "kwoty_podatki": "Koszty leczenia i nakłady sądowe",
        "opis_pozycji": "Zeznanie Ewy Starzyńskiej oraz dekret sądowy w sprawie Sebastiana Maślarczyka i jego żony przeciwko Jakubowi Lisowi i jego żonie o zarzut zarażenia chorobą francuską (ciąg dalszy na #43).",
        "transkrypcja": (
            "fol. 19v.\n"
            "1. 3us Testis: Ewa Starzyńska zeznała o chorobie białogłowy i dziecka Lisowego.\n"
            "2. Decretum inter Sebastianum Maślarczyk et Consortem ejus Actores ac Jacobum Lis Cit.: Sąd w sprawie o zarzucenie francami i chorobą francuską, rozpatrzywszy relacje obu cyrulików (Jana i Mośka), wskazuje, iż choroba u Lisów była wcześniejsza i przechodzi do nakazu przysięgi oczyszczającej (ciąg dalszy na fol. 20r)."
        ),
        "uwagi": "Zakończenie dekretu na fol. 20r (#43).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 43,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 20r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Dekret i zeznania",
        "osoby_i_podmioty": [
            "Sebastian Maślarczyk",
            "Jakub Lis",
            "Tomasz Jajczyk",
            "Stanisław Derba",
            "Paweł Madej",
            "Tomasz Jaszek",
            "Katarzyna Kozababa",
            "Paweł Chmarowic"
        ],
        "kwoty_podatki": "Zwrot kosztów leczenia",
        "opis_pozycji": "Zakończenie dekretu w sprawie Maślarczyków i Lisów (nakaz przysięgi Lisowej i oczyszczenia Maślarczykowej), zeznania Pawła Madeja i Tomasza Jaszka w sprawie T. Jajczyka ze S. Derbą oraz sprawa Katarzyny Kozababy z Pawłem Chmarowicem.",
        "transkrypcja": (
            "fol. 20r.\n"
            "1. Zakończenie dekretu w sprawie Maślarczyków z Lisami: Lisowa z mężem ma wykonać przysięgę, że nie oskarżyła niesłusznie, a koszty leczenia i sądowe mają być zwrócone.\n"
            "2. Inter Thomam Jayczyk Actorem ac Stanislaum Derba Cit.: Testis ex parte Thomae Jayczyk: Paweł Madej wójt gromadzki oraz Tomasz Jaszek zeznali o zwadzie na Budzyniu.\n"
            "3. Inter Catharinam Kozababa Actorem ac Paulum Chmarowic Cit.: O zaoranie miedzy, dylacja do środy."
        ),
        "uwagi": "Potwierdza urząd Pawła Madeja jako wójta gromadzkiego.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 44,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 20v",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Dekrety i dylacje",
        "osoby_i_podmioty": [
            "Żydówka Karmowa [?]",
            "Marcin Sitarski",
            "Katarzyna Parsina",
            "Krystyna Mażurowa [?]",
            "Tomasz Grabowski",
            "Wojciech Oleśko [Olesko?]",
            "Benedykt Kowalski"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Wpisy sądowe: sprawa służącej Żydówki Karmowej z M. Sitarskim, dylacja K. Parsiny z M. Sitarskim, sprawa Krystyny Mażurowej z Tomaszem Grabowskim oraz dekret w sprawie Wojciecha Oleśki przeciwko Benedyktowi Kowalskiemu o ogród w Biskupiem z powołaniem na rezygnację z 1655 r.",
        "transkrypcja": (
            "fol. 20v.\n"
            "1. Inter Ancillam Judaei Karmowa [?] Actorem ac Dm Martinum Sitarski Proconsulem Crasn. Cit.: Dylacja do poniedziałku.\n"
            "2. Inter Hnt. Catharinam Parsina Viduam ac Dm Martinum Sitarski: Termin do dowodu.\n"
            "3. Inter Hnt. Christinam Mażurowa [?] Actorem ac Thomam Grabowski Cit.: O sukcesję po Zuzannie.\n"
            "4. Inter Hnt. Albertum Oleśko [Olesko?] Actorem ac Benedictum Kowalski Cit.: Dekret w sprawie ogrodu na podstawie rezygnacji w aktach z roku 1655.\n"
            "5. Inter Hnt. Catharinam Parsina Viduam ac Dm Martinum Sitarski: Dylacja w sprawie banicji."
        ),
        "uwagi": "Powołanie się na rezygnację z 1655 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 45,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 21r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Pełnomocnictwo / Dział majątkowy",
        "osoby_i_podmioty": [
            "Katarzyna Parsina",
            "Sebastian Balusiewic",
            "Jan Grudniewicz",
            "Marcin Sitarski",
            "Tomasz Mażurek [?]",
            "Bartłomiej Mażurek [?]",
            "Krystyna Mażurkówna [?]",
            "Ubald Janaszkowic",
            "Marcin Puchalski",
            "Paweł Chmarowic",
            "Marcin Szydłowski [?]"
        ],
        "kwoty_podatki": "Spłaty działu: 60 złp (Tomasz i Bartłomiej), 12 złp (Krystyna)",
        "opis_pozycji": "Plenipotencja Katarzyny Parsiny wdowy dla opiekuna Sebastiana Balusiewica i Jana Grudniewicza w procesie przeciwko Marcinowi Sitarskiemu oraz dział gruntów na Podlesiu między braćmi Tomaszem i Bartłomiejem oraz siostrą Krystyną w obecności wójta Ubalda Janaszkowica.",
        "transkrypcja": (
            "fol. 21r.\n"
            "1. Plenipotentia Hnt. Catharinae Parsinae Dnis Sebastiano Balusiewic Tutori et Joanni Grudniewicz in causa Dni Sitarski: Katarzyna Parsina wdowa ustanawia opiekuna Sebastiana Balusiewica i Jana Grudniewicza plenipotentami w sprawie o sukcesję przeciwko Marcinowi Sitarskiemu.\n"
            "2. Divisio inter Thomam et Bartholomaeum Fratres Germanos et Christinam Sororem domi Mażurkowie [?]: Dział gruntu na Podlesiu za udziałem wójta Ubalda Janaszkowica, Marcina Puchalskiego i Pawła Chmarowica — bracia Tomasz i Bartłomiej otrzymują po 60 złp, a siostra Krystyna 12 złp (wzmianka o szwagrze Marcinie)."
        ),
        "uwagi": "Ważny akt podziału rodzinnego na Podlesiu.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 46,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 21v",
        "data_rok": "1682",
        "data_szczegolowa": "1682-04-27",
        "kategoria": "Akta sądowe / Dekrety i protestacje",
        "osoby_i_podmioty": [
            "Wojciech Piasecki",
            "Jakub Lis",
            "Żyd Erszko",
            "Wojciech Nogaj",
            "Stanisław Rzączkowski",
            "Jakub Wardęcki",
            "Grzegorz Sadzik",
            "Stanisław Mazurowski",
            "Jan Grudniewicz",
            "Marcin Sitarski",
            "Żyd Zachariasz"
        ],
        "kwoty_podatki": "16 złp (Erszko vs Nogaj); 2 złp (Rzączkowski vs Wardęcki); 2 złp (Sadzik vs Mazurowski)",
        "opis_pozycji": "Wpisy z 27 IV 1682 r.: protestacja W. Piaseckiego przeciwko J. Lisowi, dekret i protestacja Żyda Erszka przeciwko Wojciechowi Nogajowi (16 złp), dekrety S. Rzączkowskiego z J. Wardęckim (2 złp) i G. Sadzika ze S. Mazurowskim (2 złp) oraz kontumacja M. Sitarskiego na instancję Żyda Zachariasza.",
        "transkrypcja": (
            "fol. 21v. Actum Feria Secunda ante Festum SS. Apostolorum Philippi et Jacobi Anno Dni 1682 [27 IV 1682]:\n"
            "1. Protestatur Hnt. Albertus Piasecki contra Jacobum Lis.\n"
            "2. Inter Infidum Judaeum Erszko incolam Crasn. Actorem ac Hnt. Albertum Nogaj Cit.: Nakaz oddania 16 złp z długu lubelskiego.\n"
            "3. Protestatur Idem Judaeus Erszko contra Albertum Nogaj: O wyzwiska po wyjściu z sądu ('złodziejem').\n"
            "4. Inter Stanislaum Rzączkowski Actorem ac Hnt. Jacobum Wardęcki Cit.: Nakaz oddania 2 złp.\n"
            "5. Inter Gregorium Sadzik Actorem ac Stanislaum Mazurowski Cit.: Nakaz oddania 2 złp.\n"
            "6. Protestatur Joannes Grudniewicz contra Dm Martinum Sitarski.\n"
            "7. Contumax Dnus Martinus Sitarski ex Instantia Infidi Judaei Zachariae."
        ),
        "uwagi": "Data dzienna 27 kwietnia 1682 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 47,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 22r",
        "data_rok": "1682",
        "data_szczegolowa": "1682-04-27",
        "kategoria": "Akta sądowe / Kondemnata",
        "osoby_i_podmioty": [
            "Katarzyna Parsina",
            "Marcin Sitarski",
            "Jan Grudniewicz"
        ],
        "kwoty_podatki": "20 złp dla powódki oraz grzywny pańskie",
        "opis_pozycji": "Obszerna kondemnata przeciwko Marcinowi Sitarskiemu z powództwa Katarzyny Parsiny wdowy (reprezentowanej przez Jana Grudniewicza) za niestawiennictwo, obrazę majestatu sądu i w sprawie sukcesji (20 złp nawiązki i banicja).",
        "transkrypcja": (
            "fol. 22r.\n"
            "Contumax Dnus Martinus Sitarski ex Instantia Hnt. Catharinae Parsina Viduae.\n"
            "Na terminie dzisiejszym stanęła strona powodowa... przeciwko pozwanemu Panu Marcinowi Sitarskiemu, który na terminie zawitym nie stanął... Sąd uznaje Sitarskiego za kontumaksa i banitę za obrazę sądu i niestawiennictwo, nakazuje grzywny pańskie oraz 20 złp dla strony powodowej wraz z nakładami prawnymi i egzekucją."
        ),
        "uwagi": "Punkt kulminacyjny procesu przeciwko Marcinowi Sitarskiemu.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 48,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 22v",
        "data_rok": "1682",
        "data_szczegolowa": "1682-05-04",
        "kategoria": "Akta sądowe / Protestacje i inkwizycja",
        "osoby_i_podmioty": [
            "Marianna Sitarska",
            "Marcin Sitarski",
            "Katarzyna Parsina",
            "Błażejowa",
            "Sebastian Maślarczyk",
            "Jakub Lis"
        ],
        "kwoty_podatki": "3 złp (Maślarczyk vs Lis)",
        "opis_pozycji": "Wpisy z 29 IV, 1 V i 4 V 1682 r.: protestacja Marianny Sitarskiej żony Marcina przeciwko Katarzynie Parsinie, zeznanie Błażejowej w inkwizycji o pożarze domu wójta oraz dekret w sprawie Sebastiana Maślarczyka przeciwko Jakubowi Lisowi (3 złp).",
        "transkrypcja": (
            "fol. 22v.\n"
            "Actum Feria Quarta ante Festum SS. Apostolorum Philippi et Jacobi Anno Dni 1682 [29 IV 1682] / Feria Sexta in Festo Philippi et Jacobi [1 V 1682]:\n"
            "1. Protestatur Dna Marianna Sitarska: Marianna Sitarska małżonka Marcina Sitarskiego protestuje przeciwko Katarzynie Parsinie i czeladnikowi Szymonowi.\n"
            "Actum Feria Secunda post Dnicam Rogationum Anno Dni 1682 [4 V 1682]:\n"
            "2. Inquisitio strony zapału [pożaru] domostwa P. Wójta: Błażejowa zeznała pod sumieniem o okolicznościach nocnego ognia.\n"
            "3. Inter Sebastianum Maślarczyk Actorem ac Jacobum Lis Cit.: Sprawa o 3 złp."
        ),
        "uwagi": "Daty dzienne 29 IV, 1 V i 4 V 1682 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 49,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 23r",
        "data_rok": "1683",
        "data_szczegolowa": "1683",
        "kategoria": "Akta sądowe / Sprawa opiekuńcza",
        "osoby_i_podmioty": [
            "Marianna Homierowiczówna [Kornierowiczówna?]",
            "Paweł Chmarowic",
            "Wojciech Dziwanowski"
        ],
        "kwoty_podatki": "Sprawa opiekuńcza z lat 1677–1683",
        "opis_pozycji": "Dekret Sądu Kompozytorskiego z 1683 r. w sprawie Marianny Homierowiczówny i jej brata (w asystencji opiekuna Wojciecha Dziwanowskiego pisarza kraśnickiego) przeciwko rajcy Pawłowi Chmarowicowi o rozliczenie opieki nad majątkiem sierocym po zmarłych rodzicach (strona 1).",
        "transkrypcja": (
            "fol. 23r.\n"
            "Actum Crasnicii Coram Judicio Composito tam Consulari quam Advocatiali Feria Quarta post Festum S. ... Anno 1683:\n"
            "Inter Mariannam Homierowiczówna [Kornierowiczówna?] et ... Actores ac Paulum Chmarowic Cit. Decretum:\n"
            "W sprawie o sukcesję przeciwko P. Pawłowi Chmarowicowi raycy kraśnickiemu jako opiekunowi dóbr swoich po zmarłych rodzicach od roku 1677... przy asystencji P. Wojciecha Dziwanowskiego pisarza kraśnickiego... aby pozwany pokazał inwentarz i rachunek z dóbr sierocych i zboża."
        ),
        "uwagi": "Kontynuacja rachunku opiekuńczego na fol. 23v (#50).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 50,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 23v",
        "data_rok": "1683",
        "data_szczegolowa": "1683",
        "kategoria": "Akta sądowe / Rozliczenie opiekuńcze",
        "osoby_i_podmioty": [
            "Marianna Homierowiczówna [Kornierowiczówna?]",
            "Paweł Chmarowic",
            "Wojciech Dziwanowski",
            "Żyd Kożuchnik"
        ],
        "kwoty_podatki": "Percepta 181 złp; Ekspensa 41 złp 22 gr; Reszta 140 złp (po 70 złp dla brata i Marianny) + 80 złp od Żyda Kożuchnika",
        "opis_pozycji": "Zakończenie dekretu z 1683 r. w sprawie przeciwko Pawłowi Chmarowicowi: szczegółowe rozliczenie rachunków opiekuńczych (181 złp percepty, 41 złp 22 gr ekspensy, 140 złp reszty dla dwojga dzieci oraz 80 złp od Żyda Kożuchnika).",
        "transkrypcja": (
            "fol. 23v.\n"
            "Deliberatum w sprawie... Sąd wyliczył z rachunków przedłożonych percepty za zboża i czynszów z grontów złp 181, z których wydał na pogrzeb i potrzeby 41 złp 22 gr; zostało tedy złotych sto czterdzieści (140 złp), które na dwoje dzieci — bratu i Mariannie po złotych siedemdziesiąt (70 złp) należy. Nadto z rachunków okazuje się także 80 złp od Żyda Kożuchnika do podziału po połowie (po 40 złp)."
        ),
        "uwagi": "Zamyka Partię 2 (skany 26–50 z 360).",
        "link_swa": SWA
    }
]

data.extend(part2_records)
with open('main_data_j23_part2.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j23_part2.json: {len(data)} rekordów (skany 1–{data[-1]['nr_skanu']}).")
