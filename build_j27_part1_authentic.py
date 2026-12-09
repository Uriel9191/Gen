import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990213"

records = [
    {
        "nr_skanu": "1",
        "pagina": "Metryka początkowa",
        "data_rok": "1959",
        "osoby_i_podmioty": "",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Karta tytułowa mikrofilmu Wojewódzkiego Archiwum Państwowego w Lublinie (Akta Miasta Kraśnika, nr tomu 11, nr mikrofilmu 110360, początek, 11 IX 1959 r.).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "WOJEWÓDZKIE\n"
            "ARCHIWUM PAŃSTWOWE\n"
            "LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 11\n"
            "NR MIKROFILMU 110360\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\n"
            "POCZĄTEK\n"
            "DN. 11 M-C 9 ROK 1959 r."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "2",
        "pagina": "Metryczka mikrofilmowa",
        "data_rok": "1959",
        "osoby_i_podmioty": "",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Formularz metryczki archiwalnej (Wzór 1): Księga m. Kraśnika Protokół Dekretów, sygnatura archiwalna 11, data przekazania do mikrofilmowania 1 IV 1959 r., ilość zdjęć 152, nr mikrofilmu 110360.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Wojewódzkie Archiwum Państwowe w Lublinie\n"
            "Wzór 1\n"
            "Wypełnia archiwum\n"
            "1. Nazwa Archiwum\n"
            "2. Nazwa zespołu lub zbioru: Księga m. Kraśnika Protokół Dekretów\n"
            "3. Sygnatura archiwalna: 11\n"
            "4. Data przekazania akt do mikrofilmowania: 1.IV.1959 r.\n"
            "5. Ilość zdjęć: 152\n"
            "6. Nr książki kontrolnej: 110.360\n"
            "Wypełnia stacja mikrofilmowa\n"
            "1. Fotografowano dnia\n"
            "2. K.T. przyjęła całość\n"
            "3. Data przekazania do magazynu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "3",
        "pagina": "Karta informacyjna",
        "data_rok": "1959",
        "osoby_i_podmioty": "",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Karta informacyjna mikrofilmu (Kraśnik 11): łączna ilość zdjęć 152, wykaz stron pustych niefilmowanych: 6v, 77v; wymiary jednostki archiwalnej 31 x 20 cm.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Kraśnik 11\n"
            "KARTA INFORMACYJNA\n"
            "Łączna ilość zdjęć: 152\n"
            "Wykaz stron pustych niefilmowanych:\n"
            "6v, 77v,\n"
            "Wymiary dokumentu, obmiar jednostki archiwalnej\n"
            "w cm. wysokość x szerokość 31 x 20"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "4",
        "pagina": "Okładka przednia",
        "data_rok": "1700",
        "osoby_i_podmioty": "",
        "kategoria": "Okładka / Kodykologia",
        "opis_sprawy": "Ciemna karta oprawy przedniej księgi wójtowsko-ławniczej (czystopisu) z widocznymi przetarciami na prawej krawędzi.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": "[karta oprawy przedniej — niemal całkowicie czarna, z drobnymi przetarciami na prawej krawędzi bez czytelnego tekstu]",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "5",
        "pagina": "fol. 1r",
        "data_rok": "1700",
        "osoby_i_podmioty": "[Szymon Budzikowski / Szymona Budzikos?], [Piotr Tokarczyk / Piotra Tokarczyka], [Jakub Pacanek / Jakuba Pacanka?], [Tomasz Stasiak / Tomasza Stasiaka], [Maryanna Stasiakowa / Maryanny matki]",
        "kategoria": "Protestacja",
        "opis_sprawy": "Pierwsza karta księgi (1700 r.): zatarty początek wpisu oraz protestacja przed urzędem wójtowsko-ławniczym kraśnickim (Feria Quarta post Dominicam Passionis Quadrag. 1700) w imieniu dzieci i opiekunów (Szymon Budzikowski, Piotr Tokarczyk, Jakub Pacanek, Tomasz Stasiak i matka Maryanna) o włamanie do komory i zabranie sprzętów domowych.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[górne wiersze mocno zatarte, ledwo czytelne:]\n"
            "... in forma protestationis solita ...\n"
            "Actum Coram Officio Advocatiali\n"
            "Scabinali Crasnicensi Feria Quarta\n"
            "post Dominicam Passionis Quadrag.\n"
            "proxima Anno Domini Millesimo\n"
            "Septingentesimo [1700]\n"
            "Przed Sądem y Aktami mieyskiemi Woytowskiemi\n"
            "y Ławniczemi Krasnickiemi w osobie swey przy\n"
            "... Szymona [Budzikos? / Budzikowskiego?] y Małzonka w przytomnosci\n"
            "Piotra Tokarczyka Przedmieszczanina y\n"
            "Macieia y Jakuba [Pacanka?] synowie ...\n"
            "mieysca niemaiący z choroby od Boga nawiedzo\n"
            "nego Opiekunow ... przed tymże urzędem\n"
            "... Tomasza Stasiaka y Maryanny matki ...\n"
            "solennie protestowali się oto że Oni synowie\n"
            "swoich Szymona y innych przechowaią ...\n"
            "bie ktorzy szkody rożne sąsiadom czynią ...\n"
            "nowie protestuiącym się powazyli się ...\n"
            "sposobem dobyc się do Komory tamże rożne\n"
            "cenne sprzęty domowe zabrać ... na ostatku\n"
            "tenże sobie na statych bo pomienieni ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "6",
        "pagina": "fol. 1v",
        "data_rok": "1700",
        "osoby_i_podmioty": "[Wojciech Zdebiowicz / Woyciech Zdebiowicz Pisarz Mieyski Krasnicki], [Adam Zdebiowicz / Adama Zdebiowicza], [Wojciech Kudrel / Woyciechowi Kudrelowi], [Zofia Kudrelowa / Zofii małżonkom], [Stanisław Szafranek / Stanisława Safranka], [Wojciech Jardzyk / Woyciecha Jardzyka]",
        "kategoria": "Sprzedaż gruntu",
        "opis_sprawy": "Dokończenie łacińskiej protestacji z fol. 1r; wpis z czwartku po Niedzieli Męki Pańskiej 1700 r.: pisarz miejski kraśnicki Wojciech Zdebiowicz zeznaje rezygnację gruntu po Adamie Zdebiowiczu na przedmieściu Zarzyce (między Stanisławem Szafrankiem a Wojciechem Jardzykiem) na rzecz Wojciecha Kudrela i żony Zofii.",
        "kwoty_i_podatki": "kwota wpisana na dalszej karcie / zatarta",
        "transkrypcja": (
            "... [dokończenie protestacji po łacinie:] ...\n"
            "Cuius Protestationis venia ... praesentavit ...\n"
            "comprobare parati protestantes\n"
            "damno iure mediante vindicaturus.\n"
            "Actum Coram Officio Advocatiali\n"
            "et Scabinali Crasnicensi Feria Quin\n"
            "ta post Dominicam Passionis Qua\n"
            "drag. proxima Anno Domini Mil\n"
            "lesimo Septingentesimo.\n"
            "Przed Urzędem y Aktami ninieyszemi Woytow\n"
            "skiemi y Ławniczemi Krasnickiemi w osobie swo\n"
            "iey stanąwszy Ucciwy Woyciech Zdebiowicz Pi\n"
            "sarz Mieyski Krasnicki zdrowym Umysłem na\n"
            "Ciele dobrowolnie zeznał praesentibusque zeznaje\n"
            "Iz On dobra swoie własne przez Adama Zdebio\n"
            "wicza ad praesens przytomnego do zapisu niney\n"
            "szego stosuiąc się Ucciwemu Woyciechowi Ku\n"
            "drelowi y Zofii małżonkom za summe złotych\n"
            "polskich ... z przydzielenia roli leżącey między\n"
            "miedzami Ucciwych Stanisława Safranka z ie\n"
            "dney a Woyciecha Jardzyka z drugiey strony\n"
            "na Przedmiesciu Zarzyce nazwanego przedali dali daro[wali]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "7",
        "pagina": "fol. 2r",
        "data_rok": "1700",
        "osoby_i_podmioty": "[Paweł Słomkowski / Sławetny Pan Paweł Słomkowski Ławnik], [Wojciech Grzymałowski / Sławetny Pan Woyciech Grzymałowski], [Jan Onupkowicz / Jan Onupkowicz Radca], [Boruch / Nieewiernym Boruchem Zydem], [Marcin Rymarczyk / Rymarczyk]",
        "kategoria": "Protestacja / Spór sądowy",
        "opis_sprawy": "Dokończenie rezygnacji gruntu na Zarzyce; protestacja ławnika Pawła Słomkowskiego o powołaniu świadków przy burmistrzu i radcach Wojciechu Grzymałowskim i Janie Onupkowiczu oraz szkodzie z długu nieboszczyka; początek sprawy Borucha Żyda przeciw Marcinowi Rymarczykowi.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "zostawiaiąc ani excepuiąc y owszem w polskie\n"
            "prawo na pomienionych Kupcow doświadczonych\n"
            "ymci mocą własną intromissyi dopuszczaiąc\n"
            "Za którą od wszelkich impeticyi zapisuią\n"
            "się ... in forma Juris ... quam plenissi\n"
            "ma et perfectissima.\n"
            "Sub eodem Actu\n"
            "Przed Sądem y Aktami ninieyszemi Woytowskiemi y Ławniczemi\n"
            "Krasnickiemi w osobie swoiey przyszedłszy\n"
            "Sławetny Pan Paweł Słomkowski Sądowy y Kra\n"
            "snicki Ławnik ... dowiedziało się od tych\n"
            "ludzi ... przysięgali że Sławetny Pan Woyciech\n"
            "Grzymałowski y Jan Onupkowicz Radca y Burmi\n"
            "strz będąc przy tey sprawie tym świadkom od\n"
            "gadzali po stronie ... odpowiadali Ucciwi\n"
            "y kto tako nie dosięga sprawie in foro compe\n"
            "tenti ... za tamowanie\n"
            "sprawy ztąd szkody nie znosi protestant dla\n"
            "ich impeticyi dlaczego ... długu swe\n"
            "go ... Nieboszczyka ... y rze\n"
            "czy ... iterum atque iterum\n"
            "protestant ... in forma proce\n"
            "ssionis ... quam plenissima et perfectissima.\n"
            "Inter Boruch et Rymarczyk.\n"
            "W sprawie y Akcyi między Niewiernym Boruchem\n"
            "Zydem Obywatelem Krasnickim a Ucciwym Mar..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "8",
        "pagina": "fol. 2v",
        "data_rok": "1700",
        "osoby_i_podmioty": "[Stanisław Grymuza / Sławetny Stanisław Grymuza Burmistrz dawny Krasnicki], [Anna Żebrówna / Anna Zebrowna Małżonkowie], [Wojciech Zdebiowicz / Ucciwemu Woyciechowi Zdebiowiczowi]",
        "kategoria": "Sprzedaż nieruchomości",
        "opis_sprawy": "Dokończenie zapisu z fol. 2r (od drogi publicznej przedmiejskiej aż do granic wyżnickich); sprzedaż ogrodu Wojcierzowskiego na przedmieściu kraśnickim przez dawnego burmistrza Stanisława Grymuzę i Annę Żebrównę Wojciechowi Zdebiowiczowi za 160 zł polskich.",
        "kwoty_i_podatki": "160 zł polskich (cena ogrodu Wojcierzowskiego)",
        "transkrypcja": (
            "wali wiecznemi czasy ... grunta ... mie\n"
            "czyniąc od drogi publiczney Przedmieyskiey aż\n"
            "do granic Wyznickich wolne nie zawiedzione ani\n"
            "żadnym długiem nie obciązone pomienionym Kupcom\n"
            "y Onych Sukcessorom przedali darowali obadwa\n"
            "Syn z Oycem Intromissyi dopuscili Za którą\n"
            "kola impeticyi ... opusciunt sese\n"
            "tuituros ... in forma Juris Venditores ac pro Evictio\n"
            "ne cautione quam plenissima et perfectissima.\n"
            "Sub eodem Actu.\n"
            "Przed Urzędem y Aktami ninieyszemi Woytow\n"
            "skiemi y Ławniczemi Krasnickiemi w osobach\n"
            "swoich stanąwszy Sławetny Stanisław Grymuza\n"
            "Burmistrz dawny Krasnicki y Anna Zebrowna\n"
            "Małżonkowie zdrowi na Cielech y Umysłach\n"
            "będący Jasnie Jawnie dobrowolnie zeznali pre\n"
            "sentibusque zeznaią Iż Oni dobra swoie własne\n"
            "specifice Ogrod Woycierzowski seu We\n"
            "olonowski z dawna nazwany tu na Przedmie\n"
            "sciu Krasnickim leżący z jego należytościami Uc\n"
            "ciwemu Woyciechowi Zdebiowiczowi y Jego Suk\n"
            "cessorom za summę złotych polskich sto szesc\n"
            "dziesiąt monety w Koronie idącey wolny nie\n"
            "zawiedziony Ani długami y Wyderkaffami nie\n"
            "obciązony ... oblioni przedali daro\n"
            "wali ... przedaią daią daruią\n"
            "ku sobie prawa wolności uzywania nie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "9",
        "pagina": "fol. 3r",
        "data_rok": "1700",
        "osoby_i_podmioty": "[Marcin Rymarczyk / Rymarczyka], [Boruch / Boruchem Zydem], [Matyasz Plewik / Matyaszem Plewikiem], [Wojciech Skalski / Woyciechem Skalskim], [Stanisław Tyrawski / Stanislaum Tyrawski]",
        "kategoria": "Dekret / Spór sądowy",
        "opis_sprawy": "Dokończenie dekretu przeciw Marcinowi Rymarczykowi (nakaz oddania 3 zł lub sukni oraz sprawa z Boruchem o kaszę); dekret w sprawie Matyasza Plewika przeciw Wojciechowi Skalskiemu o 8 zł długu i koszty; rozpoczęcie wpisu sprawy szlachetnego Stanisława Tyrawskiego z małżonką (Feria Sexta post Dominicam Laetare 1700).",
        "kwoty_i_podatki": "3 zł (Rymarczyk); 8 zł (Plewik vs Skalski)",
        "transkrypcja": (
            "... snow Rymarczyka Sąd ninieyszy nakazał aby pozwa\n"
            "ny złoty 3 y ... in instanti oddał także zło\n"
            "tych trzy co suknie sub poena ... odbieraiąc\n"
            "Inter eosdem.\n"
            "W sprawie y Akcyi między Niewiernym Boruchem\n"
            "Żydem Aktorem z iedney A Marcinem Rymarczykiem\n"
            "z drugiey strony pozwanym o kaszę ... alio\n"
            "mo ... quatenus ... Citatus ...\n"
            "płacić ... rąk ... aktorowi\n"
            "nieidzie.\n"
            "Inter Matiam Plewik Actorem\n"
            "W sprawie między Ucciwym Matyaszem Plewi\n"
            "kiem Aktorem A Woyciechem Skalskim pozwa\n"
            "nym de ... adradzi Urząd ... dekretuje\n"
            "pozwany złotych osm polskich z Kosztami Akto\n"
            "rowi ... drogę czyniąc niemu\n"
            "Exactorowi zachować ... sub rigore\n"
            "Actum Coram Officio Advocatiali et Scabinali\n"
            "Crasnicensi Feria Sexta post Dominicam\n"
            "Laetare Quadragesimalem proxima Anno\n"
            "Domini Millesimo Septingentesimo\n"
            "Inter Honoratum Stanislaum Tyrawski Acto\n"
            "rem ab una et Honoratam Consortem suam ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "10",
        "pagina": "fol. 3v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Anna Zamoyska / Jasnie Wielmozney JeyMci Pani Anny z Gnińskich Zamoyskiey Podskarbiney Wielkiey Koronney], [Jan Świrski / JM Pana Jana Swinskiego?], [Wojciech Grzymałowski / P. Grzymałowskiego Rezydenta], [Małoński / P. Małońskiego]",
        "kategoria": "Elekcja / Rachunki miejskie",
        "opis_sprawy": "Uroczyste otwarcie elekcji magistratu i rozliczenia rachunków miejskich z dnia 19 I 1701 r. z woli Anny z Gnińskich Zamoyskiej podskarbiny wielkiej koronnej: przegląd percept i ekspens za rok 1700 (uchwała 2000 zł, remanent po P. Grzymałowskim 293 zł 27 gr oraz z r. 1699 po P. Małońskim 195 zł 17 gr — razem 489 zł 14 gr).",
        "kwoty_i_podatki": "2000 zł (uchwała roczna); 293 zł 27 gr + 195 zł 17 gr = 489 zł 14 gr (remanenty)",
        "transkrypcja": (
            "Działo się dnia dziewiętnaste\n"
            "go Miesiąca Stycznia Roku Panske\n"
            "go Tysiącznego Siedmsetnego Pierwszego\n"
            "Czyniąc dosyć funkcyi moiey stosuiąc się oraz\n"
            "do praw y Przywilejow Miasta Krasnika z\n"
            "woli Jasnie Wielmozney JeyMci Pani Anny\n"
            "z Gnińskich Zamoyskiey Podskarbiney\n"
            "Wielkiey Koronney, Gnienskiey, Bolimow\n"
            "skiey, Płockiey, Żydaczewskiey Starosciney\n"
            "zjechałem na Elekcyą Magistratu, do\n"
            "ktorey niżelim przystąpił w przod Rachun\n"
            "ki Percept y Expens od PP. Burmistrzow\n"
            "odebrałem, ktorych Rachunkow takowa\n"
            "kładzie się specyfikacya.\n"
            "Z przeszłoroczney Elekcyi do Kommissyi, kto\n"
            "ra się przez mnie y JM Pana Jana [Swinskiego?]\n"
            "expensowała uchwalono było poboru\n"
            "na zł. 2000. z tychże dał calculum P. Grzy\n"
            "małowski Rezydent na ten czas według\n"
            "rachunku summy tey zostało było na Re\n"
            "manentach między Pospólstwem fl. 293 gr 27\n"
            "Remanentu także między Pospólstwem\n"
            "ex Anno 1699 było ze składki na sto\n"
            "tył tysiąc za rezydencyi natenczas\n"
            "P. Małońskiego uchwaloney — fl. 195 gr 17\n"
            "In Summa fl. 489 gr 14."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "11",
        "pagina": "fol. 4r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Wojciech Grzymałowski / P. Grzymałowskiego Rezydenta], [Andrzej Kopecki / IMci Panu Andrzejowi Kopeckiemu]",
        "kategoria": "Rachunki miejskie",
        "opis_sprawy": "Dalszy ciąg rozliczenia remanentów (niewybrane 67 zł, residuum 482 zł 15 gr przeznaczone na składkę komisji z maja 1700 r.) oraz Percepta i Expensa za rezydencji P. Grzymałowskiego: z uchwały 2000 zł po potrąceniu długów zostało 1600 zł, z czego wypłacono IMci Panu Andrzejowi Kopeckiemu 350 zł i Żydom 566 zł 20 gr.",
        "kwoty_i_podatki": "67 zł (niewybrane); 482 zł 15 gr (residuum); 1600 zł (percepta Grzymałowskiego); 350 zł (A. Kopecki); 566 zł 20 gr (Żydom)",
        "transkrypcja": (
            "Na też Remanenta niewybrali ba\n"
            "wili tylko fl. 67 —\n"
            "Któremi długi winne popłacono w\n"
            "racie, a in parte Dłużnikom się\n"
            "niekazało aby od dziesiątnowych\n"
            "biorących długach swoich na co dało\n"
            "im Regestryk ręką moią podpisane.\n"
            "Residuum tego Remanentu fl. 482\n"
            "gr 15 zostało dla Pospolstwa dłu\n"
            "gu. Następuią Składki wybierane\n"
            "do Kommissyi d. 7 Maii Anno 1700\n"
            "odprawioney do tego czasu.\n"
            "Percepta do rąk P. Grzyma\n"
            "łowskiego Rezydenta.\n"
            "Stanęła Uchwała na fl. 2000, ale że\n"
            "ludzi po exekwowaniu tych Uchwał\n"
            "ktore na zapłacenie długow u bez\n"
            "Katolikow zaciągnionych bywaią sta\n"
            "nowione, dla tego wytrąciwszy na\n"
            "te grosz na nich przychodzący, zo\n"
            "stało do wybrania od Pospolstwa fl. 1600.\n"
            "Expensa tey Summy.\n"
            "Zapłacono długu winnego IMci Panu An\n"
            "drzeiowi Kopeckiemu — fl. 350\n"
            "Żydom oddano długu winnego — fl. 566 gr 20"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "12",
        "pagina": "fol. 4v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Gorayski / Gorayskiemu], [Pinkwas / Pinkwasowi Arendarzowi], [Szypek / Szypkowi Arendarzowi], [Adam Połokowicz / P. Połokowicza Rezydenta], [Wojciech Grzymałowski / P. Grzymałowskiego]",
        "kategoria": "Rachunki miejskie",
        "opis_sprawy": "Dokończenie ekspensy P. Grzymałowskiego (Podstarościemu stróżkiemu 88 zł 10 gr, Gorayskiemu 13 zł, arendarzowi Pinkwasowi 33 zł, arendarzowi Szypkowi 30 zł 10 gr, P. Połokowiczowi 157 zł 27 gr, reszty u pospólstwa 366 zł 16 gr, remanent 16 zł — łącznie 1600 zł) oraz Percepta P. Połokowicza (1600 zł + 157 zł 27 gr = 1757 zł 27 gr).",
        "kwoty_i_podatki": "88 zł 10 gr, 13 zł, 33 zł, 30 zł 10 gr, 157 zł 27 gr, 366 zł 16 gr, 16 zł (suma 1600 zł); 1757 zł 27 gr (percepta Połokowicza)",
        "transkrypcja": (
            "Podstarościemu Strożkiemu dłu\n"
            "gu oddano — fl. 88. 10.\n"
            "Gorayskiemu ad rationem długu — fl. 13.\n"
            "Pinkwasowi Arendarzowi długu kto\n"
            "ry w domach miewa za stracony do dłu\n"
            "gow nie wchodzi — fl. 33.\n"
            "Szypkowi Arendarzowi także — fl. 30. 10\n"
            "P. Połokowicz za rezydencyi swoiey\n"
            "wybrał, ktore się w Perceptę jego\n"
            "in pra kładą — fl. 157. 27\n"
            "Na resztach zostało, to iest co\n"
            "wybrać nie mogł inopiae in quia\n"
            "Pospólstwa — fl. 366. 16\n"
            "Remanet u P. Grzymałowskiego — fl. 16\n"
            "Te się na dług Żydom uiechały.\n"
            "Summa fl. facit fl. 1600\n"
            "Percepta do rąk P. Poło\n"
            "kowicza Rezydenta.\n"
            "Stanęła Uchwała na fl. 2000 ale\n"
            "z tey racyi jako się wyżey położy\n"
            "ło nie wybierał tylko — fl. 1600\n"
            "Po skończoney Rezydencyi P. Grzy\n"
            "małowskiego wybrał z pierwszey U\n"
            "chwały na fl. 2000 — fl. 157. 27.\n"
            "Summa fl. 1757. 27."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "13",
        "pagina": "fol. 5r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Adam Połokowicz / R. Adam Połokowicz], [Jan Majowski / Sławetny Jan Maionski?], [Wojciech Grzymałowski / R. Woyciech Grzymałowski], [Wawrzyniec Pilaszkiewicz / R. Wawrzyniec Pilaszkowic], [Stanisław Szczutkowicz / R. Stanisław Szczutkowicz], [Jan Barankiewicz / P. Jan Barankiewicz]",
        "kategoria": "Elekcja / Rachunki miejskie",
        "opis_sprawy": "Ekspensa P. Połokowicza z sumy 1757 zł 27 gr (1474 zł 7 gr wykazane regestrem, 269 zł 15 gr dla pospólstwa, 14 zł 5 gr remanentu = 1757 zł 27 gr), wzmianka o niewybranej składce 160 zł oraz wynik elekcji magistratu na rok 1701: wójt Jan Majowski, burmistrzowie Adam Połokowicz, Wojciech Grzymałowski, Wawrzyniec Pilaszkiewicz, Stanisław Szczutkowicz i deputat trybunalski Jan Barankiewicz.",
        "kwoty_i_podatki": "1474 zł 7 gr + 269 zł 15 gr + 14 zł 5 gr = 1757 zł 27 gr; 160 zł (składka niewybrana)",
        "transkrypcja": (
            "Expensa tey Summy.\n"
            "Pokazał expensę Regestrem wy\n"
            "kazanym z długami popłaconemi — fl. 1474. 7\n"
            "Wybrał dobrał ludzi dla Pospolstwa — fl. 269. 15\n"
            "Remanet przy P. Połokowiczu — fl. 14. 5\n"
            "Summa fl. facit fl. 1757. 27.\n"
            "Uchwalona iest także składka na\n"
            "złotych sto szesdziesiąt, ale że nie\n"
            "iest in toto wybrana dla tego\n"
            "z niey Rachunek reservatur do\n"
            "przyszłoroczney circa electionem kal\n"
            "kulacyi. Do skończonych tedy ma\n"
            "do iednego Rachunkow do Elek\n"
            "cyi przystąpiłem.\n"
            "Na Urząd Woytowski\n"
            "Sławetny Jan [Maionski? / Majowski?] confirmowany.\n"
            "Na Urząd Burmistrzowski.\n"
            "1. R. Adam Połokowicz.\n"
            "2. R. Woyciech Grzymałowski.\n"
            "3. R. Wawrzyniec Pilaszkowic.\n"
            "4. R. Stanisław Szczutkowicz.\n"
            "Deputat na Sądy Trybunału\n"
            "Zamoyskiego P. Jan Barankiewicz."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "14",
        "pagina": "fol. 5v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Wawrzyniec Pilaszkiewicz / Pilaszkowic], [Stanisław Szczutkowicz / Szczutkowicz]",
        "kategoria": "Elekcja / Ordynacja",
        "opis_sprawy": "Dalszy ciąg aktu elekcyjnego z 19 I 1701 r.: obowiązek wyboru szafarza miejskiego i zdolnego pisarza, zaprzysiężenie nowo obranych rajców i burmistrzów Pilaszkiewicza i Szczutkowicza na prawo magdeburskie oraz pierwszy punkt ordynacji komisarza dla magistratu (ochrona ubogich, naprawa dróg publicznych, zakaz niepotrzebnych ekspens i prywatnych targic).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Szafarza któryby według Sumienia y potrze\n"
            "by Miasta wybierał podatki Magi\n"
            "strat powinien obrać.\n"
            "Pisarza także hunc Officio idoneum Ma\n"
            "gistrat starać się będzie aby miał.\n"
            "Nowo tedy obrany Magistrat albo\n"
            "raczey Burmistrze dwa to iest Pilasz\n"
            "kowic y Szczutkowicz jurament na ro\n"
            "tę w Prawie Maydeburskim opisaną\n"
            "odprawili. Po odprawioney też mo\n"
            "do sedmio Elekcyi, te się daią Magi\n"
            "stratowi Ordynacye.\n"
            "1. Przy przeszłoroczney Elekcyi do conser\n"
            "wacyi dobrego porządku dały się były\n"
            "ordynacye, te że ad effectum niewszy\n"
            "stkie, ob negligentiam Magistratu meriti\n"
            "powinni by byli karani, ob spem iednak\n"
            "correctionis onym indultum, ea conditi\n"
            "one aby wszystkim punctom dosyć uczy\n"
            "nili, osobliwie w postanowieniu sądziech\n"
            "exclusis miserabilibus personis, w napra\n"
            "wowaniu drog publicznych, w wstrzymaniu\n"
            "się od niepotrzebnych expens y targicyi\n"
            "prywatnych, bo inaczy surowo oto Ma\n"
            "gistrat karany będzie, ieżeli tego prze\n"
            "strzegac nie będzie, y w Rachunkach da\n"
            "Bog przyszłych przyjęto nie będzie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "15",
        "pagina": "fol. 6r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Jan Świrski / Jan Swirski?]",
        "kategoria": "Elekcja / Ordynacja",
        "opis_sprawy": "Punkty 2–6 ordynacji pokomisyjnej z 19 I 1701 r.: nakaz dokończenia budowy ratusza (50 zł oddane już przez Żydów), zakaz wydawania z publicznych składek na prywatne potrzeby z wyjątkiem płacy pisarzowi i słudze miejskiemu, terminowość wybierania uchwał bez remanentów, powołanie się na komisję z 7 V 1700 r. oraz uchwała na 1000 zł na spłatę długów żydowskich z podpisem komisarza.",
        "kwoty_i_podatki": "50 zł (od Żydów na ratusz); 1000 zł (uchwała na długi żydowskie)",
        "transkrypcja": (
            "2. Ratusz zaczęty, aby iako nayprędzey był skoń\n"
            "czony sumptem samym Katolikow, poniewasz iusz\n"
            "według Commissyi Żydzi oddali do rąk Magistra\n"
            "tu Złotych Pięcdziesiąt.\n"
            "3. Banione, Sateczne, Solowe Magistrat wybierać\n"
            "może z tego prowentu Pisarzowi y Słudze miey\n"
            "skiemu płacić powinien, a z publicznych składek\n"
            "na prywatne expensa chłoskie, y wyrażone salaria\n"
            "nic nie wydawać.\n"
            "4. W wybieraniu Uchwał mieyskich, aby był Magi\n"
            "strat pilny, żeby tych Remanentow zbytecznych\n"
            "nie zostawało, nikomu w wybieraniu nie folgować\n"
            "exceptis miserabilibus którzy nie mogą dac.\n"
            "5. Ponieważ w Commissyi die septima Maii An\n"
            "no Millesimo Septingentesimo expedyowaney, ma\n"
            "ią dostateczną informacyą iako postępować sobie\n"
            "Magistrat in promovendo bono ordine, dla tego wszyst\n"
            "kie w niey wypisane puncta reasumuią y według nich\n"
            "aby się sprawowano przykazuię.\n"
            "6. Uchwały na złotych Tysiąc aby zaraz po spisaney\n"
            "tymże Magistrat postanowił a to na zapłacenie dłu\n"
            "gow pozostałych, osobliwie Skarbowi, który ia od Ży\n"
            "dow wziąłem. Na co dla lepszey wiary ręką\n"
            "własną podpisatem się w Krasniku die et ut supra.\n"
            "[Jan Swirski? / Jan Swięcicki?] mpp."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "16",
        "pagina": "fol. 7r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Jan Majowski / Joannis Maiowski Advocati], [Jan Barankowicz / Joannis Barankowic], [Stefan Czutkowicz / Stephani Czutkowic], [Wojciech Boszkiewicz / Alberti Boszkiewic? Scabini], [Jakub / Niewiernym Jakubem Zydem], [Wojciechowa Szyryna / Ucciwa Woyciechowa Szyryna?], [Izrael / Niewiernym Izraelem Zydem Obywatelem Krasnickim], [Paweł Szafranko / Pawłem Safrankiem?], [Szymon Manakowicz / Niewiernym Szymonem Manakowiczem?]",
        "kategoria": "Dekret / Dylacja",
        "opis_sprawy": "Sesja sądu wójtowsko-ławniczego z 28 I 1701 r. (wójt Jan Majowski, ławnicy Jan Barankowicz, Stefan Czutkowicz, Wojciech Boszkiewicz): sprawa Żyda Jakuba przeciw Wojciechowej Szyrynie o zabranie drzewa, sprawa Żyda Izraela przeciw Pawłowi o dług i skórę wołową oraz początek sprawy Szymona Manakowicza.",
        "kwoty_i_podatki": "dług z karty (sprawa Izraela)",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et\n"
            "Scabinali Crasnicensi Feria Sexta post Fe\n"
            "stum Conversionis S. Pauli Apostoli Anno Domini\n"
            "Millesimo Septingentesimo Primo. In praesentia\n"
            "Famatorum Joannis Maiowski\n"
            "Advocati Crasnicensis, Joannis Barankowic\n"
            "Niednocis, Stephani Czutkowic Scabini\n"
            "Noviter electorum Alberti Boszkiewic\n"
            "W sprawie y Akcyi między Niewiernym Jakubem Żydem\n"
            "Dzierżawcą Wapiennym Stanu wolnego A Ucciwą\n"
            "Woyciechowską [Szyryną?] wdową o zabranie pewne drze\n"
            "wa ... Zydowskiego zabrania strona zaś po\n"
            "zwana broniła się ... za trzy dni w więzieniu w odbo\n"
            "iu ... Aktor z strony tey Inquizycyą wyprowa\n"
            "dzić quatenus ... dekretu y terminus\n"
            "conferuatur ... sequenti Decreti\n"
            "sub vigore.\n"
            "W sprawie y Akcyi między Niewiernym Izraelem Ży\n"
            "dem Obywatelem Krasnickim Aktorem a Pawłem\n"
            "S... pozwanym także o dług pewny z karty\n"
            "pokazanej et ... y o skore wołową z długu aby\n"
            "za tydzień zapłacił pozwany nakazał sąd terminum\n"
            "conferuat peremptorius.\n"
            "W sprawie y Akcyi między Niewiernym Szymonem [Manakowiczem?]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "17",
        "pagina": "fol. 7v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Szymon Manakowicz / Zydem], [Dąbrowski / P. Dąbrowskim], [Stanisław Parzyka / Stanisławem Parzyką], [Adam Jakubczyk / Adamem y Macieiem Jakubczykami], [Maciej Jakubczyk / Macieiem Jakubczykami], [Adam Połokowicz / Sławetnym Panem Adamem Połokowiczem Rezydentem Podskarbim Bractwa], [Tomasz Jardzyk / Thomą Jardzykiem], [Wojciech Grzymałowski / Sławetnym Panem Woyciechem Grzymałowskim Burmistrzem], [Józef Wilk / Ucciwym Jozefem Wilkiem Młynarzem Krasnickim], [Marcin Rymarczyk / Marcinem Rymarczykiem], [Franciszek Dąbrowski / Franciszkiem Dąbrowskim]",
        "kategoria": "Dekret / Dylacja",
        "opis_sprawy": "Dokończenie sprawy Żyda Szymona z Dąbrowskim; sprawa Stanisława Parzyki przeciw Adamowi i Maciejowi Jakubczykom; proces rezydenta i podskarbiego bractwa Różańca Świętego Adama Połokowicza przeciw Tomaszowi Jardzykowi o znieważenie bractwa; sprawa burmistrza Wojciecha Grzymałowskiego przeciw młynarzowi Józefowi Wilkowi o wymiar kapusty; sprawa Marcina Rymarczyka z Franciszkiem Dąbrowskim.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Zydem ... z Dąbrowskim ... o nieoddanie ...\n"
            "konii stronie ... odłożony ... w sprawie\n"
            "Ucciwego Pana Dąbrowskiego ... terminum conferuatur.\n"
            "W sprawie y Akcyi między Ucciwym Stanisławem Parzyką\n"
            "Aktorem a Adamem y Macieiem Jakubczykami o nie\n"
            "waze Aktora przy ... przed ... sąd ... in\n"
            "impetu ... terminum in eadem Juris\n"
            "conferuatur peremptorius Decreti praesentis vigore.\n"
            "W sprawie między Stroną Sławetnym Panem Adamem\n"
            "Połokowiczem Rezydentem Podskarbim Bractwa Rozan\n"
            "ca Swiętego Rzymskokatolickiego Krasnickiego a Tho\n"
            "maszem Jardzykiem o mowienie słow ... in sul\n"
            "tum Bractwa ... żony pozwanego\n"
            "iako słowa z Aktorem zawarte in supplementum\n"
            "Animae żony swoiey ... dał dylacyi Inqui\n"
            "sycyi z terminem conferuatur.\n"
            "W sprawie y Akcyi między Sławetnym Panem Woyciechem\n"
            "Grzymałowskim Burmistrzem Aktorem a Ucciwym\n"
            "Jozefem Wilkiem Młynarzem Krasnickim aby poło\n"
            "wę oddał ... wymiaru kapusty\n"
            "... obie strony sobie\n"
            "mogą poprawic te pretensye terminum conferuatur.\n"
            "W sprawie między Ucciwym Marcinem Rymarczykiem\n"
            "Aktorem a Franciszkiem Dąbrowskim pozwa\n"
            "nym ... o pretendowane ... o te rzeczy\n"
            "strony obronego ... dylacyi Inquisicyi termi\n"
            "num conferuatur peremptorius."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "18",
        "pagina": "fol. 8r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Paweł Bednarz / Paweł Bednarz?], [Tomasz Okowski / Thomas Okowski], [Wawrzyniec Jardzyk / Laurentii Jardzykow], [Grzegorz Jardzyk / Gregorii Jardzykow], [Jan Piskorowski / Honestus Joannes Piskorowski Lateritanus Conventus Crasnicensis], [Cyryl / Cyrla Zyda]",
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Zeznania świadków (Paweł Bednarz i Tomasz Okowski) z 1 II 1701 r. w sprawie między Jardzykami oraz zeznanie sługi konwentu kraśnickiego Jana Piskorowskiego z 1 II 1701 r. na instancję braci Wawrzyńca i Grzegorza Jardzyków o zwadzie przed domem Żyda Cyrla.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi\n"
            "Feria Tertia ante Festum Purificationis Beatissimae\n"
            "Mariae Virginis proxima A.D. 1701. Ex Inquisitio\n"
            "... Paulus [Bednarz?] ...\n"
            "z ... z tymże ... przed\n"
            "domem Szpitalnym ze ... Jardzyk rzekł do Adama\n"
            "Jardzyka ... niegodzien ... po pijanemu ...\n"
            "za ... w rękach ... chodzi\n"
            "On rzekł kto chodzi w nie naszym kościele ...\n"
            "... na każdego ale nie przyszedł ...\n"
            "tacto pectore recognovit.\n"
            "Ex Inducto Eiusdem ... Recognovit It. Thomas\n"
            "Okowski ... w muzyce ... przed\n"
            "szynk ... z Adamem Jardzykiem ... wywołali po\n"
            "tem ... nie uciekaiąc w tym ... z niego\n"
            "... a potem ... uciekł ...\n"
            "w tym słyszał że maią ... do kłotni\n"
            "dwoyga ... z torbami ... tacto pectore.\n"
            "Actum Coram Officio Advocatiali et Scabinali Cra\n"
            "snicensi Feria Secunda in Vigilia Festi Puri\n"
            "ficationis B.M.V. Anno Dni 1701.\n"
            "Ad Instantiam H. Laurentii et Gregorii Jardzykow\n"
            "fratrum Testis Honestus Joannes Pisko\n"
            "rowski Lateritanus Conventus Crasnicensis Re\n"
            "cognovit tacto Pectore ... nie dawno\n"
            "przeszłą Niedzielę przed Domem Starozakon\n"
            "nego Cyrla Żyda na drodze publiczney że pan\n"
            "tych ... wołał na sąsiadow swoich ... w tym\n"
            "tych obuch ... kiedy onego zięchowy ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "19",
        "pagina": "fol. 8v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Wawrzyniec Jardzyk / Jardzykow], [Grzegorz Jardzyk / Gregorii], [Stanisław Łosiński / Honestus Stanislaus Losinski?], [Helka / Helki Zyda Krasnickiego], [Adam Jardzyk / Adam Jardzyk], [Piotr Jardzyk / Piotra], [Stanisław / Stanisław ...owicz?]",
        "kategoria": "Inkwizycja / Protestacja",
        "opis_sprawy": "Dokończenie zeznania Jana Piskorowskiego oraz zeznanie Stanisława Łosińskiego na instancję braci Jardzyków o pobiciu w domu Żyda Helki przez Adama Jardzyka; protestacja z poniedziałku zapustnego (7 II 1701 r.) o najście i gwałt w niedzielę zapustną wieczorem.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "... aby ... starzy ... po głowie y brodzie\n"
            "... z ... z ... ziemi do pana\n"
            "... wyznaje ... przed ... Jardzykow ...\n"
            "... tacto pectore. Recognovit.\n"
            "Ex Instantia eorundem Honestus Stanislaus [Lo\n"
            "sinski?] tacto Pectore Recognovit It. w domu\n"
            "Helki Żyda Krasnickiego był ... Adam\n"
            "z Piotrem brat ... Jardzyk ... y\n"
            "nie sobie nie mowili Jardzykowie z Jardzykiem ani się\n"
            "wadzili ... na dwor ... brata\n"
            "... słyszałem że z ... Jardzyka bił y z pola\n"
            "ciężkiemi kijami na drodze y załoby ... na się\n"
            "w tym tumulcie rozbił zęby. Ultra nihil.\n"
            "Actum Coram Officio Advocatiali et Scabinali Cra\n"
            "snicensi Feria Secunda Bacchanaliorum Anno\n"
            "Domini Millesimo Septingentesimo Primo.\n"
            "Przed Sądem y Aktami ninieyszemi w osobie swoiey przy\n"
            "... Stanisław [Szwatkowicz?] ...\n"
            "z bratem swoim Woyciechem ...\n"
            "... solennie z wielkim żalem protestował się ...\n"
            "... przed tymi ... w sprawie\n"
            "... w ... o ktorym ...\n"
            "wielkim gwałtem ... w Niedzielę\n"
            "zapustną powazyli się ... w domu\n"
            "pomienionego wprzód bić a potem ... cza\n"
            "dnie ... co ... on szanował ... także\n"
            "zelżył y potym ... de Violencia et in\n"
            "ato ... protestował się.\n"
            "In quorum protestationis verificationem ...\n"
            "na to świadki do ktorych wszystkich ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "20",
        "pagina": "fol. 9r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Stanisław Bratkowski / Ucciwym Stanisławem Bratkowskim Przedmieszczaninem], [Jakub Wielhazy / Jakubem Wielhazym? z Zarzyc], [Tomasz Pająk / Thomasa Payąka], [Jakub Wadzian / Jacobus Wadzian], [Stanisław Parzyka / Stanislaum Parzyka], [Tomasz Wojtowicz / Thomas Woytowicz], [Józef Wilk / Josephum Wilk Molitorem], [Stanisław Pisarzkowicz / Stanisław Pisarzkowicz], [Tomasz Banaszek / Thoma Banaszek], [Stefan Czutkowicz / Stefan Czutkowic Ławnik]",
        "kategoria": "Komplanacja / Dekret / Zeznanie",
        "opis_sprawy": "Dokończenie protestacji z fol. 8v; sesja ze środy po św. Walentym 1701 r.: komplanacja przedmieszczanina Stanisława Bratkowskiego z Jakubem Wielhazym z Zarzyc o 1 zł 1 gr za furę żyta i szkodę Tomasza Pająka; sprawa Jakuba Wadziana ze Stanisławem Parzyką; sprawa Tomasza Wojtowicza z młynarzem Józefem Wilkiem; sprawa Stanisława Pisarzkowicza z Tomaszem Banaszkiem o 1 zł 10 gr oraz zeznanie młynarza Józefa Wilka przed ławnikiem Stefanem Czutkowiczem.",
        "kwoty_i_podatki": "1 zł 1 gr (Bratkowski); 1 zł 10 gr (Pisarzkowicz vs Banaszek)",
        "transkrypcja": (
            "... po plecach ... z tym ... rany\n"
            "... przemocy ... ku synowi\n"
            "... na boku ...\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi\n"
            "Feria Quarta post Festum Sancti Valentini proxa\n"
            "A. Domini Millesimo Septingentesimo Primo.\n"
            "W sprawie między Ucciwym Stanisławem Bratkowskim Przed\n"
            "mieszczaninem Aktorem A Jakubem [Wielhazy?] z Zarzyc\n"
            "Przedmiescia Zarzyce o niedanie złotego iednego groszy\n"
            "i iednego gr za furę żyta za szkodę Ucciwego\n"
            "Thomasa Payąka aby in instanti nie oddał za szkodę\n"
            "w tym stała się Complanacia kosztow prawnych ... od\n"
            "Aktora y terminum conferuatur peremptorius.\n"
            "Honestus Jacobus Wadzian cum Consorte contra Stanislaum\n"
            "Parzyka ratione ... gwałtu ...\n"
            "... in contumaciam ...\n"
            "in causa ... Parzyka Aktor.\n"
            "It. Thomas Woytowicz contra et Josephum Wilk molitorem\n"
            "non statuit ... Juramenti ... praestandi ...\n"
            "... in evasiore ... exiit Actum.\n"
            "Ex Instantia Stanislai Pisarzkowicz et Thomae Banaszek\n"
            "ratione non restitutionis florenorum unius et grossorum decem ...\n"
            "Sub eodem Actu.\n"
            "Przed Urzędem ninieyszym w osobie swoiey stanąwszy It. Stefan\n"
            "Czutkowic Ławnik y Jozef Wilk Młynarz mieyski Krasnicki"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "21",
        "pagina": "fol. 9v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Wojciech Dalmaczyk / Alberti Dalmaczyk], [Agnieszka Barankowiczówna / D. Agnetem Barankowiczową], [Jan Barankowicz / Famati Joannis Barankowic], [Katarzyna Barankowiczowa / Katarzyna], [Paweł Niedziałek / Paweła Niedziałka], [Maciej Bida / Mathias Bida]",
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Dokończenie wpisu z fol. 9r; inkwizycja z piątku przed św. Maciejem 1701 r. na instancję Wojciecha Dalmaczyka przeciw Agnieszce Barankowiczównie (córce Jana Barankowicza i Katarzyny) z zeznaniami Pawła Niedziałka i Macieja Bidy w sprawie zajścia w domu Jana Barankowicza i słów o Pani Połokowiczowej.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "... zeznaią ... między ... Grzymałowskim\n"
            "... a Jakubem Mazurkiem ...\n"
            "...\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi\n"
            "Feria Sexta ante Festum Sancti Mathiae Apostoli\n"
            "proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Ex Instantia H. Alberti Dalmaczyk contra D. Agnetem\n"
            "Barankowiczową filiam Famati Joannis Barankowic\n"
            "et Katarzyna Ludzina It. Paulus Niedziałek iurato legi\n"
            "time recognovit mieszkaiąc u Sławetnego Pana Jana Baran\n"
            "kowicza widziałem ... pewnego ... Dalma\n"
            "czyk ... w dom Sławetnego\n"
            "Pana Jana Barankowicza ... do Agnieszki\n"
            "corki P. Barankowicza mowiąc ... zeznanie\n"
            "... o Pani\n"
            "Połokowiczowey ... nie chciała ... nie\n"
            "wiem ... Agnieszka ...\n"
            "tam ... w ... mu ...\n"
            "Sławetna ... cnota ... radzi ...\n"
            "tamże ...\n"
            "Swiadkowie ex Instantia Dalmaczyk ... tak\n"
            "dictus ... It. Mathias Bida ... do kłotni\n"
            "... słyszałem ... nie zadała\n"
            "nie ... Interea sprawę\n"
            "między stronami to iest Sławetnym P. Wojciechem\n"
            "Dalmaczykiem A Janem Barankowiczem o ...\n"
            "... w ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "22",
        "pagina": "fol. 10r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Izrael / Niewiernym Izraelem Zydem Obywatelem Lubelskim], [Jan Taszyński / Ucciwym Janem Tasynskim], [Katarzyna / Ucciwą Katarzyną], [Stanisław Parzyka / Stanisławem Parzyką], [Lejbuś Markowicz / Niewiernym Leybusiem Markowiczem Zydem Obywatelem Krasnickim], [Wojciech Słota / Woyciechem Słotą?], [Jakub Kiełbasa / Ucciwym Jakubem Kiełbasą], [Wawrzyniec Włochowicz / Wawrzyncem Włochowiczem?], [Pinchas Dawidowicz / Starozakonny Pinchas Dawidowicz Arendarz Krasnicki]",
        "kategoria": "Dekret / Długi / Manifestacja",
        "opis_sprawy": "Dokończenie sprawy Dalmaczyka z Barankowiczem; dekret Żyda lubelskiego Izraela przeciw Janowi Taszyńskiemu o 24 zł z karty lubelskiej; sprawa Katarzyny ze Stanisławem Parzyką o konfuzję; dekret Lejbusia Markowicza przeciw Wojciechowi o 12 zł długu i skórki; sprawa Jakuba Kiełbasy przeciw Wawrzyńcowi o pół kopy żyta i 2 zł 2 gr; manifestacja arendarza Pinchasa Dawidowicza o gotowości do przysięgi.",
        "kwoty_i_podatki": "24 zł (Izrael vs Taszyński); 12 zł (Markowicz); 2 zł 2 gr + pół kopy żyta (Kiełbasa)",
        "transkrypcja": (
            "plenariis ... suspenditur Sub eodem Juris vigore.\n"
            "W sprawie y Akcyi między Niewiernym Izraelem Żydem Obywa\n"
            "telem Lubelskim A Ucciwym Janem Tasynskim pozwa\n"
            "nym aby dług ten według karty złotych dwadziescia y cze\n"
            "tery ... na ... oddał Lubelskie zaręcze ... za\n"
            "przysięgą ... inkwizycyj ... w niedzielę\n"
            "... sub poena ... decreti praesentis vigore.\n"
            "W sprawie między Ucciwą Katarzyną A Stanisławem Par\n"
            "zyką z ... konfuzyi ... za sukmaną aby od\n"
            "... part et Officio per medium. Interea aby Inqui\n"
            "sicya ... sprawy swey prima Juris termino conser\n"
            "uatur.\n"
            "W sprawie y Akcyi między Niewiernym Leybusiem Markowiczem\n"
            "Zydem Obywatelem Krasnickim Aktorem A Woyciechem\n"
            "[Słotą?] synem Smichanki ... o złotych dwanascie per me\n"
            "dium ... za skorki oddał w niedzielę ...\n"
            "sub poena ... dwanascie a ... przysiądz\n"
            "... omyślnego aktora pomienionego\n"
            "... prima Juris termino conseruatur.\n"
            "W sprawie między Ucciwym Jakubem Kiełbasą ... o\n"
            "niezapłacenie y nie oddanie puł kopy żyta ... za puł kopy\n"
            "A Wawrzyncem [Włochowiczem?] pozwany ma byc oddał resztę za tego\n"
            "żyta pułkorca ... pułkorca za brata ktory za kosz tego or\n"
            "... za ... złotych dwoch groszy dwie na cze\n"
            "... powinien ... nie schodząc\n"
            "z ... terminum conseruatur.\n"
            "Sub eodem Actu Starozakonny Pinchas Dawidowicz Aren\n"
            "darz Krasnicki Solennie manifestował się według terminu\n"
            "dnia dzisieyszego gotow Jurament wykonac."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "23",
        "pagina": "fol. 10v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Stanisław Pękacz / Stanisław Pękacz?], [Andrzej Pękacz / Andrzeia Pękacza], [Dorota / Doroty], [Anna Piwowarka / Anną Piwowarką?], [Jan Mielec / Ucciwemu Janowi Mielcowi?], [Wojciech Czapla / Alberti Czapla?]",
        "kategoria": "Sprzedaż gruntu / Dylacja",
        "opis_sprawy": "Rezygnacja kwatery roli po matce przez Stanisława Pękacza (z udziałem Andrzeja Pękacza, Doroty i Anny) na rzecz Jana Mielca (w niwie na Piasku?); poniżej wpis łaciński z poniedziałku przed św. Maciejem 1701 r. w sprawie Wojciecha (świadkowie Wojciech Czapla, Dawid i inni).",
        "kwoty_i_podatki": "kwota w złotych polskich zatarta w zgięciu",
        "transkrypcja": (
            "Sub eodem Actu.\n"
            "Przed Urzędem y Aktami ninieyszemi Woytowskiemi y Ła\n"
            "wniczemi Krasnickiemi w osobie swoiey stanąwszy Stani\n"
            "sław [Pękacz?] z żoną ... Andrzeia Pękacza y\n"
            "Doroty z domu Kozaryny matki swey spłodzonych ...\n"
            "zdrowy na ciele y umysle będąc ... przy ma\n"
            "... y Anną [Piwowarką?] małżonkow obywatelow\n"
            "Krasnickich ... z ręki swoiey włas\n"
            "ney ... Ucciwemu Janowi [Mielcowi?] na kwatery ...\n"
            "... Obywatela na Piasku ...\n"
            "... z kwatery ... quondam\n"
            "na swoiey sukcessyi ... aby sobie\n"
            "tey kwatery ... wolne ... pro ... przedali za złotych polskich\n"
            "... przedali dali darowali ... prawa swego\n"
            "przyrodzonego ... ku sobie\n"
            "prawa wolności używania nie ... In\n"
            "tromyssyi ... dopuszczaią alias\n"
            "in forma Juris ... quam plenissima et\n"
            "perfectissima.\n"
            "Actum Coram Officio Advocatiali et Scabinali Feria\n"
            "Secunda ante Festum Sancti Mathiae Apostoli proxima\n"
            "Anno 1701.\n"
            "Diligentiae ... Alberti ... pozwani ...\n"
            "...\n"
            "Itidem Alberti [Czapla?]\n"
            "Itidem Davidis ...\n"
            "Itidem ..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "24",
        "pagina": "fol. 11r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Stanisław Goliszewski / Stanisław Goliszewski?], [Wawrzyniec Koszorek / Wawrzyncem Koszorkiem?], [Jakub Jasiński / Jakubem Jasinskim?]",
        "kategoria": "Zeznanie / Dekret",
        "opis_sprawy": "Zeznanie Stanisława Goliszewskiego przed prezydentem (wzmianki o ogrodzie i płotach); sesja ze środy przed św. Maciejem 1701 r.: dekret o 17 zł 22 gr w dwóch ratach (połowa na święta), sprawa o inkwizycję oraz początek sprawy Marcina przeciw Jakubowi Jasińskiemu.",
        "kwoty_i_podatki": "17 zł 22 gr (dwie raty, połowa na kwietniową)",
        "transkrypcja": (
            "Sub eodem Actu.\n"
            "Ucciwy Stanisław [Goliszewski?] ... przed tymże\n"
            "... przed Prezydentem ...\n"
            "... iż on ... w swym ogrodzie ...\n"
            "... na płot ...\n"
            "... wszystko ...\n"
            "Actum Coram Officio Advocatiali et Scabinali Feria\n"
            "Quarta ante Festum Sancti Mathiae Apostoli.\n"
            "W sprawie ... między Ucciwym Marcinem ... Aktorem a Ucciwym\n"
            "Wawrzyncem [Koszorkiem?] pozwanym ... dług\n"
            "którego ... przez Aktora ... i\n"
            "... złotych ... w sprawie ... i\n"
            "... Aktora ... in instanti ... na\n"
            "... złotych 17 gr 22 aby na\n"
            "pierwszey racie one wypłacił, połowicę na kwietnia przy\n"
            "...\n"
            "Sub eodem Actu.\n"
            "Inter ... Judaeum Semel Actorem et Honestum ... simo\n"
            "nem ... dilatio Inquisicionis ad feriam\n"
            "quartam ... Sub eodem Actu.\n"
            "W sprawie ... między Ucciwym Marcinem ... Aktorem\n"
            "a Ucciwym Jakubem [Jasinskim?] pozwanym ... o dług\n"
            "... po śmierci ... ręką pisanego\n"
            "... długu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "25",
        "pagina": "fol. 11v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Jan Barankowicz / Joannis Barankowic], [Wojciech Grzymałowski / Alberti Grzymałowski], [Tomasz Banaszek / Thomae Banaszek], [Bartłomiej Macak / Ucciwym Bartłomiejem Macakiem Mieszczaninem Krasnickim], [Lejzor Dawidowicz / Leyzorem Dawidowiczem Obywatelem Krasnickim], [Józef Macak / Ucciwy Jozef Macak Mieszczanin]",
        "kategoria": "Dylacja / Dekret",
        "opis_sprawy": "Dokończenie sprawy z fol. 11r; łacińskie wpisy o niestawiennictwie pozwanych w sprawach Jana Barankowicza, Wojciecha Grzymałowskiego i Tomasza Banaszka; sprawa z 25 II 1701 r. Bartłomieja Macaka przeciw Lejzorowi Dawidowiczowi o egzekucję dekretu z Trybunału Zamojskiego oraz początek zeznania Józefa Macaka.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "... na ... summe ... przez ...\n"
            "... na ... in ... Hospitalis\n"
            "... Inquisicionis ...\n"
            "Actor ... de ... datur\n"
            "... ad feriam ... cum ...\n"
            "et ...\n"
            "Diligentia ... Joannis Barankowic Actoris\n"
            "contra ... prima citatione non comparuit\n"
            "contumax Judicii ... ...\n"
            "Diligentia ... Alberti Grzymałowski Actoris\n"
            "contra ... prima citatione ... non comparuit\n"
            "Diligentia ... Thomae Banaszek Actoris\n"
            "prima citatione ... et non comparuit\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasni\n"
            "censi Feria Sexta in Crastino Festi Sancti Mathiae Apo\n"
            "stoli A.D. 1701.\n"
            "W sprawie między Ucciwym Bartłomiejem Macakiem Mieszczaninem\n"
            "Krasnickim Aktorem do Exekucyi Dekretu Sądowego Try\n"
            "bunału Zamoyskiego przeciwko ... Leyzorem\n"
            "Dawidowiczem Obywatelem Krasnickim pozwanym ...\n"
            "ad primas ... ob non plenariam ... ex\n"
            "... Nobili Advocato et Residenti ...\n"
            "terminum conferuatur.\n"
            "Sub eodem Actu.\n"
            "Przed Sądem ninieyszym stanąwszy Ucciwy Jozef Macak Mieszczanin"
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(records) == 25, f"Oczekiwano 25 skanów, jest {len(records)}"

with open("/home/ubuntu/workspace/Gen/main_data_j27_part1.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j27_part1.json: {len(records)} skanów (#1–#25).")
