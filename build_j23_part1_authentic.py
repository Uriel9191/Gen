import json

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990144"

records = [
    {
        "nr_skanu": 1,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "Metryka początkowa",
        "data_rok": "1959",
        "data_szczegolowa": "1959-11-03",
        "kategoria": "Metryka mikrofilmu",
        "osoby_i_podmioty": ["Wojewódzkie Archiwum Państwowe w Lublinie"],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Metryka początkowa mikrofilmu AP Lublin nr 110401 (Akta Miasta Kraśnika, nr tomu 9, początek, 3 XI 1959 r.).",
        "transkrypcja": (
            "WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 9\n"
            "NR MIKROFILMU 110401\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\n"
            "POCZĄTEK\n"
            "DN. 3 M-C 11 ROK 1959 r."
        ),
        "uwagi": "Klatka tytułowa mikrofilmu.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 2,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "Metryczka akt",
        "data_rok": "1959",
        "data_szczegolowa": "1959-04-10",
        "kategoria": "Metryka archiwalna",
        "osoby_i_podmioty": ["Wojewódzkie Archiwum Państwowe w Lublinie"],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Metryczka akt WAP w Lublinie: Księga m. Kraśnika różnych czynności cywilnych, sygnatura archiwalna 9, data przygotowania 10 IV 1959 r., ilość zdjęć 349.",
        "transkrypcja": (
            "Wojewódzkie Archiwum Państwowe w Lublinie — Wzór Nr 1.\n"
            "METRYCZKA AKT\n"
            "2. Nazwa zespołu lub zbioru: Księga m. Kraśnika różnych czynności cywiln.\n"
            "3. Sygnatura archiwalna: 9\n"
            "4. Data przygotowania akt do mikrofilmowania: 10. IV. 1959 r.\n"
            "5. Ilość zdjęć: 349\n"
            "6. Nr książki kontrolnej: 110.401."
        ),
        "uwagi": "Formularz archiwalny z 1959 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 3,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "Karta informacyjna",
        "data_rok": "1959",
        "data_szczegolowa": "1959",
        "kategoria": "Metryka archiwalna",
        "osoby_i_podmioty": ["Wojewódzkie Archiwum Państwowe w Lublinie"],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Karta informacyjna mikrofilmu Kraśnik 9: łączna ilość zdjęć 349, wykaz stron pustych niefilmowanych (34, 34v, 36, 36v, 76v, 77, 110v, 114v, 147, 149v, 166v), wymiary 33 x 22,5 cm.",
        "transkrypcja": (
            "Kraśnik 9. KARTA INFORMACYJNA.\n"
            "Łączna ilość zdjęć: 349.\n"
            "Wykaz stron pustych niefilmowanych: 34, 34v, 36, 36v, 76v, 77, 110v, 114v, 147, 149v, 166v.\n"
            "Wymiary dokumentu, obmiar jednostki archiwalnej w cm (wysokość x szerokość): 33 x 22,5."
        ),
        "uwagi": "Karta kodykologiczna mikrofilmu.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 4,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "Karta tytułowa",
        "data_rok": "1669–1684",
        "data_szczegolowa": "1669–1684",
        "kategoria": "Karta tytułowa",
        "osoby_i_podmioty": ["Urząd Wójtowsko-Ławniczy Kraśnicki"],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Karta tytułowa rękopisu Nr 9: Książka różnych czynności cywilnych miasta Kraśnika z lat 1682–1684, 1680, 1678, 1676, 1675, 1671, 1670, 1679, 1669 (178 kart).",
        "transkrypcja": (
            "No 9.\n"
            "Książka różnych czynności cywilnych miasta Kraśnika z lat:\n"
            "1682–1684, 1680, 1678, 1676, 1675, 1671, 1670, 1679, 1669.\n"
            "Rękopis zawiera 178 kart."
        ),
        "uwagi": "Okładka/karta tytułowa z XIX/XX-wiecznym spisem roczników.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 5,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 1r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Pozwy i protestacje",
        "osoby_i_podmioty": [
            "Stefan Górecki",
            "Szymon Brzęczkiewic alias Bednarz",
            "Sebastian Balusiewic",
            "Stanisław Rządkowic [Rzączkowic?]",
            "Kazimierz Łożyński",
            "Marcin Dulski",
            "Maciej Pionik [Pienik?]",
            "Benedykt Kowaczek",
            "Kominkowicowie"
        ],
        "kwoty_podatki": "Zamek za 1 złp",
        "opis_pozycji": "Wpisy sądowe z 1682 r.: spór Góreckiego z Brzęczkiewicem o ogród, Balusiewica z Rządkowicem o zamek, Balusiewica z Łożyńskim o role, Dulskiego z Pionikiem oraz protestacja Benedykta Kowaczka przeciwko Kominkowicom.",
        "transkrypcja": (
            "1682. fol. 1r.\n"
            "1. Inter Stephanum Gorecki Actorem ac Simonem Brzęczkiewic alias Bednarz Citatum: Ponieważ pozwany Brzęczkiewic żadney sprawy nie produkuje do pomienionego ogroda, który Aktor kupił... żadney gradney płot oprawił tedy słusznie...\n"
            "2. Inter Hnt. Sebastianum Balusiewic Actorem ac Hnt. Stanislaum Rządkowic [Rzączkowic?] Cit.: W sprawie o przedanie zamku królewskiego [?] za złp 1, nakazuje pozwanemu oddać za dwie niedzieli.\n"
            "Actum Feria Quarta ante Octavam Corporis Christi Anno Dni 1682:\n"
            "3. Inter Hnt. Sebastianum Balusiewic Actorem ac Casimirum Łożyński Cit.: W sprawie o zadane ról w Łanie, bez dekretu odesłane między stronami.\n"
            "4. Inter Hnt. Martinum Dulski Actorem ac Mathiam Pionik [Pienik?] et Consortem ejus Cit.: W sprawie o zadanie kradzieży, odesłane do dnia piątkowego.\n"
            "5. Protestatur Benedictus Kowaczek contra Kominkowicae: Przyszedłszy przed Urząd Wójtowski Kraśnicki Benedykt Kowaczek żałobliwie protestuje przeciwko Kominkowicom z pasierbami o znieważenie słowne na rynku ('ty złodzieju, psie bracie') i groźby; apeluje do akt wójtowskich."
        ),
        "uwagi": "Kontynuacja protestacji Kowaczka na fol. 1v (#6).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 6,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 1v",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Protestacje i zeznania",
        "osoby_i_podmioty": [
            "Benedykt Kowaczek",
            "Szymon Pasierb",
            "Kominkowicowie",
            "Anna Gryzowa",
            "Zuzanna Pankowa",
            "Żyd Ablak [Ablach]",
            "Kasper Kwiecień [Kwietek?]",
            "Stanisław Mazurowski"
        ],
        "kwoty_podatki": "Nawiązka dla Żyda Ablaka",
        "opis_pozycji": "Dalszy ciąg protestacji B. Kowaczka przeciwko Kominkowicom i Sz. Pasierbowi, sprawa Anny Gryzowej przeciwko Zuzannie Pankowej oraz zeznanie Stanisława Mazurowskiego i dekret w sprawie pobicia Żyda Ablaka nad Suchynią.",
        "transkrypcja": (
            "fol. 1v.\n"
            "1. Dokończenie protestacji przeciwko Kominkowicom y Szymonowi Pasierbowi o najście i zbicie za domkiem...\n"
            "Actum Feria Sexta post Octavam Corporis Christi Anno Dni 1682:\n"
            "2. Inter Annam Gryzowa Actorem ac Hnt. Zuzannam Pankowa Citatam: W sprawie o pobicie y przezwiska, odłożone do poniedziałku.\n"
            "3. Inter Infidum Judaeum Ablak [Ablach] Actorem ac Hnt. Casparum Kwiecień [Kwietek?] Citatum: Testimonium ex parte Infidi Actoris: Stanisław Mazurowski pod sumieniem zeznał, że przed ś. Świątkami jechał do grobli nad Suchynią, gdzie konie zbiegły i Kwiecień rzucił się na Żyda Ablaka, zbił go i odarł. Decretum: Ponieważ się pokazało z relacji, Kwiecień ma Aktorowi nawiązkę oddać i szkodę zapłacić."
        ),
        "uwagi": "Wpis z piątku po oktawie Bożego Ciała 1682 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 7,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 2r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Dekrety kontumacyjne",
        "osoby_i_podmioty": [
            "Stanisław Rzączkowski",
            "Wawrzyniec Filipek",
            "Benedykt Kowaczek",
            "Wojciech Kominkowic",
            "Szymon Pasierb",
            "Wojciech Piasecki",
            "Jakub Lisek"
        ],
        "kwoty_podatki": "Nawiązka i wina sądowa",
        "opis_pozycji": "Dylacje i dekrety zaoczne (kontumacyjne) z 1682 r.: Rzączkowski przeciwko Filipkowi, Kowaczek przeciwko Kominkowicowi i Pasierbowi oraz Wojciech Piasecki przeciwko Jakubowi Liskowi o pobicie.",
        "transkrypcja": (
            "fol. 2r.\n"
            "1. Inter Stanislaum Rzączkowski Actorem ac Laurentium Philipek Citatum: Dana dylacja stronom obiema na świadki do poniedziałku.\n"
            "2. Inter Benedictum Kowaczek Actorem ac Hnt. Albertum Kominkowic et Simonem Pasierb Citatos: W sprawie o zadanie słów niepoczciwych, dylacja do poniedziałku.\n"
            "3. Contumax Albertus Lisek ex Instantia Alberti Piasecki: Wojciech Piasecki żałobliwie stawił przed sądem skargę na Jakuba Liska o zadanie ran; pozwany nie stanął, skazany na nawiązkę i wieżę.\n"
            "4. Contumax Jacobus Lisek ex Instantia Alberti Piasecki: Na terminie zawitym nie stanął, ma dać nawiązkę i nakłady duple Aktorowi.\n"
            "5. Inter Albertum Piasecki Actorem ac Jacobum Lisek Citatum: Dana dylacja na przyprowadzenie świadków."
        ),
        "uwagi": "Liczne kontumacje w sprawach o pobicie.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 8,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 2v",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Protestacje i zeznania",
        "osoby_i_podmioty": [
            "Wojciech Wardęcki",
            "Sebastian Jajczyk",
            "Anna Jajczykowa",
            "Sebastian Jasiewicz",
            "Augustyn Maraszek",
            "Frączek Babiński",
            "Paweł Dziuba [?]"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Wzajemne protestacje Wojciecha Wardęckiego i Anny Jajczykowej o pobicie dzieci i dorosłych oraz zeznania świadków (Sebastiana Jasiewicza i jałmużnika Frączka Babińskiego z Wyżnicy).",
        "transkrypcja": (
            "fol. 2v.\n"
            "1. Protestatur Hnt. Albertus Wardęcki contra Consortem suam Sebastiani Jayczyk: Wojciech Wardęcki wspólnie z małżonką swoją protestują przeciwko małżonce Sebastiana Jajczyka o pobicie małoletniego dziecka i wyzwiska; obdukcja ran.\n"
            "2. Et hic in continenti Reprotestatur Hnt. Anna Jayczykowa contra Albertum Wardęcki et Consortem ejus: Anna Jajczykowa kontraprotestuje przeciwko Wojciechowi Wardęckiemu i żonie jego o pobicie na gruncie i obdukcję ran.\n"
            "Actum Feria Secunda post Dnicam Tertiam Pentecostes [1682]:\n"
            "3. Testimonium ex parte Alberti Wardęcki: Sebastian Jasiewicz przysięgły kraśnicki zeznał o zwadzie między Jajczykową, dzieckiem Wardęckiego a Wardęcką.\n"
            "4. Testis ex parte Augustini Maraszek: Jałmużnik Frączek Babiński ze wsi Wyżnicy pod sumieniem zeznał o zwadzie między Maraszkiem a Pawłem Dziubą [?] o krowy."
        ),
        "uwagi": "Wzajemne skargi sąsiedzkie Wardęckich i Jajczyków.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 9,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 3r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Zeznania i dekrety",
        "osoby_i_podmioty": [
            "Augustyn Maraszek",
            "Jakub Młynarski",
            "Stanisław Rzączkowski",
            "Wawrzyniec Filipek",
            "Wojciech Biegaj",
            "Jan Grymuza",
            "Wojciech Wardęcki",
            "Sebastian Jajczyk"
        ],
        "kwoty_podatki": "Spór o szkody w grochu",
        "opis_pozycji": "Zeznania świadków (Jakub Młynarski o pomówieniu o czary, Wojciech Biegaj i Jan Grymuza w sporze Rzączkowskiego z Filipkiem o świnie w grochu) oraz dekrety sądowe z 1682 r.",
        "transkrypcja": (
            "fol. 3r.\n"
            "1. Secundus Testis [ex parte Maraszek]: Jakub Młynarski pod sumieniem zeznał, że Rzączkowski mówił Maraszkowi, iż ma żonę czarownicę.\n"
            "2. Testimonium ex parte Laurentii Philipek: Wojciech Biegaj pod sumieniem zeznał o świniach Rzączkowskiego w grochu Filipka.\n"
            "3. Testimonium ex parte Rzączkowski: Jan Grymuza zeznał o szkodzie w grochu przez świnie Filipka.\n"
            "Actum Feria Quarta post Octavam Pentecostes proxima Anno Dni 1682:\n"
            "4. Inter Stanislaum Rzączkowski Actorem ac Laurentium Philipek Cit.: Dekret nakazujący przysięgę pozwanemu i uwolnienie od grochu.\n"
            "5. Inter Albertum Wardęcki Actorem ac Consortem Sebastiani Jayczyk Cit.: Sprawa o pobicie na bliskim grobli przekazana na termin zawity."
        ),
        "uwagi": "Wątek oskarżenia o czary w zeznaniu Jakuba Młynarskiego.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 10,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 3v",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Dekrety i zeznania",
        "osoby_i_podmioty": [
            "Sebastian Komięga",
            "Wojciech Fox",
            "Wojciech Kominkowic",
            "Szymon Pasierb",
            "Benedykt Kowaczek",
            "Wojciech Kozaj [Kozay?]",
            "Bartłomiej Grudniewicz",
            "Józef Balusiewic [?]"
        ],
        "kwoty_podatki": "Ekspensa prawna i kara wieży",
        "opis_pozycji": "Sprawa Komięgi z Foxem, kontumacja Kominkowica i Pasierba, zeznanie Wojciecha Kozaja i dekret przeciwko B. Kowaczkowi / Kominkowicom z 1682 r. oraz relacja B. Grudniewicza.",
        "transkrypcja": (
            "fol. 3v.\n"
            "1. Inter Sebastianum Komięga Actorem ac Ingenuum Albertum Fox Cit.: Obie strony stawiły inkwizycję na bliskim grobli.\n"
            "2. Contumaces Hnt. Albertus Kominkowic et Simon Pasierb ex Instantia Benedicti Kowaczek: Skazani na ekspensę prawną za niestawiennictwo.\n"
            "Actum Feria Sexta ante Diem S. Trinitatis Anno 1682:\n"
            "3. Inter Benedictum Kowaczek Actorem ac Albertum Kominkowic et Simonem Pasierb Cit.: Testimonium ex parte Kowaczek: Wojciech Kozaj [Kozay?] pod sumieniem zeznał o zwadzie u Pasternakowego i o słowach 'ty złodzieju'.\n"
            "4. Decretum inter Benedictum Kowaczek Actorem: Dekret skazujący pozwanych za pobicie i najście domu aktora na karę wieży i nawiązkę.\n"
            "5. Relatio Hnt. Bartholomaei Grudniewic ex Instantia Infidi Josephi Balusiewic [?]: Bartłomiej Grudniewicz zeznał o słowach."
        ),
        "uwagi": "Kontynuacja procesu Kowaczka z Kominkowicami.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 11,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 4r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Protestacje i obdukcje",
        "osoby_i_podmioty": [
            "Elżbieta Kuśnierzowa",
            "Żyd Leyba",
            "Benedykt Kowaczek",
            "Wojciech Kominkowic",
            "Szymon Pasierb",
            "Krzysztof Troyczak",
            "Jakub Plewnik",
            "Jakub Kowalik"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Protestacja Elżbiety Kuśnierzowej wdowy przeciwko Żydowi Leybie o bezprawne zajęcie placu, dekret w sprawie Kowaczka z Kominkowicami oraz obdukcja ran Krzysztofa Troyczaka pobitego przez Jakuba Plewnika.",
        "transkrypcja": (
            "fol. 4r.\n"
            "1. Protestatur Hnt. Elisabeth Kuśnierzowa contra Infidum Judaeum Leyba: Wdowa Elżbieta Kuśnierzowa protestuje przeciwko Żydowi Leybie o bezprawne zajęcie placu i budowanie się na nim.\n"
            "2. Inter Benedictum Kowaczek Actorem ac Albertum Kominkowic atque Simonem Pasierb Cit.: Dekret ostateczny skazujący Kominkowica i Pasierba na wieżę i zwrot kosztów.\n"
            "Actum Feria Secunda post Dnicam S. Trinitatis Anno 1682:\n"
            "3. Obductio Vulnerum Hnt. Christophori Troyczak et Protestatio contra Jacobum Plewnik: Krzysztof Troyczak przed sądem składa obdukcję ran zadanych przez Jakuba Plewnika pod domem Jakuba Kowalika."
        ),
        "uwagi": "Dalszy ciąg obdukcji Troyczaka na fol. 4v (#12).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 12,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 4v",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Protestacje i manifestacje",
        "osoby_i_podmioty": [
            "Krzysztof Troyczak",
            "Jakub Plewnik",
            "Maciej Kępa",
            "Sebastian Maślarczyk",
            "Żyd Sender",
            "Jan Cieśla [Lignifaber]",
            "Wojciech Kamiński [?]",
            "Różek",
            "Sebastian Balusiewic",
            "Paweł Rzącki",
            "Kazimierz Plewnik",
            "Żyd Mosiek Cyrulik"
        ],
        "kwoty_podatki": "Spór o sfałszowane srebro",
        "opis_pozycji": "Dokończenie obdukcji K. Troyczaka, spory M. Kępy z S. Maślarczykiem, Żyda Sendera z Janem Cieślą o fałszywe srebro, protestacje W. Kamińskiego i S. Balusiewica oraz manifestacja Żyda Mośka cyrulika.",
        "transkrypcja": (
            "fol. 4v.\n"
            "1. Dokończenie obdukcji ran Krzysztofa Troyczaka: raz siny pod okiem lewym, drapanie na nosie, raz na głowie i włosy wyrwane.\n"
            "2. Inter Mathiam Kempa Actorem ac Hnt. Sebastianum Maślarczyk Cit.: O prawo do stodoły.\n"
            "3. Inter Infidum Judaeum Sender Actorem ac Joannem Lignifabrum [Cieślę] Cit.: Sprawa o sfałszowane srebro/obrączkę.\n"
            "4. Protestatur Hnt. Albertus Kamiński [?] contra famosum Różek: O szukanie zwady w niedzielę.\n"
            "5. Protestatur Hnt. Sebastianus Balusiewic contra Paulum Rzącki et Casimirum Plewnik: O napaść na pogrzebie.\n"
            "6. Manifestatio Infidi Judaei Mosiek (Chirurgi): Manifestacja Żyda Mośka cyrulika o pobicie pewnego furmana."
        ),
        "uwagi": "Występuje Żyd Mosiek cyrulik (chirurgus).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 13,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 5r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Kontrakt kupna-sprzedaży",
        "osoby_i_podmioty": [
            "Ubald Janaszkowic",
            "Stanisław Kasowski [Kasarski?]",
            "Sebastian Pietrusiewic",
            "Jadwiga Pietrusiewicowa",
            "Walenty Dudzic [Dudłowic?]",
            "Michał Dubikowic",
            "Szafrankowski"
        ],
        "kwoty_podatki": "112 złp",
        "opis_pozycji": "Rezygnacja i sprzedaż gruntu na przedmieściu Podlesiu z 1682 r.: Stanisław Kasowski sprzedaje grunt (nabyty od Walentego Dudzica, graniczący z Michałem Dubikowicem i ogrodem Szafrankowskiego) Sebastianowi i Jadwidze Pietrusiewicom za 112 złp.",
        "transkrypcja": (
            "fol. 5r.\n"
            "Resignatio inter Hnt. Stanislaum Kasowski [Kasarski?] ex una et Sebastianum Pietrusiewic et Hedvigim Consortes ejus ex altera.\n"
            "W Domu Sławetnego P. Ubalda Janaszkowica Wóyta y Sędziego Przysięgłego Kraśnickiego w przytomności tegoż samego y Panów Ławników... Stanisław Kasowski Mieszczanin Kraśnicki z jedney, a Sebastian Pietrusiewic z Jadwigą Małżonką z drugiey strony... sprzedał swój grunt własny z budynkiem, który kupnem nabył od Walentego Dudzica [Dudłowica?]... położony od Michała Dubikowica... na Przedmieściu nazwanym Podlesie między drogami pospolitymi... od ogrodu Szafrankowskiego... za Summę Złotych Polskich Sto Dwanaście (złp 112)...\n"
            "Zapisano y do akt podano z intromisją."
        ),
        "uwagi": "Wpis własnościowy na Podlesiu z 1682 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 14,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 5v",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Dekrety i kontumacje",
        "osoby_i_podmioty": [
            "Sebastian Maślarczyk",
            "Jakub Lis",
            "Jakub Plewnik",
            "Krzysztof Troyczak",
            "Maciej Kępa",
            "Dulkowa",
            "Instygator Urzędowy",
            "Wojciech Kmietec [Kmieć?]"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Wpisy sądowe z środy i piątku po św. Trójcy 1682 r.: kontumacja Jakuba Plewnika w sprawie Troyczaka, spory Macieja Kępy z Dulkową i Sebastianem Maślarczykiem oraz sprawa Instygatora przeciwko Wojciechowi Kmietecowi.",
        "transkrypcja": (
            "fol. 5v.\n"
            "Actum Feria Quarta post Dnicam Trinitatis Anno Dni 1682:\n"
            "1. Inter Consortem Hnt. Sebastiani Maślarczyk Actorem ac Jacobum Lis Cit.: Sprawa o szkodę.\n"
            "2. Contumax Jacobus Plewnik ex Instantia Christophori Troyczak: Skazany zaocznie za niestawiennictwo.\n"
            "3. Inter Mathiam Kempa Actorem ac uxorem Dulkową Cit.: O drzewo.\n"
            "4. Contumax Sebastianus Maślarczyk ex Instantia Laboriosi Mathiae Kempa: Skazany zaocznie.\n"
            "5. Inter Instigatorem Officii Actorem ac Albertum Kmietec [Kmieć?] Cit.: Za pewien eksces.\n"
            "Actum Feria Sexta ante Diem S. Trinitatis 1682:\n"
            "6. Inter Mathiam Kempa Actorem ac Sebastianum Maślarczyk Cit.: Spór o chrust i drzewo, naznaczony termin zawity."
        ),
        "uwagi": "Wpisy z maja/czerwca 1682 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 15,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 6r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Kontrakt kupna-sprzedaży",
        "osoby_i_podmioty": [
            "Ubald Janaszkowic",
            "Wojciech Szafrankowic",
            "Stanisław Szafrankowic",
            "Stanisław Peszek [Leszek?]",
            "Marina Peszkowa [Leszkowa?]",
            "Stanisław Pisarski alias Dubikowic",
            "Augustyn Maraszek",
            "Szymonowa Kurzelowa [Kurbielowa?]"
        ],
        "kwoty_podatki": "50 złp",
        "opis_pozycji": "Rezygnacja i sprzedaż ogrodu na Podlesiu (między ogrodem Stanisława Pisarskiego alias Dubikowica) przez Wojciecha Szafrankowica na rzecz Stanisława i Mariny Peszków za 50 złp oraz sprawa A. Maraszka przeciwko wdowie po Szymonie Kurzelu.",
        "transkrypcja": (
            "fol. 6r.\n"
            "1. Resignatio inter Ingenuum Albertum Szafrankowic ex una et Hnt. Stanislaum Peszek [Leszek?] ex altera.\n"
            "W Domu Sławetnego P. Ubalda Janaszkowica Wóyta Kraśnickiego... Wojciech Szafrankowic syn niegdy Stanisława Szafrankowica sprzedał swój grunt alias ogród w Podlesiu między drogami... aż do ogrodu Stanisława Pisarskiego alias Dubikowica... Stanisławowi Peszkowi [Leszkowi?] i Marinie małżonkom za Summę Złotych Polskich Pięćdziesiąt (złp 50)...\n"
            "Actum Feria Secunda post Dnicam post Festum S. Trinitatis Anno 1682:\n"
            "2. Inter Augustinum Maraszek Actorem ac Hnt. Relictam uxorem Simonis Kurzel [Kurbiel?]: O krowy na polu i szkodę, naznaczony termin zawity."
        ),
        "uwagi": "Kontrakt na 50 złp w Podlesiu.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 16,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 6v",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Zeznania i areszty",
        "osoby_i_podmioty": [
            "Stanisław Nawrocki",
            "Jakub Wardęcki",
            "Stanisław Solecki",
            "Wojciech Lasek",
            "Wawrzyniec Piwowarski",
            "Żyd Pinchas Muchowic",
            "Maciej Kępa",
            "Wojciech Kucha [?]",
            "Sebastian Maślarczyk"
        ],
        "kwoty_podatki": "4 złp 15 gr",
        "opis_pozycji": "Wpisy sądowe z 1682 r.: Nawrocki przeciwko Wardęckiemu o konie, areszt na rolę Kwaśnikowską, Solecki przeciwko Laskowi o zbiegłą córkę, Pinchas Muchowic przeciwko W. Piwowarskiemu oraz zeznanie W. Kuchy w sprawie Kępy z Maślarczykiem.",
        "transkrypcja": (
            "fol. 6v.\n"
            "1. Inter Stanislaum Nawrocki Actorem ac Jacobum Wardęcki Cit.: O zwrot koni i wozu.\n"
            "2. Stanislaus Nawrocki ponit Primum Arrestum na rolę Kwaśnikowską.\n"
            "3. Inter Hnt. Stanislaum Solecki Actorem ac Hnt. Albertum Lasek Cit.: O zbiegłą córkę ze służby.\n"
            "4. Contumax Hnt. Laurentius Piwowarski ex Instantia Infidi Pinchas Muchowic: O dług.\n"
            "5. Testimonium ex parte Mathiae Kempa: Wojciech Kucha [?] zeznał o zwadzie Kępy z Maślarczykiem.\n"
            "6. Inter Mathiam Kempa Actorem ac Sebastianum Maślarczyk Cit.: O drzewo i zwrot 4 złp 15 gr."
        ),
        "uwagi": "Zróżnicowane sprawy majątkowe i o służbę.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 17,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 7r",
        "data_rok": "1682",
        "data_szczegolowa": "1682-07-03",
        "kategoria": "Akta sądowe / Pełnomocnictwa i zeznania",
        "osoby_i_podmioty": [
            "Wawrzyniec Zydkowic [Łyskowic?]",
            "Żyd Pinchas Mucha",
            "Grzegorz Radomecki",
            "Stanisław Nawrocki",
            "Jan Grudniewicz",
            "Maciej Sulik [Sujlik?]",
            "Maciej Pionik",
            "Jadwiga Kłopotowa"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Wpisy z 26 VI i 3 VII 1682 r.: kontumacja W. Zydkowica na instancję Żyda Pinchasa Muchy (relacja sługi G. Radomeckiego), plenipotencja Stanisława Nawrockiego dla Jana Grudniewicza, protestacja M. Sulika i zeznanie Jadwigi Kłopotowej.",
        "transkrypcja": (
            "fol. 7r.\n"
            "Actum Feria Sexta post Festum S. Joannis Baptistae Anno 1682 [26 VI 1682]:\n"
            "1. Contumax Hnt. Laurentius Zydkowic [Łyskowic?] ex Instantia Infidi Pinchas Mucha: Relacja sługi miejskiego Grzegorza Radomeckiego o nieobecności pozwanego.\n"
            "2. Hnt. Stanislaus Nawrocki Plenipotentiarius confitetur Joannis Grudniewicz: Plenipotencja dana Janowi Grudniewiczowi.\n"
            "Actum Feria Sexta post Festum Visitationis B.M.V. Anno 1682 [3 VII 1682]:\n"
            "3. Protestatur Hnt. Mathias Sulik [Sujlik?] contra Mathiam Pionik: O niemożność popierania sprawy.\n"
            "4. Testimonium ex parte Mathiae Pionik: Jadwiga Kłopotowa zeznała o zwadzie z Pionikową w karczmie."
        ),
        "uwagi": "Daty dzienne 26 VI i 3 VII 1682 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 18,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 7v",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Akta sądowe / Dekrety i kontrakty",
        "osoby_i_podmioty": [
            "Wojciech Wardęcki",
            "Tomasz Koczanowski [Kocianowski?]",
            "Andrzej Mucha",
            "Mikołaj Mucha",
            "Stanisław Kozieł"
        ],
        "kwoty_podatki": "5 złp (dekret); 50 złp (kontrakt)",
        "opis_pozycji": "Dekret w sprawie Wojciecha Wardęckiego przeciwko Tomaszowi Koczanowskiemu (przysięga za 5 złp) oraz oblatowany kontrakt między braćmi Andrzejem i Mikołajem Muchami a Stanisławem Kozłem na sumę 50 złp.",
        "transkrypcja": (
            "fol. 7v.\n"
            "1. Inter Hnt. Albertum Wardęcki Actorem ac Thomam Koczanowski [Kocianowski?] Cit.: Sąd nakazuje pozwanemu przysiąc na 5 złotych... z Małgorzatą Złotą [?].\n"
            "2. Contractus certus per Oblatam susceptus ad Acta: Kontrakt między Andrzejem Muchą i Mikołajem braćmi rodzonymi z jednej, a Stanisławem Kozłem obywatelem kraśnickim z drugiej strony za sumę pięćdziesiąt złotych (Florenorum Quinquaginta)."
        ),
        "uwagi": "Oblata kontraktu na 50 złp.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 19,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 8r",
        "data_rok": "1682",
        "data_szczegolowa": "1682",
        "kategoria": "Kontrakt kupna-sprzedaży / Wizja szkody",
        "osoby_i_podmioty": [
            "Wojciech Wardęcki",
            "Sebastian Jajczyk",
            "Stanisław Sadzik",
            "Ubald Janaszkowic",
            "Jan Grymuza",
            "Wojciech Roszkowic [Roszhowic?]",
            "Ewa Roszkowicowa",
            "Jan Bronowski",
            "Maryanna Bronowska",
            "Marcin Biernat",
            "Piotr Turbiński alias Tkacz"
        ],
        "kwoty_podatki": "60 złp (dom i plac)",
        "opis_pozycji": "Zamknięcie sprawy Wardęckiego z Jajczykiem, wizja szkody w ogrodzie Stanisława Sadzika oraz sprzedaż domu przy ulicy koło Marcina Biernata i Piotra Turbińskiego przez Wojciecha i Ewę Roszkowiców Janowi i Maryannie Bronowskim za 60 złp.",
        "transkrypcja": (
            "fol. 8r.\n"
            "1. Inter Albertum Wardęcki et Consortem Actores ac Sebastianum Jayczyk et Consortem ejus Cit.: Nakaz zgody między stronami.\n"
            "2. Visio Damni in horto Stanislai Sadzik: Z ramienia Ubalda Janaszkowica wójta delegowani Jan Grymuza i Pisarz dokonali wizji szkody w ogrodzie Stanisława Sadzika.\n"
            "3. Resignatio inter Hnt. Albertum Roszkowic [Roszhowic?] et Evam Consortem ejus ex una et Hnt. Joannem Bronowski et Mariannam Consortem ejus ex altera: W domu Ubalda Janaszkowica wójta, Wojciech Roszkowic z żoną Ewą sprzedają dom w ulicy koło Marcina Biernata i placu Piotra Turbińskiego alias Tkacza Janowi Bronowskiemu i Maryannie za Summę Złotych Polskich Sześćdziesiąt (złp 60)."
        ),
        "uwagi": "Kontrakt na 60 złp.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 20,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 8v",
        "data_rok": "1682",
        "data_szczegolowa": "1682-07-05",
        "kategoria": "Kontrakt kupna-sprzedaży / Akta sądowe",
        "osoby_i_podmioty": [
            "Wojciech Szymek",
            "Tomasz Jasek",
            "Żyd Heliasz Mołennik [?]",
            "Wojciech Lisowski",
            "Jakub Plewnik",
            "Żyd Pinchas",
            "Zachariasz Tkacz",
            "Andrzej Krogaj [Rygaj?]",
            "Katarzyna Krogajowa [Rygajowa?]",
            "Ubald Janaszkowic",
            "Jan Grudniewicz",
            "Jan Szymanowic",
            "Sebastian Paszkowic",
            "Jan Grymuza"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Wpisy z 5 VII 1682 r.: zeznanie T. Jaska, sprawa Żyda Heliasza przeciwko W. Lisowskiej o rzeczy zaginione w pożarze, kontumacja J. Plewnika oraz kontrakt Zachariasza Tkacza z Andrzejem i Katarzyną Krogajami wobec sądu (U. Janaszkowic, J. Grudniewicz, J. Szymanowic, S. Paszkowic, J. Grymuza).",
        "transkrypcja": (
            "fol. 8v.\n"
            "Actum Feria Quarta ante Octavam Visitationis B.M.V. Anno Dni 1682 [5 VII 1682]:\n"
            "1. Testimonium ex parte Alberti Szymek: Tomasz Jasek zeznał o koniach na stawisku.\n"
            "2. Inter Infidum Judaeum Heliam Mołennik [?] Actorem ac Consortem Alberti Lisowski Cit.: O rzeczy zginione podczas ognia (poduszka, koraliki sprzedane Żydówce).\n"
            "3. Contumax Jacobus Plewnik ex Instantia Infidi Judaei Pinchas: Skazany zaocznie.\n"
            "4. Resignatio inter Hnt. Zachariam Tkacz una et Andream Krogaj [Rygaj?] et Catharinam Consortes: W domu Ubalda Janaszkowica wójta i ławników Jana Grudniewicza (prokonsula), Jana Szymanowica, Sebastiana Paszkowica i Jana Grymuzy, Zachariasz Tkacz sprzedaje grunt/dom Andrzejowi Krogajowi i Katarzynie."
        ),
        "uwagi": "Wzmianka o pożarze w mieście ('podczas ognia teraźnieyszego').",
        "link_swa": SWA
    },
    {
        "nr_skanu": 21,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 9r",
        "data_rok": "1684",
        "data_szczegolowa": "1684",
        "kategoria": "Akta sądowe / Dekret i apelacja",
        "osoby_i_podmioty": [
            "Wojciech Dziwanowski",
            "Błażej Kobierzowski [Kobierski]",
            "Stanisław Nawrocki",
            "Burgrabia Zamku Lubelskiego"
        ],
        "kwoty_podatki": "4 złp (spór o zwrot)",
        "opis_pozycji": "Dekret w sporze Wojciecha Dziwanowskiego z Kobierzowskim/Kobierskim (zwrot zatrzymanego kontusza, przysięga za 4 złp, przypis Stanisława Nawrockiego) oraz apelacja Dziwanowskiego do Trybunału Zamojskiego.",
        "transkrypcja": (
            "fol. 9r.\n"
            "...na ten czas będącego przesłuchawszy pilnie kontrowersyj stron obydwu... ponieważ pozwana małżonka Kobierskiego... przez Sąd y Dekret ImP. Burgrabiego Zamku Lubelskiego kontusz zatrzymany Aktorowi Dziwanowskiemu oddała... Aktor przysięgą... Stanisław Nawrocki przypowiadając się w tey sprawie... Aktor z tej strony o 4 złp...\n"
            "Który Dekret strona pozwana pro rato et grato przyjęła, Aktor zaś appellował do Sądów Głównych Trybunalskich Zamoyskich..."
        ),
        "uwagi": "Początek wielkiego sporu Dziwanowskiego z Kobierskim (ciąg dalszy na #22–#24).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 22,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 9v",
        "data_rok": "1684",
        "data_szczegolowa": "1684-10-06",
        "kategoria": "Akta sądowe / Protestacja",
        "osoby_i_podmioty": [
            "Wojciech Dziwanowski",
            "Błażej Kobierzowski alias Ślusarz",
            "Maryanna Kobierzowska"
        ],
        "kwoty_podatki": "Apelacja do Trybunału Zamojskiego",
        "opis_pozycji": "Zakończenie apelacji do Trybunału Zamojskiego oraz protestacja Wojciecha Dziwanowskiego z 6 X 1684 r. przeciwko Błażejowi Kobierzowskiemu alias Ślusarzowi i żonie jego Maryannie o znieważenie słowne po wyjściu z sądu.",
        "transkrypcja": (
            "fol. 9v.\n"
            "1. Dokończenie apelacji do Sądów Głównych Trybunalskich Zamoyskich.\n"
            "2. Protestatio Dziwanowskiego. Sub Actu Feria Sexta post Festum S. Francisci Confessoris proxima 1684 [6 X 1684]:\n"
            "Protestans Albertus Dziwanowski contra Blasium Kobierzowski alias Ślusarz et Mariannam Consortem ejus.\n"
            "Uczciwy Wojciech Dziwanowski obywatel kraśnicki uczynił solenną protestacją przeciwko małżonkom Kobierzowskim alias Ślusarzom... mając sprawę przed Sądem Radzieckim i Wójtowskim miasta Kraśnika (30 Sept. 1684)... którzy wyszedłszy z sądu na ustęp zelżywą gębą protestanta zprofanowali przy kupie ludzi ('ty krupkarzu, psie bracie, taki synu')..."
        ),
        "uwagi": "Data dzienna 6 października 1684 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 23,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 10r",
        "data_rok": "1684",
        "data_szczegolowa": "1684-10-07",
        "kategoria": "Akta sądowe / Kontraprotestacja i plenipotencja",
        "osoby_i_podmioty": [
            "Błażej Kobierski [Kobierzowski]",
            "Wojciech Dziwanowski",
            "Stanisław Nawrocki"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Kontraprotestacja Błażeja Kobierskiego mieszczanina lubelskiego z 7 X 1684 r. przeciwko Wojciechowi Dziwanowskiemu o bezpodstawne ciąganie po sądach oraz ustanowienie plenipotentem Stanisława Nawrockiego rajcy starszego kraśnickiego.",
        "transkrypcja": (
            "fol. 10r. Protestatio Kobierski.\n"
            "Actum Coram eodem Judicio die Sabbatino post Festum S. Francisci Confessoris proxima Anno eodem 1684 [7 X 1684].\n"
            "Do Urzędu y Akt ninieyszych Wójtowskich... przyszedłszy Błażey Kobierski z żoną i z małżonką swoją mieszczanami lubelskimi... protestował przeciwko Dziwanowskiemu... iż on do sądu w Lublinie turbował i tu do sądu kraśnickiego niewinnie zaciągnął... i apelował do Trybunału... Zlecają tę sprawę przed Urzędem na miejscu swoim Sławetnemu Stanisławowi Nawrockiemu Raycy Starszemu Kraśnickiemu..."
        ),
        "uwagi": "Kontynuacja i zamknięcie na fol. 10v (#24).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 24,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 10v",
        "data_rok": "1684",
        "data_szczegolowa": "1684-10-07",
        "kategoria": "Akta sądowe / Plenipotencja",
        "osoby_i_podmioty": [
            "Błażej Kobierski [Kobierzowski]",
            "Stanisław Nawrocki",
            "Wojciech Dziwanowski"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Zakończenie plenipotencji Błażeja Kobierskiego dla Stanisława Nawrockiego przeciwko Wojciechowi Dziwanowskiemu (7 X 1684 r.).",
        "transkrypcja": (
            "fol. 10v.\n"
            "...swemu dając mu moc y władzę y zupełną plenipotencyą in Juris absolutissimam z pomienionym Dziwanowskim sprawę kończyć, krzywd y strat dochodzić jako najlepiej będzie mógł. Co do akt jest zapisano y przyjęto."
        ),
        "uwagi": "Większa część karty niezapisana.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 25,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 11r",
        "data_rok": "1684",
        "data_szczegolowa": "1684",
        "kategoria": "Akta sądowe / Zeznania i protestacje",
        "osoby_i_podmioty": [
            "Wojciech Piasecki",
            "Jakub Lasek [Lisek?]",
            "Jakub Młynarski",
            "Jakub Kowalik",
            "Krystyna Ćwiklina",
            "Zuzanna Pankowa"
        ],
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Zeznania świadków (Jakub Młynarski i sługa miejski Jakub Kowalik) w sprawie Wojciecha Piaseckiego przeciwko Jakubowi Laskowi oraz protestacja Krystyny Ćwikliny przeciwko Zuzannie Pankowej o zniesławienie.",
        "transkrypcja": (
            "fol. 11r.\n"
            "1. Inter Hnt. Albertum Piasecki ac Jacobum Lasek Cit.: Dana dylacja na świadków. Testimonium ex parte Alberti Piasecki: Pierwszy Jakub Młynarski pod sumieniem zeznał, że Lasek wołał złodziejami na Piaseckiego i bił się z nim. Secundus Testis: Jakub Kowalik sługa urzędu kraśnickiego toż samo zeznał.\n"
            "2. Actum Feria Quarta ante Festum Ascensionis Christi Dni: Protestatur Hnt. Christina Ćwiklina contra Zuzannam Pankowa: Krystyna Ćwiklina przed urzędem żałobliwie protestuje przeciwko Zuzannie Pankowej o wyzwiska ('czarownica, syn bękart')."
        ),
        "uwagi": "Zamyka Partię 1 (skany 1–25 z 360).",
        "link_swa": SWA
    }
]

with open('main_data_j23_part1.json', 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j23_part1.json: {len(records)} rekordów (skany 1–{records[-1]['nr_skanu']}).")
