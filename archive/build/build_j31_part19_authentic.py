#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 19 Jednostki 31 (skany 451-475 z 497, pag. 221r-232v, lata 1744-1745).
Łączy rekordy Partii 1-18 (#1-#450) z nowymi rekordami (#451-#475) do main_data_j31_part19.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part18.json", "r", encoding="utf-8") as f:
    part18 = json.load(f)

records_part19 = [
    {
        "nr_skanu": "451",
        "pagina": "pag. 221",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Wawrzyniec Paździk (kwitujący); "
            "Stanisław Kilianek (Uczciwy, manifestant); Sebastian Kozaczek (Uczciwy, pozwany); "
            "Jakub Gorączka (Niewierny, manifestant); Wojciech Wilczyński (Uczciwy, pozwany); "
            "Tomasz Antoni Ordynat Zamoyski (Wojewoda Lubelski, Płoskirowski i Tarnowski Starosta, Pułkownik Wojsk JKMci y Rzeczypospolitey); "
            "Imć Pan Blumdorg [Blumdorf?] (wzm.)"
        ),
        "kategoria": "Kwitacja / Manifestacje / Uniwersał Ordynata Zamoyskiego o skórach",
        "opis_sprawy": (
            "1) Kwitacja Wawrzyńca Paździka z odebrania pełnej należytości od macochy wedle dekretu (Feria Quarta post Festum SS. Simonis et Judae 1744). "
            "2) Manifestacja Uczciwego Stanisława Kilianka przeciw Uczciwemu Sebastianowi Kozaczkowi o niestawiennictwo na dekretowany termin bez pozwu (Feria Sexta post Festum S. Martini 1744). "
            "3) Manifestacja Niewiernego Jakuba Gorączki przeciw Uczciwemu Wojciechowi Wilczyńskiemu o niesłuszne posądzenie o złodziejstwo i kradzież czelci [cielęcia?]. "
            "4) Uniwersał Tomasza Antoniego Ordynata Zamoyskiego do magistratów miast Ordynacji Zamoyskiej (w tym Kraśnika) i synagog żydowskich nakazujący wydawanie skór szewcom, garbarzom i rzeźnikom na dyspozycję Imci Pana Blumdorga [Blumdorfa?]."
        ),
        "kwoty_i_podatki": "Skóry (nakaz wydania dla wojska / na dyspozycję Imci Pana Blumdorga)",
        "transkrypcja": (
            "221.\n"
            "Niżey na podpisie wyrażony zeznawam skryptem moim iż według Dekretu sub Actu Feria Quarta post Festum Sanctorum Simonis et Judae Apostolorum Anno presenti stało się mi zadosyć od Macochy moiey z których pretensyi odebrania kwituię y iako pisać nieumieiętny swą ręką własną kładę Znak Krzyża Świętego Wawrzyniec Paździk [Paździyko?] +\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Martini Episcopi proxima Anno Dni 1744\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Stanisław Kilianek solennie się z wielkim żalem manifestował że przypozywany Uczciwy Sebastyan Kozaczek y Dekretem skazany aby bez pozwu na dzień dzisieyszy stanął a niestanął o co się manifestuie.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Jakub Gorączka [Garączka?] z żalem manifestował się przeciw Uczciwemu Wojciechowi Wilczyńskiemu że ona zadała Manifestantowi zeszły [rzeczy?] złodziey y ukradłeś... czelciowi [lub cielę?] na co ma Manifestant świadectwo.\n"
            "Tomasz Antoni na Zamościu Ordynat Zamoyski Wojewoda Lubelski Płoskirowski Tarnowski Starosta Pułkownik Wojsk JKMci y Rzeczypospolitey\n"
            "Wiadomo czynię komu o tym wiedzieć należy osobliwie zaś Sławetnym Magistratom Miast do Ordynacyi Zamoyskiey należącym tudzież Starszym Szkolnym y Synagogom w tychże Miastach. Ponieważ dla moiey potrzeby skór iako naywięcey tak rypnych [lub rymarskich?] y mocwy [mocy?] prawnych: Zaczym zalecam surowo aby cokolwiek skór u Szewców lub Garbarzów... znaydzie się, iako też y u Rzeźników... one nikogo nieochraniaiąc pobrali y... dyspozycyi Im Pana Blumdorga [Blumdorfa?] oddali... także co bądź może teraz y... zaraz odsyłali..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "452",
        "pagina": "pag. 221v (dublet mikrofilmu)",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Tomasz Antoni Ordynat Zamoyski (wydawca uniwersału); "
            "Jakub Tomyski (Niewierny, aktor); Wojciech Wilczyński (Sławetny, pozwany) z małżonką; Wojciech Cielej (wzm.); Jan Cielej (wzm.); "
            "Sebastian Kozak (Uczciwy, instancja / pozwany); Stanisław Zdybiowicz ze Zarzecza [Zdziebiowicz?] (Sławetny, 1mus Testis); Kozakowa (wzm.); Kiliankowa (wzm.); "
            "Stanisław Kilianek (Uczciwy, aktor) z małżonką"
        ),
        "kategoria": "Koniec uniwersału / Sprawy o tatarkę i bójkę Kozakowej z Kiliankową (skan 1 z 2 dubletu)",
        "opis_sprawy": (
            "1) Zakończenie Uniwersału Ordynata Tomasza Antoniego Zamoyskiego z datą 9 listopada 1744 r. (Datum 9 9bris 1744). "
            "2) Sprawa Niewiernego Jakuba Tomyskiego przeciw Sławetnemu Wojciechowi Wilczyńskiemu i jego żonie o wyprowadzenie tatarki z chlewa Wojciechowi Cielejowi (dylacja do środy drugiej dla stawienia Jana Cieleja). "
            "3) Inkwizycja z instancji Uczciwego Sebastiana Kozaka (1mus Testis Sławetny Stanisław Zdybiowicz ze Zarzecza o bójce Kozakowej i Kiliankowej, która zdjęła jej trzewik i zrzuciła z nóg, a potem Kilianek popchnął ją aż upadła na ziemię). "
            "4) Początek dekretu w sprawie Uczciwego Stanisława Kilianka i małżonki przeciw Uczciwemu Sebastianowi Kozaczkowi i jego żonie o pobicie."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "221v\n"
            "...na niżey... dyspozycyą JchMci. Więcey niepotrzeba co y powtóre zalecam y ten Uniwersał ręką moią podpisany pieczęcią stwierdzam Datum 9 9bris 1744to. (Locus Sigilli)\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Praesentationis Beatissimae Mariae Virginis proxima Anno Dni 1744\n"
            "W sprawie y Akcyi między Niewiernym Jakubem Tomyskim Aktorem a Pozwanym Sławetnym Wojciechem Wilczyńskim y Małżonką iego oto ratione zadania że Aktor tatarkę wyprowadził z chlewa Wojciechowi Cielejowi iako y sam teraz Cielej przed Sądem Aktorowi mówił w oczy żeś ty wyprowadził z chłopem z podlichny [z pod Lichny?]. Sąd w tey sprawie daie dyllacyi do środy drugiey aby stawili Jana Cieleja gdyż Cielej [Szymon?] Szubartowskiego... sprawy dobrze wiadomy. Pozwany też ma stanąć na termin wyżey wyrażony bez pozwu.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Festum Praesentationis Beatissimae Mariae Virginis proxima Anno Dni 1744\n"
            "Na Instancyą Uczciwego Sebastjana Kozaka wysłuchana iest Inkwizycya którey Inkwizycyi tenor takowy:\n"
            "1mus Świadek Sławetny Stanisław z Zarzecza Zdybiowicz [Zdziebiowicz?] zeznał że Kiliankowa mówiła do Kozakowey ty kurwo lata się sąsiadka biła za temi słowami zdjąwszy trzewik z nogi y uderzyła nią raz Kiliankową w twarz a z tey teraz poszła nosem krew. Kozakowey skoczywszy Kilianek popchnął ią aż upadła na ziemię w znak po tym Kozaczek wypchnął swoię żonę y Kilianek także swoię żonę.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Stanisławem Kiliankiem z małżonką iego Aktorem a Pozwanym Uczciwym Sebastianem Kozaczkiem y Małżonką iego oto ratione pobicia aktorki trzewikiem iako obdukcya świadczy y z inkwizycyi pokazało się od którego uderzenia skrwawiona była twarz siniak y spuchła y krew z nosa y oczy pozachodziły. Sąd między stronami sprawy wyrozumiawszy y Inkwizycyą przesłuchawszy lubo się pokazało na Kiliankową że z niey okazya wszczęta iednak nie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "453",
        "pagina": "pag. 221v (dublet mikrofilmu)",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Tomasz Antoni Ordynat Zamoyski; Jakub Tomyski (Niewierny); Wojciech Wilczyński (Sławetny); "
            "Wojciech Cielej; Jan Cielej; Sebastian Kozak (Uczciwy); Stanisław Zdybiowicz ze Zarzecza [Zdziebiowicz?] (Sławetny); "
            "Stanisław Kilianek (Uczciwy) z małżonką"
        ),
        "kategoria": "Dublet mikrofilmu pag. 221v (skan 2 z 2)",
        "opis_sprawy": (
            "Druga klatka mikrofilmu tej samej strony pag. 221v (identyczna treść jak skan #452: koniec Uniwersału Ordynata Zamoyskiego z 9 XI 1744, sprawa Jakuba Tomyskiego z Wojciechem Wilczyńskim o tatarkę oraz inkwizycja i dekret w sprawie Sebastiana Kozaczka i Stanisława Kilianka)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "221v [dublet mikrofilmu — identyczna strona jak na skanie #452]\n"
            "...na niżey... dyspozycyą JchMci. Więcey niepotrzeba co y powtóre zalecam y ten Uniwersał ręką moią podpisany pieczęcią stwierdzam Datum 9 9bris 1744to. (Locus Sigilli)\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Praesentationis Beatissimae Mariae Virginis proxima Anno Dni 1744\n"
            "W sprawie y Akcyi między Niewiernym Jakubem Tomyskim Aktorem a Pozwanym Sławetnym Wojciechem Wilczyńskim y Małżonką iego oto ratione zadania że Aktor tatarkę wyprowadził z chlewa Wojciechowi Cielejowi...\n"
            "Na Instancyą Uczciwego Sebastjana Kozaka wysłuchana iest Inkwizycya: 1mus Świadek Sławetny Stanisław z Zarzecza Zdybiowicz [Zdziebiowicz?]...\n"
            "W sprawie y Akcyi między Uczciwym Stanisławem Kiliankiem z małżonką iego Aktorem a Pozwanym Uczciwym Sebastianem Kozaczkiem y Małżonką iego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "454",
        "pagina": "pag. 222",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Stanisław Kilianek (Uczciwy) z żoną; Sebastian Kozaczek (Uczciwy) z żoną; "
            "Franciszek Paździk (kwitujący); Józef Gąska (Uczciwy, nabywca); "
            "Maciej Piotrowczyk (Uczciwy, budujący dom — libertacja); "
            "Kazimierz Rachwit (Uczciwy, Magister kunsztu ciesielskiego, manifestant); "
            "Stanisław Gliński (Uczciwy, Magister kunsztu mularskiego, obwiniony)"
        ),
        "kategoria": "Dekret Kilianków / Kwitacja Paździka / Libertacja budowlana / Manifestacja Rachwita",
        "opis_sprawy": (
            "1) Dokończenie dekretu między Kiliankiem a Kozaczkiem (pozwany ma dać małżonce aktora grzywien 3, Sądowi grzywien 2 i 2 dni więzienia; aktor za wszczęcie zwady ma dać Sądowi grzywnę 1; wzajemne przeprosiny). "
            "2) Kwitacja Franciszka Paździka z odebrania pełnej zapłaty od Uczciwego Józefa Gąski za sprzedaną niwkę i chałupę. "
            "3) Libertacja budowlana na 6 niedziel od składek miejskich, potocznych, Rzeczypospolitej, pogłównego i szarwarków dla Uczciwego Macieja Piotrowczyka budującego się w Kraśniku. "
            "4) Manifestacja Uczciwego Kazimierza Rachwita magistra kunsztu ciesielskiego przeciw Uczciwemu Stanisławowi Glińskiemu magistrowi kunsztu mularskiego o pobicie rąbaniem i rany sine na łopatce prawej i ręce lewej."
        ),
        "kwoty_i_podatki": "3 grzywny (dla strony), 2 grzywny + 1 grzywna (Sądowi); 6 niedziel libertacji od składek i szarwarków",
        "transkrypcja": (
            "222.\n"
            "powinna była Pozwana bić trzewikiem iako niegodnie [niegodziwie?], ale się powinna była na nią przed Sądem skarżyć za które pobicie ma dać Pozwany żonie małżonki Aktorowey grzywien trzy za pobicie y zadość za to że za pozwanym niestawał y Sądowi grzywien dwie więzienia dwa dni siedzieć z którego nie ma schodzić poko Aktorów nieuspokoi w grzywnach y Sąd, Aktorowie zaś maią dać Sądowi grzywnę iednę że z nich okazyia wszczęta. Po wykonanym dekrecie maią się strony spólnie przeprosić.\n"
            "Sub Eodem Actu\n"
            "Niżey na podpisie wyrażony zeznaię skryptem moim iż mi się stało zadosyć z niwki y chałupy którą przedałem Uczciwemu Józefowi Gąsce y według ugody między nami odebrałem od tegoż pomienionego Józefa Gąski co do grosza iako mi nic iuż niewinien iako pisać nieumieiętny swą ręką kładę Znak Krzyża Świętego Franciszek Paździk +\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sanctae Catharinae Virginis et Martyris Proxima Anno Dni 1744\n"
            "Według dawnego zwyczaiu iako bywał że kto kolwiek budował takowemu dawano libertacyą od podatków mieyskich potocznych domowych podatków Rzeczypospolitey y Pogłównego także y od Szarwarków. Więc stosuiąc się do dawnych zwyczaiów daiemy Urząd Oboyga przysięgły teraźnieyszą libertacyą Uczciwemu Maciejowi Piotrowczykowi buduiącemu się do Roku Sześciu Niedziel któren ma być wolen od składek y szarwarków.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia ante Festum Sanctae Catharinae Virginis et Martyris Proxima Anno Dni 1744\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Kazimierz Rachwit Magister kunsztu ciesielskiego z wielkim żalem manifestował się przeciw Uczciwemu Stanisławowi Glińskiemu Magistrowi kunsztu mularskiego który zapomniawszy boiaźni Bożey y miłości bliźniego Manifestanta razy siniemi y krwią zaszłemi pozadawał na łopatce prawey raz sini y krwią zaszły na długość..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "455",
        "pagina": "pag. 222v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Kazimierz Rachwit (manifestant); Stanisław Gliński (obwiniony); Szymon Żyd (karczmarz, wzm.); "
            "Wilkowa Wdowa (właścicielka żupana i spódnicy); Białka Lewkowa Żydówka (wierzycielka zastawna); Michał Sysoń (właściciel spodni); "
            "Borek Markowicz (Starozakonny, obywatel kraśnicki, manifestant); Maciej Fruga (Uczciwy, winiarz, pozwany)"
        ),
        "kategoria": "Manifestacja Rachwita / Taksa odzienia u Białki Lewkowej / Manifestacja Borka Markowicza vs Fruga",
        "opis_sprawy": (
            "1) Dokończenie manifestacji Kazimierza Rachwita przeciw Stanisławowi Glińskiemu o uderzenie w lewy policzek aż oko mało nie wylało w karczmie u Szymona Żyda. "
            "2) Taksa trojga odzienia zastawionego u Białki Lewkowej Żydówki: żupan granatowy sukna ślązowskiego (6 zł) i spódnica kramraszowa stara (5 zł) Wilkovej wdowy oraz spodnie granatowe Michała Sysonia (4 zł). "
            "3) Manifestacja Starozakonnego Borka Markowicza obywatela kraśnickiego przeciw Uczciwemu Maciejowi Frudze winiarzowi o niedotrzymanie kompromisu w sprawie oddania 6 korców i 3 ćwierci żyta (Fruga oddał tylko 5 korca na wysiew do winiarni)."
        ),
        "kwoty_i_podatki": "Taksa: 6 zł (żupan), 5 zł (spódnica), 4 zł (spodnie) — razem 15 zł; 6 korców i 3 ćwierci żyta (oddane 5 korca)",
        "transkrypcja": (
            "222v\n"
            "y szerokość tego razu na chromą piędź, ręka lewa nad łokciem wkoło na chromą piędź sinia y krwią zaszła. Tenże Manifestant iterum manifestował że ia iuż przeprosiwszy z pomienionym Stanisławem Glińskim y przyszliśmy do Szymona Żyda tam się zpił tak iak się zowią iam mu powiedział a on mi dał policzek lewy aż mi oko ledwo niewylało od ciężkiego uderzenia. O co iterum atque iterum Manifestant manifestuie się.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Tertia post Festum Sancti Andreae Apostoli Proxima Anno Dni 1744\n"
            "Taxa troyga odzienia: Żupana granatowego sukna ślązowskiego płótnem podszytego z sznurkiem włóczkowym iest otaxowany złotych sześć; Spódnica kramraszowa stara nicowana dużo przetarta pilśni w niey kawałki otaxowana złotych pięć tych dwoie zastawów są Wilkowey wdowy a zastawne u Białki Lewkowey Żydówki. Item trzeci zastaw spodnie granatowe Michała Sysonia są otaxowane złotych cztery.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem y Aktami Ninieyszemi R. y S. przysięgłemi kraśnickiemi personaliter stanąwszy Starozakonny Borek Markowicz Obywatel kraśnicki solennie się manifestował przeciw Uczciwemu Maciejowi Frudze Winiarzowi który według terminu w kompromisie naznaczonego Manifestantowi żyta korcy sześciu y ćwierci trzech nieoddał które żyto w kompromisie nakazano ażeby oddane było Manifestantowi na Niedzielę to iest na dzień 2gi miesiąca Listopada w Roku Ninieyszym. A lubo pomieniony Fruga oddał półczwarta [lub pięć?] korca żyta którego oddania Manifestant niekontent gdyż on pomienionemu Frudze na wysiew do winiarni dawał a teraz mu oddaie dużo kostrzewiaste y niewychędożone. O co iterum atque iterum Manifestant manifestuie się."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "456",
        "pagina": "pag. 223",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Marianna Ćwikowa (aktorka); Tomasz Młynarczyk (Uczciwy, pozwany); "
            "Łukasz Maculon (Uczciwy, aktor); Marcin Morel (Uczciwy, pozwany); Cechmistrzowie (wzm.)"
        ),
        "kategoria": "Dekret Ćwikowej vs Młynarczyk o dług / Dekret Maculona vs Morel o rozdarty kożuch",
        "opis_sprawy": (
            "1) Dekret w sprawie Marianny Ćwikowej przeciw Uczciwemu Tomaszowi Młynarczykowi o dług 5 zł 13 gr (pozwany dał na rachunek 2 zł i radek? obrachowano na 5 zł 9 gr, zostało 4 gr) oraz 40 gr za dekstę [deski?]. Sąd nakazuje zapłacić 1 zł 14 gr, a w sprawie pobicia oddala pretensję, bo mąż aktorki nie skarżył od razu; żona pozwanego ma przeprosić aktorkę przy ludziach. "
            "2) Dekret w sprawie Uczciwego Łukasza Maculona przeciw Uczciwemu Marcinowi Morelowi o rozerwanie kożucha na piersiach przy wyjściu z cechu (Morel ma dać do kuśnierza kożuch naprawić, a co będzie od naprawy zapłacić i strony mają się przeprosić)."
        ),
        "kwoty_i_podatki": "5 zł 13 gr; 40 gr; zasądzone 1 zł 14 gr; koszt naprawy kożucha u kuśnierza",
        "transkrypcja": (
            "223.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sancti Andreae Apostoli Proxima Anno Dni 1744\n"
            "W sprawie y Akcyi między Marianną Ćwikową Aktorką a Pozwanym Uczciwym Tomaszem Młynarczykiem ratione długu którego wyrachowano złotych 5 y gr 13 na te złotych 5 y gr 13 Pozwany dał za 2 razem y radek [ratek?] co obrachowano zło: 5 gr 9 nie należy się Aktorce tylko gr 4, pretenduie Aktorka u Pozwanego za dekstę [deski?] co różnemi czasy nabranych gr 20 y czterdzieści groszy. Pozwany na dług czego pozwany neguie. Sąd między stronami sprawy wyrozumiawszy bez obrazy Pana Boga nakazuie Pozwanemu ażeby dał Aktorce złoty ieden y groszy 14. Za pobicie zaś że się zaraz nieuskarżała ani nic iest zapisano a do tego że przy tym pobiciu był mąż iey iako by powinno przepadać iednak uważaiąc aby się bitwy podobne akcye niedziały więc Sąd nakazuie aby Aktorkę Pozwanego Małżonka przeprosiła przy ludziach.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta ipso Festo Sanctae Barbarae Virginis et Martyris proxima Anno Dni 1744\n"
            "W sprawie y Akcyi między Uczciwym Łukaszem Maculonem Aktorem a Pozwanym Uczciwym Marcinem Morelem oto ratione rozerwania Aktorowi kożucha na piersiach z czego się pozwany wymawiał że ia niemiałem żadnego gniewu z nim tylko mi Panowie Cechmistrzowie kazali za nim pójść aby się wrócił do Cechu ia iemu mówiłem wróć się on niechciał się wrócić a ia iego co prawda uchwyciłem za kożuch a on się z mocy wyrwał y kożuch w ten czas rozdarł się. Sąd między stronami sprawy wyrozumiawszy ponieważ strony obiedwie przyznały sobie że na siebie gniewu niemieli y nie z żadnego gniewu ten kożuch rozerwany został iednak Sąd nakazuie ażeby Aktor dał do kuśnierza ten kożuch naprawić a co będzie od naprawy ażeby Pozwany zapłacił y publice aby przy Urzędzie aby się przeprosili."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "457",
        "pagina": "pag. 223v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Krzysztof Grzymek (Uczciwy, aktor); Michał Szyszka (Uczciwy, pozwany); Norbert Szyszka (syn Michała Szyszki, zbiegły); "
            "Jan Szubartowski (Uczciwy, młynarz z Wólki, protestant); Tomasz Kępa (Uczciwy, obwiniony)"
        ),
        "kategoria": "Dekret Grzymka vs Szyszka o zboże we młynie / Protestacja młynarza Szubartowskiego",
        "opis_sprawy": (
            "1) Dekret w sprawie Uczciwego Krzysztofa Grzymka przeciw Uczciwemu Michałowi Szyszce o zboże we młynie z worka usypane, które pokazało się przy synu pozwanego (Grzymek ma zapłacić za zboże 3 zł i 2 grzywny na rzecz sądu, a ojciec ma być karany 1 grzywną stronie, 2 grzywnami sądowi i więzieniem za to, że syn nie wyszedł z opieki ojcowskiej, a zboże ludzkie we młynie brał; po wyjściu ma przeprosić i młynarza za turbacyą). "
            "2) Protestacja Uczciwego Jana Szubartowskiego młynarza z Wólki przeciw Uczciwemu Tomaszowi Kępie i Michałowi Szyszce o zbesztanie słowy nieuczciwemi w domu Pana Wójta."
        ),
        "kwoty_i_podatki": "3 zł (wartość zboża); 1 grzywna stronie + 2 grzywny sądowi + więzienie",
        "transkrypcja": (
            "223v\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabbathi post Festum Sanctae Barbarae proxima Anno Dni 1744\n"
            "W sprawie y Akcyi między Uczciwym Krzysztofem Grzymkiem Aktorem a Pozwanym Uczciwym Michałem Szyszką oto ratione zboża we młynie z worka usypanego Aktorowi które zboże pokazało się na synu Pozwanego którego zboża Aktor pretenduie półtrzeciy ćwierci. A ponieważ syn niewyszedł z opieki oycowskiey więc Sąd nakazuie Oycu aby za syna dał Aktorowi złotych trzy lubo by się więcey należało, co zaś resztę czego niedostało Sąd odtrąca y umarza. A że zaś syn Pozwanego zboże ludzkie we młynie brał w sferę bardziey aniżeli by w komorze brał za co ma ociec grzywnami być [słowo zamazane] karany których ma dać Stronie grzywnę iednę y Sądowi grzywien dwie y w więzieniu ma zasieść z którego nie ma schodzić poko nieuspokoi stronę tak y Sąd a po wyjściu z więzienia ma przeprosić tak Stronę iako y Młynarza za iego turbacyą y zaplatania się niewinne.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Immaculatae Conceptionis Beatissimae Mariae Virginis proxima Anno Dni 1744\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Jan Szubartowski młynarz z Wólki z wielkim żalem protestował się przeciw Uczciwemu Tomaszowi Kępie y Michałowi Szyszce Krasnicz [Kraśniczanom?] niebędąc nikogo więcey we młynie tylko ich dwóch temuż protestantowi zginęły świderek żelazny o czym protestant mówił w domu Pana Wójta z pomienionymi o których protestanta zbeształ słowy nieuczciwemi.\n"
            "Sub Eodem Actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "458",
        "pagina": "pag. 224",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Leybusiowa Boruchowiczowa Wdowa (Niewierna, obdukcja); Wojciech Żakowski (Uczciwy, obwiniony); "
            "Jan Szubartowski (Uczciwy, młynarz, aktor); Tomasz Kępa (Uczciwy, pozwany); Michał Szyszka (Uczciwy, pozwany); Norbert Szyszka (syn Michała, wzm.)"
        ),
        "kategoria": "Obdukcja Leybusiowej Boruchowiczowej / Dekret młynarza Szubartowskiego o zaginiony świderek",
        "opis_sprawy": (
            "1) Obdukcja Niewiernej Leybusiowej Boruchowiczowej wdowy, która okazała dwie rany cięte/tłuczone kijem żelaznym zadane przez Uczciwego Wojciecha Żakowskiego: na skroni lewej wzdłuż na półtora członka i na policzku lewym na półtora członka. "
            "2) Dekret w sprawie Uczciwego Jana Szubartowskiego młynarza przeciw Uczciwym Tomaszowi Kępie i Michałowi Szyszce (za syna swego Norberta) o zaginiony we młynie świderek żelazny do dna oraz zniewagę w Domu Sądowym. Sąd odracza sprawę o świderek, aby strony popytały o niego, a za zniewagę przeprasza."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "224.\n"
            "Obdukcya Niewierney Leybusiowey Boruchowiczowey Wdowy która pokazała razów dwa żelaznym kuflem [kijem?] przeciętych na skroni lewym wzdłuż na półczłonka w tey ranie Cerulik powiadał że może być ieszcze szkiełko na policzku lewym rana na półtora członka któremu okaleczeniu daie winę obdukantka Uczciwemu Wojciechowi Żakowskiemu.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Die Sabbathi post Festum Immaculatae Conceptionis Beatissimae Mariae Virginis proxima Anno Dni 1744\n"
            "W sprawie y Akcyi między Uczciwym Janem Szyszko [przekreślone] Szubartowskim Aktorem sprawy a Pozwanymi Uczciwemi Tomaszem Kępą y Michałem Szyszką któren pozwany iest za syna swego Norberta ratione świdierka żelaznego młynarskiego którym świdierkiem młynarczyk do dnia we młynie robił y niebędąc nikogo tylko dwóch pomieniony Tomasz Kępa y Norbert syn Michała Szyszki tenże świderek zginął. Więc na tychże dwóch Aktor powiada że z nich musiał go który wziąć gdyż po odejściu ze młyna zaraz go szukał młynarczyk. Jakoż ci tedy pozwani wymawiaią się że tego świdierka nie brali ani widzieli. Także o swą zniewagę żalił się Aktor że go pomieniony Michał Szyszka w Domu Sądowym znieważył niemaiąc żadney racyi do niego którą zniewagę słyszało wielu ludzi na ten czas będących. Sąd między stronami sprawy wyrozumiawszy a ponieważ Aktor niema dokumentu pewnego o ten świderek lubo nikogo niebyło tylko Pozwani a świderek po ich odejściu iuż niebyło co ten świderek niewart aby obraza miała Pana Boga dziać się zaczym Sąd nakazuie aby się strony dać dyllacyi do dalszego czasu aby strony tak Aktorowa iako y Pozwana staraty [starały] ażeby mogli wypytać się albo też y poznać u kogo którą sprawę strony tego świdierka do dalszego czasu Sąd odkłada. Za zniewagę zaś Aktora Pozwanemu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "459",
        "pagina": "pag. 224v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Jan Szubartowski (aktor); Michał Szyszka (pozwany); "
            "Jakub Bielecki (Uczciwy, aktor) z małżonką; Jędrzej Strzelecki (Uczciwy, 1mus Testis); "
            "Kazimierzowa Pilaszkiewiczowa (Uczciwa, pozwana); Córka Kazimierza Pilaszkiewicza (wzm.)"
        ),
        "kategoria": "Dokończenie dekretu Szubartowskiego / Inkwizycja i dekret Bieleckich vs Pilaszkiewiczowa o płótno",
        "opis_sprawy": (
            "1) Dokończenie dekretu Szubartowskiego vs Szyszka: pozwany ma przeprosić aktora dwoma ludźmi w domu i zwrócić koszta prawne. "
            "2) Inkwizycja z instancji Uczciwego Jakuba Bieleckiego i małżonki (1mus Testis Uczciwy Jędrzej Strzelecki zeznał, że widział córkę Kazimierza Pilaszkiewicza niosącą płótno pod pachą do browaru, potem przyniosła mu garnuszek masła malonki, a on doradził jej oddać płótno młynarzowi, co uczyniła). "
            "3) Dekret w sprawie Uczciwego Jakuba Bieleckiego z żoną przeciw Uczciwej Kazimierzowej Pilaszkiewiczowej o porwane płótno zgrzebne i zwadę w gospodzie (pozwana ma dać aktorom 3 grzywny, sądowi 2 grzywny, 1 dzień więzienia i przeprosić)."
        ),
        "kwoty_i_podatki": "3 grzywny (aktorom), 2 grzywny (sądowi), 1 dzień więzienia (1 grzywna za dzień nieuspokojenia)",
        "transkrypcja": (
            "224v\n"
            "Sąd nakazuie ażeby Aktora w domu iego ludźmi dwiema przeprosił y koszta prawne ażeby mu wrócił gdyż by był Aktor o świderek nieupominał się ani pozywał ale o zniewagę to pozwał przy którey zniewadze y świderek wspominał.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Jakuba Bieleckiego y Małżonki iego wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Jędrzej Strzelecki zeznał żem przyszedł niepomnię w iakie święto z kościoła y stanąłem w sieni w tym wyszła córka Kazimierza Pilaszkiewicza z kościoła ku browarowi niosła płótna kawałek pod pachą potym od wieczora pytała się mnie młynarka u płótna niewidział y iam iey powiedział że ta a ta niosła płótno iakieś zgrzebne y przyszła nazaiutrz do mnie przyniosła mi masła garnuszek malonki iam też doradził radą sposobem ma na nią zaiść o to płótno y tak uczyniła młynarka y to płótno oddała iey.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda post Festum Sanctae Luciae Virginis et Martyris proxima Anno Dni 1744\n"
            "W sprawie y Akcyi między Uczciwym Jakubem Bieleckim y Małżonką iego Aktorami a Pozwaną Uczciwą Kazimierzową Pilaszkiewiczową o to niepomyślne zginącego płótna zgrzebnego które Aktorka zapomniała y to płótno pozwaney córka wzięła iako y oddała Aktorce z którego płótna stał się między stronami swar y zniewaga iak obdukcye świadczą. Sąd między stronami sprawy wyrozumiawszy lubo Aktorka pierwey dała pozwaney w gębę y oderwała ią że o tym niepowiedziała co mało Sąd winny przy czym pozwany z żoną na inne gospody chodziła y napaść dawała a do tego że y Aktorkę pozwana takze skrwawiła y drapów kilkanaście na twarzy pozadawała. Sąd nakazuie Pozwaney ażeby za to dała Aktorom grzywien trzy, sądowi dwie y w więzieniu ma dzień siedzieć a inquantum za dzień nieuspokoi iak stronę tak y sąd to z więzienia do tych niebędzie wypuszczona poko nieodda..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "460",
        "pagina": "pag. 225",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Jakub Bielecki (aktor); Kazimierzowa Pilaszkiewiczowa (pozwana); "
            "Wojciech Żakowski (Uczciwy, kowal, przedmieszczanin kraśnicki); Leybusiowa Boruchowiczowa Wdowa (Niewierna, obywatelka kraśnicka); "
            "Antoni Sorytkowski [Korytkowski?] (komplanator); Mikołaj Biegan [Biegay?] (komplanator); Icek Jarosławski (obywatel kraśnicki, komplanator); Cyrulik (wzm.)"
        ),
        "kategoria": "Komplanacja Wojciecha Żakowskiego kowala z Leybusiową Boruchowiczową wdową",
        "opis_sprawy": (
            "1) Dokończenie dekretu Bieleckiego vs Pilaszkiewiczowa (przeprosiny w domu aktorów). "
            "2) Komplanacja (ugoda przyjacielska) zawarta między Uczciwym Wojciechem Żakowskim kowalem przedmieszczaninem kraśnickim a Niewierną Leybusiową Boruchowiczową wdową za okaleczenie kuflem żelaznym [kijem?]. Komplanatorzy (Antoni Sorytkowski, Mikołaj Biegan, Icek Jarosławski) przysądzili wdowie 16 zł za cierpliwość, cyrulikowi 6 zł, Urzędowi Obojga 5 grzywien po zł 1 gr 18, komplanatorom 2 grzywny oraz 2 dni więzienia dla Żakowskiego."
        ),
        "kwoty_i_podatki": "16 zł (wdowie); 6 zł (cyrulikowi); 5 grzywien po 1 zł 18 gr (8 zł Urzędowi); 2 grzywny (komplanatorom)",
        "transkrypcja": (
            "225.\n"
            "a po wyjściu z więzienia ażeby Aktorkę ludźmi albo sąsiadami przeprosiła w domu Aktorów.\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Wojciechem Żakowskim kowalem przedmieszczaninem kraśnickim z iedney a między Niewierną Leybusiową Boruchowiczową Wdową obywatelką kraśnicką z drugiey strony stanęła komplanacya w niczym nieodmienna y we wszystkich punktach niżey opisanych dotrzymana y wypełniona ratione okaleczenia kuflem żelaznym pomienioney wdowy przez wyżey pomienionego Wojciecha Żakowskiego. Na którą komplanacyą niżey na podpisach mężowie będąc zaproszeni za to okaleczenie iako za cierpliwość koszt w gospodarstwie omieszkania także y cerulikowi za wygoienie takową zapłatę naznaczyli. Iey że nakazali dać co instanti za cierpliwość zło: szesnaście, cerulikowi zło: sześć. Zabiegaiąc zaś ciż sławetni mężowie z niewiernym niżey wyrażonym z tey strony na tę komplanacyą zaproszonym aby się podobna okazyia niedzieła więc na Urząd Oboyga dał pomieniony Wojciech Żakowski grzywien pięć zupełnych po złotym iednym y po gr 18. Co wszystko wypłaciwszy y stronę okaleczoną przeprosiwszy ma w więzieniu tenże Wojciech Żakowski dwa dni za kłótnię siedzieć, komplanatorom za ich fatygę grzywien dwie dać. Na co obiedwie strony tak maią tym się kontentować według decyzyi wyżey wyrażoney ręce im po dwa razy dali y sami też iako pisać nieumieiętni rękami swemi znaki krzyża świętego położyli Antoni Sorytkowski [Korytkowski?] + Mikołaj Biegan [Biegay?] + także y Icek Jarosławski Obywatel kraśnicki Pismem [hebrajskim] podpisał się [podpis hebrajski]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "461",
        "pagina": "pag. 225v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Antoni Szulcański [Szulciński?] (Uczciwy, protestant / aktor); Antoni Okoń (Uczciwy, obwiniony / pozwany); "
            "Grzegorz Rycerz (Uczciwy, aktor); Wojciech Droga (Uczciwy, pozwany)"
        ),
        "kategoria": "Protestacja i dekret Szulcańskiego vs Okoń / Sprawa Rycerza vs Droga o owies",
        "opis_sprawy": (
            "1) Protestacja Uczciwego Antoniego Szulcańskiego przeciw Uczciwemu Antoniemu Okoniowi o uderzenie zębami w nos aż krew poszła w obecności ludzi wiary godnych. "
            "2) Dekret w sprawie Uczciwego Antoniego Szulcańskiego przeciw Uczciwemu Antoniemu Okoniowi o pobicie na gospodzie (inkwizycja wykazała, że Okoń był motorem do zwadki i wypchnął aktora, który dobrze iest w Regestr Braterski Cechowy zapisany; pozwany ma dać 2 grzywny aktorowi, 1 grzywnę sądowi, 1 dzień więzienia i przeprosiny). "
            "3) Początek dekretu w sprawie Uczciwego Grzegorza Rycerza przeciw Uczciwemu Wojciechowi Drodze o zagrabienie 2 ćwierci owsa aktora w dworskiej dzierżawie."
        ),
        "kwoty_i_podatki": "2 grzywny (aktorowi), 1 grzywna (sądowi); 2 ćwierci owsa (przedmiot sporu)",
        "transkrypcja": (
            "225v\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia post Festum Sanctae Luciae proxima Anno Dni 1744\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Antoni Szulcański solennie z wielkim żalem protestował się przeciw Uczciwemu Antoniemu Okoniowi który zapomniawszy boiaźni Bożey y miłości bliźniego protestantowi dał w policzek aż z nosa krew zaszła przy którym uderzeniu byli ludzie wiary godni.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sanctae Luciae Virginis et Martyris proxima Anno Dni 1744\n"
            "W sprawie y Akcyi między Uczciwym Antonim Szulcańskim Aktorem sprawy a Pozwanym Uczciwym Antonim Okoniem oto ratione pobicia Aktora na gospodzie iako się z inkwizycyi pokazało że był pozwany motorem do zwadki gdy zaś Aktorowi przezwiska wymawiał wiedząc dobrze iako iest w Regestr Braterski Cechowy zapisany. Sąd między stronami sprawy wyrozumiawszy nakazuie Pozwanemu ażeby dał Aktorowi za iego niewinne poniewieranie bez dania okazyi grzywien dwie Sądowi grzywnę iednę y więzienia dzień siedzieć a po wyjściu z więzienia maią się strony zobopólnie przeprosić.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sanctae Luciae Virginis et Martyris proxima Anno Dni 1744\n"
            "W sprawie y Akcyi między Uczciwym Grzegorzem Rycerzem Aktorem a Pozwanym Uczciwym Wojciechem Drogą oto ratione zagrabienia owsa Aktorowego dwie ćwierci który teraz pozwany w dworskiej dzierżawie alias one z podatku zasiewa na której to ćwierci miał sucessor tey ćwierci choć kawałek owsa a drugie dwoie staiek [lub dwoie staien?] Aktor któren sucessor swoy owies co miał zwiózł a Aktorów owies za czynsz y winne powinności wziął z pola do siebie bez opowiedzenia urzędnego czego był niepowinien czynić swoią radą brać. Sąd..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "462",
        "pagina": "pag. 226",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Grzegorz Rycerz (aktor); Wojciech Droga (pozwany); "
            "Maciej Fruga (Uczciwy, protestant); Jan Ćwik (Uczciwy, obwiniony) z małżonką; "
            "Jędrzej Piasecki (Cechmistrz kunsztu szewskiego janowskiego); Jakub Żyć (Brat cechowy janowski); "
            "Imć Pan Żółtowski (Pisarz prowentowy); Komisarz z Woli; Imć Pan Zebrzydowski [Żebrowski?]; Marcin Zbystaw (Imć Pan, Administrator wyżnicki); Lazarzowie ze wsi Wyżnicy (wzm.)"
        ),
        "kategoria": "Dekret Rycerza vs Droga / Protestacja Frugi vs Ćwikowie / Kwitacja szewców janowskich (Lazarzowie)",
        "opis_sprawy": (
            "1) Dokończenie dekretu Rycerza vs Droga (pozwany ma oddać owies Aktorowi, zapłacić 2 grzywny aktorowi, 1 grzywnę sądowi i 1 dzień więzienia; do innych przedmieszczańskich pretensji ma wolne prawo). "
            "2) Protestacja Uczciwego Macieja Frugi przeciw Uczciwemu Janowi Ćwikowi i jego żonie o zniewagę we młynie (wyzywanie od parchów, rozdarty rękaw żupana). "
            "3) Kwitacja cechmistrza kunsztu szewskiego janowskiego Jędrzeja Piaseckiego i brata cechowego Jakuba Życia z odbioru z rąk Imci Pana Marcina Zbystawa administratora wyżnickiego reszty zasądzonych na braciach Lazarzach ze wsi Wyżnicy kosztów za pobicie i szkody podczas jarmarku na św. Marcin w Kraśniku."
        ),
        "kwoty_i_podatki": "6 kop owsa (albo 2 ćwierci); 2 grzywny (aktorowi) + 1 grzywna (sądowi); reszta kosztów od Lazarzów (dokończenie na #463)",
        "transkrypcja": (
            "226.\n"
            "między stronami sprawy wyrozumiawszy nakazuie Pozwanemu ażeby ten owies co do snopków Aktorowi do iego stodoły zawiózł wyższy cieższy [większy?] sobie snopków sześć albo kopiey zaś co owies odebrawszy Aktor ma mu dać czynsz z staia y do gorzałkowego według proporcyi przyłożyć, z drugich zaś dwóch staiek na których miał sucessor owies niema się upominać o czynsz sucessorowi a że zaś ważył się swą wolnie sprawiedliwość sobie robić Pozwany bez rozkazu urzędnego za to ma dać Aktorowi grzywien dwie y Sądowi grzywnę iednę y więzienia dzień siedzieć po przeczytanym dekrecie z którego niewynidzie poko nieuspokoi w grzywnach iak stronę tak y Sąd albo się nie zaręczy iako uspokoi, a co zaś ma do innych przedmieszczan pretensyi które tam na tey ćwierci siali z któremi ma wolne prawo.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta in Vigilia Nativitatis Christi Domini proxima Anno Dni 1744\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciej Fruga solennie się z wielkim żalem przeciw Uczciwemu Janowi Ćwikowi y Małżonce iego iż on zapomniawszy boiaźni Bożey y miłości bliźniego małżonka pomienionego Jana Ćwika słowy nieuczciwemi znieważyła ty piecuszku wargi wystawiwszy ty łtugie [ty dłubie?] świnie parszywy, względnie się dosyć y w koszulę y policzek dała rękaw żupana rozdarto którą zniewagę słyszało tak wiele ludzi we młynie będących o co iterum atque iterum protestant protestuie się.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia post Festum Nativitatis Christi Proxima Anno Dni 1744\n"
            "Niżey na podpisie wyrażeni zeznawamy skryptem naszym iż z Dekretu nakazanego Jmci Pana Żółtowskiego Pisarza prowentowego z Woli Wielmożnego Jmci Pana Komissarza y... przez pomienionego Jmci Pana Zeb-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "463",
        "pagina": "pag. 226v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Jędrzej Piasecki (Cechmistrz kunsztu szewskiego janowskiego); Jakub Żyć (Brat cechowy janowski); Marcin Zbystaw (Imć Pan, Administrator wyżnicki); Lazarzowie ze wsi Wyżnicy (wzm.); "
            "Antoni Szulcański (Uczciwy, manifestant / obwiniony); Marcin Morel (Uczciwy, manifestant / obwiniony)"
        ),
        "kategoria": "Kwitacja szewców janowskich (c.d.) / Wzajemne manifestacje Szulcańskiego i Morela",
        "opis_sprawy": (
            "1) Dokończenie kwitacji Jędrzeja Piaseckiego i Jakuba Życia z odbioru 200 zł (z rąk Imci Pana Marcina Zbystawa administratora wyżnickiego) tytułem zasądzonych kosztów za napaść Lazarzów ze wsi Wyżnicy na jarmarku w Kraśniku na św. Marcin. "
            "2) Wzajemne manifestacje i obdukcje Uczciwego Antoniego Szulcańskiego i Uczciwego Marcina Morela (`Sub Eodem Actu`): Szulcański okazał 14 drapów po głowie, twarzy i szyi oraz 3 rany na palcu lewej ręki, na łokciu i na kolanie; Morel okazał 6 ran na uszach i szyi oraz wyrwane włosy."
        ),
        "kwoty_i_podatki": "200 zł (odebrane od administratora wyżnickiego za napaść Lazarzów)",
        "transkrypcja": (
            "226v\n"
            "-rzydowskiego [Żebrzydowskiego?] ferowanego na Lazarzów ze wsi Wyżnicy y innych pomocników, za nasze szkody nam poczynione podczas Jarmarku w Kraśniku na Święty Marcin których to kosztów nam przysądzonych odebraliśmy złotych dwieście z rąk Jmci Pana Marcina Zbystawa Administratora Wyżnickiego z których odebrania kwituiemy na co dla lepszey wagi y wiary iako pisać nieumieiętni swemi rękami własnemi kładziemy znaki Krzyża Świętego Jędrzej Piasecki Cechmistrz kunsztu szewskiego janowskiego + Jakub Żyć Brat Cechowy +\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem y Aktami Wójtowskiemi osobiście stanąwszy Uczciwy Antoni Szulcański solennie się manifestował przeciw Uczciwemu Marcinowi Morelowi który zapomniawszy boiaźni Bożey y miłości bliźniego Manifestantowi drapy pozadawał po głowie po twarzy y po szyi drapów 14 tenże obdukant razów trzy pokazał na palcu u ręki lewey na łokciu y na kolanie tenże obdukant włosy oberwane prezentował.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Marcin Morel solennie się z wielkim żalem manifestował przeciw Uczciwemu Antoniemu Szulcańskiemu który zapomniawszy boiaźni Bożey y miłości bliźniego manifestantowi razy krwawe paznogciami pozadawał których razów na uszach y po szyi sześć y włosy prezentował oberwane.\n"
            "Sub Eodem Actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "464",
        "pagina": "pag. 227",
        "data_rok": "1744 / 1745",
        "osoby_i_podmioty": (
            "Antoni Chotecki (plenipotent księdza Bobrowskiego); Imć Ksiądz Bobrowski (Zakonu Dominikańskiego); "
            "Majer Eliaszowicz (Żyd, obywatel kraśnicki) z żoną; Szymon Marszałek (Sławetny, Wójt kraśnicki); Starsi y Duchowni Synagogi Kraśnickiej (wzm.); "
            "Paweł Kowalus (mieszczanin miasta Modliborzyc, kwitujący); Lazarzowie (wzm.); "
            "Stanisław Zarzycki (Zacnie Sławetny, Wójt miasta Chodla, instancja)"
        ),
        "kategoria": "Jurament Majera Eliaszowicza w bożnicy / Przejście na 1745 r. / Kwitacja Kowalusa / Inkwizycja wójta Chodla",
        "opis_sprawy": (
            "1) Jurament (przysięga) w bożnicy kraśnickiej na Rodał wykonany 29 grudnia 1744 r. przez Żyda Majera Eliaszowicza, jego żonę i trzeciego świadka w obecności Antoniego Choteckiego plenipotenta księdza Bobrowskiego dominikanina (okradzionego podczas noclegu w Kraśniku) oraz wójta Szymona Marszałka (że nic nie wiedzą o zgubie ani nie mieli przechowania). "
            "2) Pierwszy wpis z roku 1745 (`Feria Quinta post Festum Sanctorum Trium Regum Anno Dni 1745to`): kwitacja Pawła Kowalusa mieszczanina z Modliborzyc z odbioru 210 zł zasądzonych dekretem komisarskim za pobicie i szkodę podczas jarmarku na św. Marcin. "
            "3) Początek inkwizycji na instancję Zacnie Sławetnego Stanisława Zarzyckiego wójta miasta Chodla."
        ),
        "kwoty_i_podatki": "210 zł (odszkodowanie dla Pawła Kowalusa z Modliborzyc)",
        "transkrypcja": (
            "227.\n"
            "Niżey na podpisie wyrażony znaię skryptem moim iż maiąc plenipotencyą daną od Jmci Księdza Bobrowskiego Zakonu Dominikańskiego który przeieżdzaiąc przez Kraśnik y nocuiąc u Żyda Maiera Eliaszowicza obywatela kraśnickiego tamże w nocy podkopawszy się do sieni okradziono, którey szkody rekwiruiąc iako plenipotent temuż pomienionemu Maierowi Eliaszowiczowi dekretem Starszych y Duchownych Synagogi Kraśnickiey na którym dekrecie zasiadać będzie przełożony Sławetny Szymon Marszałek Wójt Kraśnicki tedy nakazano aby samo trzec y z żoną przysiągł w Bożnicy na Rodał według roty w zakonie opisaney in hanc Juramenti rotam, iako my gospodarsko niewiemy o tey zgubie aniśmy iey sami brali, aniśmy z nikim niemieli przechowu ani namowy, ani z naszych domowych nie iest tey kradzieży uczynię aniśmy o tey zgubie niesłyszeli do tych czas. Ten Jurament samo trzec iest wykonany przy bytności moiey na co się podpisuię Datt: w Kraśniku d. 29 mensis Xbris 1744 Roku Antoni Chotecki\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta post Festum Sanctorum Trium Regum Anno Dni 1745to\n"
            "Niżey na podpisie wyrażony zeznawam skryptem moim iż odebrałem od Urzędu Kraśnickiego mnie Dekretem Kommissarskim przysądzonych zł 210 za moię cierpliwość y szkodę która mnie spotkała podczas Jarmarku w Dzień Świętego Marcina z których odebrania kwituię na co iako pisać nieumieiętny swą ręką własną kładę Znak Krzyża Świętego Paweł Kowalus Mieszczanin Miasta Modliborzyc +\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sanctorum Trium Regum Proxima Anno Dni 1745to\n"
            "Na Instancyą Zacnie Sławetnego Pana Stanisława Zarzyckiego Wójta Miasta Chodla wysłuchana iest Inkwizycya którey Inkwizycyi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "465",
        "pagina": "pag. 227v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Stanisław Zarzycki (wójt Chodla, instancja); Michał Wroncki (Uczciwy, mieszczanin Chodla, 1mus Testis); Jakub Fijałek (Uczciwy, mieszczanin Chodla, 2dus Testis); "
            "Kazimierz Modrzycki (Urodzony Pan, z drugim szlachcicem nieznajomym); "
            "Antoni Szulcański (Uczciwy, aktor); Marcin Morel (Uczciwy, pozwany)"
        ),
        "kategoria": "Inkwizycja wójta Chodla (kupno klaczy) / Dekret Szulcańskiego vs Morel",
        "opis_sprawy": (
            "1) Inkwizycja z instancji wójta Chodla Stanisława Zarzyckiego: świadkowie Michał Wroncki i Jakub Fijałek mieszczanie chodelscy zeznali pod przysięgą, że do gospody wójta przyjechał Urodzony Kazimierz Modrzycki z nieznajomym szlachcicem mającym klacz, i wójt rekomendował Modrzyckiemu odkupienie jej po powrocie z Lublina za nagrodą, lecz Modrzycki nazajutrz przejeżdżając nie wstąpił (klacz warta była zł 26). "
            "2) Dekret w sprawie Uczciwego Antoniego Szulcańskiego przeciw Uczciwemu Marcinowi Morelowi o wzajemne pobicie i podrapanie w kłótni o przezwisko „Judasz” (pozwany ma dać aktorowi 3 grzywny, sądowi 2 grzywny i 1 dzień więzienia; aktor za nazwanie pozwanego Judaszem ma dać mu 1 grzywnę, sądowi 1 grzywnę i 1 dzień więzienia; wzajemne przeprosiny)."
        ),
        "kwoty_i_podatki": "26 zł (wartość klaczy); 3 grzywny + 2 grzywny (od pozwanego), 1 grzywna + 1 grzywna (od aktora)",
        "transkrypcja": (
            "227v\n"
            "tenor takowy\n"
            "1mus Testis Uczciwy Michał Wroncki Mieszczanin Miasta Chodla sub Juramento recognovit iż do gospody domu Zacnie Sławetnego Pana Wójta Chodelskiego na ten czas przyiechał szlachetnie Urodzony Pan Kazimierz Modrzycki z drugim szlachcicem którego nieznam y niewiem iak się zowie któren szlachcic nieznaiomy miał klacz, a Pan Modrzycki mówił do Pana Wójta Chodelskiego y rekomendował aby ten pił klacz u tegoż szlachcica nieznaiomego a ia powróciwszy nazad z Lublina to ią odkupię y wrócę pieniądze z nagrodą WM Panu, tenże Pan Modrzycki nazaiutrz iadąc nazad przez Chodel ani tędy niewstąpił, ieżeliby mówił do chłopca syna Pana Wójta że miał wstąpić do Pana Oyca a niewstąpił, y niemiał konia powodnego a teraz zanim koń bieży razem bez kulbaki y bozu z deski więcey nie iestem wiadomy. Ta klacz była warta zł 26.\n"
            "2dus Testis Uczciwy Jakub Fijałek Mieszczanin Chodelski Similia recognovit sub Juramento\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Antonim Szulcańskim Aktorem sprawy a Pozwanym Uczciwym Marcinem Morelem oto ratione pobicia się między sobą y podrapania iako obdukcye z obydwu stron zapisane świadczą tudzież iako sobie strony przymawiały y w oczy wymawiały sobie, a lubo okazyia się wszczęła że Aktora ze pozwanemu Judasza raz zadał y nazwał Judaszem o które słowo Pozwany będąc pijanym sprzeciwił się y za to słowo dał w gębę Aktorowi y w tym się za czupryny pochwycili iako włosy y kołtuny prezentowali. Sąd tedy między stronami sprawy wyrozumiawszy y Inkwizycyą przesłuchawszy widząc dużo podrapanego Aktora nakazuie Pozwanemu ażeby dał Aktorowi grzywien trzy y Sądowi grzywien dwie y więzienia dzień aby siedział. Aktorowi także nakazuie ażeby dał za nazwanie Judaszem pozwanego któremu ma dać grzywnę iednę y Sądowi grzywnę iednę y więzienia aby dzień siedział, po uspokoieniu według dekretu maią się strony zobopólnie przeprosić."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "466",
        "pagina": "pag. 228",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Wojciech Łuczkiewicz (kwitujący); Marcin Morel (Uczciwy, mieszczanin kraśnicki); "
            "Jan Szydłowski (Imć Pan, rekwirujący imieniem Starosty Lubelskiego); Stanisław Wybranowski (Wielmożny Imć Pan, Starosta Lubelski); "
            "Saul Wigdorowicz (Starozakonny, aktor); Mikołaj Grzymek (Sławetny, pozwany) z Zofią małżonką i synami; Krzysztof Grzymek (Uczciwy, pozwany)"
        ),
        "kategoria": "Kwitacja Łuczkiewicza z Morelem / Dylacja dla Wigdorowicza i Grzymków / Sprawa o dług i fury",
        "opis_sprawy": (
            "1) Kwitacja Wojciecha Łuczkiewicza z zadośćuczynienia od Uczciwego Marcina Morela mieszczanina kraśnickiego za poranienie na jarmarku w Kraśniku w dzień Trzech Króli, w obecności Imci Pana Jana Szydłowskiego działającego imieniem Wielmożnego Imci Pana Stanisława Wybranowskiego Starosty Lubelskiego. "
            "2) Dylacja do środy przyszłej w sprawie Starozakonnego Saula Wigdorowicza przeciw Sławetnemu Mikołajowi Grzymkowi, Zofii i synom dla uczynienia porachunku przy dwóch deputowanych ławnikach. "
            "3) Początek dekretu w sprawie Niewiernego Saula Wigdorowicza i syna przeciw Uczciwemu Krzysztofowi Grzymkowi o dług 35 zł 1 gr z rejestrów i sprzecznych 13 zł za fury."
        ),
        "kwoty_i_podatki": "35 zł 1 gr (dług z rejestrów); 13 zł (pretensja za fury)",
        "transkrypcja": (
            "228.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Dominicam primam post Epiphaniam Anno Dni 1745to\n"
            "Ja niżey na podpisie wyrażony zeznaię tym skryptem moim iż ia będąc poranionym w Kraśniku na Jarmarku w Dzień SS. Trzech Królów wyżey wyrażonym za które poranienie iestem ukontentowany od Uczciwego Marcina Morela Mieszczanina Kraśnickiego któren mnie był uraził do którego niemam iuż o to poranienie żadney pretensyi anim się iuż niepowinien nigdy o to poranienie upominać ani mścić ani nikogo przemawiać aby się o to upominał albo mścił. Więc tegoż pomienionego Marcina Morela kwituię przy bytności Jmci Pana Jana Szydłowskiego rekwiruiącego imieniem W. Jmci Pana Stanisława Wybranowskiego Starosty Lubelskiego na co przy tymże pomienionym Jmci Panu Szydłowskim iako pisać nieumieiętny kładę Znak Krzyża Świętego Woyciech Łuczkiewicz +\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Saulem Wigdorowiczem Aktorem a Pozwanemi Sławetnym Mikołaiem Grzymkiem y Zofią małżonkami y z innemi dłużnikami pomienionego Aktora daie Sąd dyllacyi do środy przyszłey z tą kondycyą ażeby ciż dłużnicy dnia iutrzeyszego uczynili we wszystkim porachunek do którego porachunku z Sądu są deputowani dwóch Ławnicy ażeby przy nich należyty porachunek był uczyniony y z gotowizną na termin wyżey wyrażony bez pozwu stawali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Dominicam Secundam post Epiphaniam Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Niewiernym Saulem Wigdorowiczem y Synem iego Aktorami a Pozwanym Uczciwym Krzysztofem Grzymkiem oto ratione długu opisanego w iego regestrach którego długu iest zło: 35 groszy ieden, y sprzecznych zło: 13. Na ten dług Pozwany takową racyą daie że lubo ia pod czas opisowania tego regestru byłem y mówiłem że rachuię co chcecie, bom się niepoczuwał do tego długu anim się na tym porachunku niepodpisał gdy żem ia ten dług zbo-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "467",
        "pagina": "pag. 228v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Saul Wigdorowicz z synem (aktorzy); Krzysztof Grzymek (pozwany); "
            "Jędrzej Płaguta [Płakuta?] (Uczciwy, manifestant); Zofia Płagutowa (małżonka Jędrzeja, ciężarna); "
            "Josek Baran (Niewierny, obwiniony); Imć Ksiądz Józef Falkowski (Przeor Konwentu Kraśnickiego); Sługa Miejski (wzm.)"
        ),
        "kategoria": "Dekret Wigdorowicza vs Grzymek (48 zł 1 gr) / Manifestacja Płagutów vs Josek Baran (poronienie/śmierć dziecka)",
        "opis_sprawy": (
            "1) Dokończenie dekretu Saula Wigdorowicza z synem przeciw Krzysztofowi Grzymkowi: łącznie dług wynosi 48 zł 1 gr; sąd nakazuje Saulowi przysiąc w bożnicy na rodał o prawdziwości długu z rejestrów (i że brat pozwanego nie odwiózł furami ani nie zapłacił), a pozwanemu nakazuje oddać sumę 48 zł 1 gr po przysiędze. "
            "2) Manifestacja Uczciwego Jędrzeja Płaguty [Płakuty?] i Zofii małżonków przeciw Niewiernemu Joskowi Baranowi Żydowi o uderzenie ciężarnej Zofii łokciem w lewy bok w wigilię Bożego Narodzenia (za to, że winien był im 9 gr za żebro/kawałek), wskutek czego Zofia ciężko chorowała, przedwcześnie urodziła z wielką biedą i dziecko zaraz tegoż dnia umarło; świadkiem przy konfessacie był przeor konwentu kraśnickiego ks. Józef Falkowski i sługa miejski."
        ),
        "kwoty_i_podatki": "48 zł 1 gr (dług zasądzony pod przysięgą w bożnicy); 9 gr (spór przed uderzeniem)",
        "transkrypcja": (
            "228v\n"
            "-żem wypłacił y furami odwiózł ieszcze by mi się należało od Aktorów za fury odwiezione złotych 13. Powiada Pozwany. Sąd między stronami sprawy wyrozumiawszy a ponieważ między temi stronami iest wielka sprzeczka że sobie nic a nic nieprzyznawaią, iednak Sąd uważaiąc że o ten dług od lat kilku między niemi sprzeczka przez które lata Aktorowie za świeżey pamięci nieupominali się. Tedyż Sąd bliższym czyniąc Aktorów że sobie notowali co pozwany brał y co na to dał, y siłę mógł furami odwieźć więc nakazuie Saulowi ażeby na ten dług przysiągł w Bożnicy na Rodał według roty w zakonie opisaney iako ten dług iest prawdziwy y prawdziwie napisany także y tego co brat od pozwanego to niewzięły w ten dług ani fury które odprawiał pozwany w porachunek nieweszły, y iako od nich za zapłatę brał y iuż się nic a nic nieprzychodzi od nich Aktorów Pozwanemu któren ma jurament wykonać w dzień ich przyszły. Pozwanemu zaś Sąd nakazuie ażeby w tych dniach zaraz pieniądze 48 zł gr 1 oddał iako Aktor przysięże że tak zaraz iemu było oddanych zło: 48 gr 1.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sanctae Agnetis Virginis et Martyris Proxima Anno Dni 1745to\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Jędrzej Płaguta [Płakuta?] y Zofia małżonka iego Aktorowie z wielkim żalem manifestowali przeciw Niewiernemu Joskowi Baranowi Żydowi iż on zapomniawszy boiaźni Bożey widząc żydź po pomienioney Zofii w ciąży będącey zaraz za ręce y uderzył łokciem prawym o lewy bok mówiąc do niey winnaś mi groszy dziewięć którą iako prędko uderzywszy zaraz instigowała na bok które uderzenie stało się w wilią Bożego Narodzenia, od którego uderzenia pomieniona Zofia małżonka inaczey ołazy [okazała?] niemiałam tylko z tego uderzenia bokiem o liadę do czasu dziecięcia niedonosiła w którem ledwo z wielką bidą urodziła y ledwo co ochrzczone zostało zaraz tegoż dnia umarło przy którym manifeście był Jmć Ksiądz Józef Falkowski Przeor Konwentu Kraśnickiego zesłanym od W. Jmci Księdza..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "468",
        "pagina": "pag. 229",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Ksiądz Proboszcz Kraśnicki (W. Imć, wzm.); Sługa Miejski (wzm.); "
            "Wawrzyniec Sokołek (właściciel żupana); Marcinowa Ćwikowa (właścicielka pierzyny); Lewkowa Wdowa (Niewierna, wierzycielka zastawna); "
            "Mikołaj Pieczek (Sławetny, Cechmistrz kunsztu sukienniczego janowskiego, manifestant); Mateusz Optocik (Sławetny, mieszczanin miasta Janowa, manifestant); "
            "Izrael Leybusiowicz (Niewierny, obywatel kraśnicki, pozwany)"
        ),
        "kategoria": "Taksa zastawów u Lewkowej / Wielka manifestacja mieszczan janowskich przeciw Izraelowi Leybusiowiczowi",
        "opis_sprawy": (
            "1) Dokończenie manifestacji Płagutów (wzmianka o wysłaniu przez księdza proboszcza kraśnickiego i obecności sługi miejskiego). "
            "2) Taksa zastawów u Niewiernej Lewkowej wdowy: żupan granatowy nicowany nowym futrem sfutrowany Wawrzyńca Sokołka (7 zł) oraz pierzyna z płachtą nową zgrzebną i poszewką na pierzynie zgrzebna Marcinowej Ćwikowej (11 zł). "
            "3) Manifestacja Sławetnych Mikołaja Pieczka cechmistrza kunsztu sukienniczego i Mateusza Optocika mieszczan janowskich przeciw Niewiernemu Izraelowi Leybusiowiczowi o niesłuszne posądzenie 12 Janowian w karczmie kłodnickiej (jadących na jarmark do Bełżyc) o kradzież 1000 tynfów, zamknięcie wszystkich w karczmie i wymuszenie rewizji (trzęsienia)."
        ),
        "kwoty_i_podatki": "Taksa: 7 zł (żupan), 11 zł (pierzyna z płachtą i poszewką); 1000 tynfów (rzekomo skradzione w karczmie kłodnickiej)",
        "transkrypcja": (
            "229.\n"
            "Proboszcza Kraśnickiego przy którym uderzeniu był sługa mieyski.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi in Vigilia Purificationis Gloriosissimae Mariae Virginis Proxima Anno Dni 1745\n"
            "Taxa żupana granatowego nicowanego nowym futrem sfutrowanego któren iest otaxowany złotych siedm, pierzyna otaxowana z płachtą nową zgrzebną także y poszewka na pierzynie zgrzebna iest otaxowana złotych jedenaście te wyżey zastawy są zastawne u Niewierney Lewkowey wdowy żupan Wawrzyńca Sokołka a pierzyna Marcinowey Ćwikowey.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Purificationis Gloriosissimae Mariae Virginis Proxima Anno Dni 1745\n"
            "Przed Urzędem y Aktami Radzieckiemi y Wójtowskiemi y Ławniczemi Oboygim przysięgłemi kraśnickiemi osobiście stanąwszy Sławetni Mikołaj Pieczek Cechmistrz kunsztu sukienniczego y Mateusz Optocik Mieszczanie Miasta Janowa solennie się manifestowali przeciw Niewiernemu Izraelowi Leybusiowiczowi obywatelowi kraśnickiemu o to iż pomienieni manifestanci iadąc na Jarmark do Bełżyc y przyiechawszy do karczmy kłodnickiey iuż świtaniem y stanęli w karczmie na popas, na którym popasie zadał pomieniony Izrael Leybusiowicz przerzeczonym manifestantom złodzieystwo iż mu wyięli pieniędzy z taśmą tynfów tysiąc przy tychże manifestantach było ludzi z Janowa wszystkich dwanaście któremi karczmę zamknięto y koniecznie te pieniądze oddać kazało, co się musieli trząść y wytrząsnąwszy się to im powiedział pomieniony Izrael Leybusiowicz że ia was znaydę w Janowie ponieważ żeśmy iednego Pana gdyż y wiary im niedał choć się trzęśli mówiąc że to możecie gdzie schować albo od siebie odrzucić o co iterum atque iterum manifestanci manifestuią się.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sławetnych Mikołaia Pieczka Cechmistrza kunsztu sukienniczego y Mateusza Optocika Mieszczan Janowskich wysłuchana..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "469",
        "pagina": "pag. 229v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Mikołaj Pieczek (instancyonujący); Mateusz Optocik (instancyonujący); "
            "Tomasz Kwiecień (Sławetny, mieszczanin janowski, 1mus Testis); Antoni Moskalik (Uczciwy, mieszczanin janowski, 2dus Testis); Maciej Zysiek (Uczciwy, 3tius Testis); "
            "Izrael Leybusiowicz (Niewierny, obywatel kraśnicki, składający deprekację)"
        ),
        "kategoria": "Inkwizycja w sprawie karczmy kłodnickiej / Deprekacja Izraela Leybusiowicza pod wadium 50 grzywien",
        "opis_sprawy": (
            "1) Inkwizycja z instancji Mikołaja Pieczka i Mateusza Optocika: świadkowie Tomasz Kwiecień, Antoni Moskalik i Maciej Zysiek zeznali pod przysięgą, że w karczmie kłodnickiej (lub kłodnicko-bełżyckiej) Żydzi rozmawiali o nocujących Janowianach i zaginionych pieniądzach, a Izrael oświadczył, iż w Janowie będzie się upominał, bo to rzemieślnicy i nie powinni byli brać. "
            "2) Stawienie się Niewiernego Izraela Leybusiowicza przed Urzędem Obojga, który wyparł się pomówienia o kradzież 1000 tynfów i poddał się pod wadium 50 grzywien nieodpuszczonych na Skarb Pański (dokończenie na #470)."
        ),
        "kwoty_i_podatki": "1000 tynfów (przedmiot manifestacji); wadium 50 grzywien na Skarb Pański",
        "transkrypcja": (
            "229v\n"
            "iest Inkwizycya którey Inkwizycyi iest tenor takowy\n"
            "1mus Testis Sławetny Tomasz Kwiecień Mieszczanin Janowski tacto pectore recognovit iż ia przyiechawszy do karczmy kłodnickiey po odieździe Mieszczan Janowskich y wszedłem do izby aż Żydzi gadaią między sobą y żalą się przede mną mówiąc żeśmy nieufali [żalą się...] że nocowali Janowianie y iednemu Żydowi pieniędzy zginęło a naywięcey było porozumienie na tych którzy blisko przy nim leżeli, iam się odezwał do Żydów że y ia iest z Janowa to się pytać będę którzy by mieli być uczynkami.\n"
            "2dus Testis Uczciwy Antoni Moskalik Mieszczanin Janowski tacto pectore recognovit iż ia iadąc do Bełżyc przyszedłem do izby aż Żydzi rzekli do mnie że tu janowscy mieszczanie nocowali y pieniądze im zginęły.\n"
            "3tius Testis Uczciwy Maciej Zysiek tacto pectore recognovit iż przyiechawszy do karczmy kłodnickiey iadąc do Bełżyc y rzekł Żyd kraśnicki do nas tak wielu mieszczan że mi pieniądze zginęły ale my iednego Boga y Pana to się będę upominał mieszczanom janowskim że mi nikt inszy nie wziął tylko oni, na com mu odpowiedział że to rzecz niepodobna aby mieli brać gdyż to rzemieślnicy nietylko by mieli wziąć z kieszeni ale tak rozumiem że choć by nalazł który to by wrócił tak trzymam po każdym iako y sam po sobie.\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem Oboygim y Aktami Radzieckiemi y Wójtowskiemi y Ławniczemi osobiście stanąwszy Niewierny Izrael Leybusiowicz Obywatel Kraśnicki przeciwko któremu uczynili Manifest Mieszczanie Janowscy o zadanie pieniędzy skradzionych tysiąca tynfów którego zadania tenże pomieniony Izrael zaparł się lubo miał szkodę po brata alem niemówił na żadnego janowskiego mieszczanina anim mu zadawał y na potym zadawać niepowinienem a inquantum bym kiedy mówił pod doświadzeniem na któregożkolwiek z mieszczan janowskich bym na siebie zakładam grzywien nieodpuszczonych że będę powinien dać na Skarb Pański Nro 50 także y Panowie Mieszczanie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "470",
        "pagina": "pag. 230",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Izrael Leybusiowicz (podpis hebrajski); Jędrzej Piasecki (Cechmistrz kunsztu szewskiego); Mikołaj Dryniowicz (Cechmistrz kunsztu...); "
            "Wojciech Świrgał; Jakub Żyć; Michał Wojtonik; "
            "Eliasz Moskowicz (Niewierny, obywatel kraśnicki, protestant) z małżonką Leą; Mieszczanie Janowscy (obwinieni); "
            "Dawid Rzeźnik (Niewierny, aktor); Jan Ćwik (Uczciwy, pozwany)"
        ),
        "kategoria": "Deprekacja Izraela Leybusiowicza (podpisy) / Protestacja Eliasza Moskowicza vs Janowianie / Sprawa Dawida Rzeźnika vs Ćwik",
        "opis_sprawy": (
            "1) Dokończenie deprekacji Izraela Leybusiowicza wobec mieszczan janowskich pod wzajemnym wadium 50 grzywien (podpisy hebrajskie Izraela oraz znaki krzyża: Jędrzeja Piaseckiego cechmistrza szewskiego, Mikołaja Dryniowicza cechmistrza, Wojciecha Świrgała, Jakuba Życia, Michała Wojtonika). "
            "2) Protestacja Niewiernych Eliasza Moskowicza obywatela kraśnickiego i Lei małżonków przeciw mieszczanom janowskim o pobicie w karczmie, obalenie na ziemię, obdarcie nakrycia z głowy Lei i wleczenie do sieni. "
            "3) Dekret w sprawie Niewiernego Dawida Rzeźnika przeciw Uczciwemu Janowi Ćwikowi o wołu za 18 zł (pozwany nie wiedział o wadzie w głowie, sąd nakazuje oddać 4 zł po jarmarku urzędowskim na wstępny tydzień)."
        ),
        "kwoty_i_podatki": "Wadium 50 grzywien; 18 zł (cena wołu) / zasądzone 4 zł zwrotu",
        "transkrypcja": (
            "230.\n"
            "Vadium zakładaią sami na siebie że inquantum by którykolwiek miał zadać któremukolwiek o też same pieniądze takowy powinien będzie dać grzywien drugie pięćdziesiąt per medium parti et Judicio dostać się maiących, gdyż tenże pomieniony Izrael Leybusiowicz solenną uczynił deprekacyą tym Panom Mieszczanom Janowskim którą się kontentowali y na ich Instancyą iest do Akt przyjęta na co obiedwie strony podpisani są y swemi rękami znaki krzyża św. położyli [podpis hebrajski] Jędrzej Piasecki Cechmistrz kunsztu szewskiego + Mikołaj Dryniowicz Cechmistrz kunsztu [tkackiego? sukienniczego?] + Wojciech Świrgał + Jakub Żyć + Michał Wojtonik +\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Niewierny Eliasz Moskowicz Obywatel Kraśnicki y Leia małżonka iego z wielkim żalem solennie protestowali się przeciw Mieszczanom Janowskim którzy zapomniawszy boiaźni Bożey bez dania okazyi popiwszy się protestantkę pięściami stłukli y o ziemię uderzyli włosów rzuciwszy z głowy przykrycie odarli y za łeb wywlekli do sieni y tam w sieni bili iako się podobało na co protestantka ma świadectwo.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sancti Valentini Confessoris Proxima Anno Dni 1745to\n"
            "W sprawie y Akcyi między Niewiernym Dawidem Rzeźnikiem Aktorem a Pozwanym Uczciwym Janem Ćwikiem oto ratione wołu którego przedał pozwany aktorowi za złotych ośmnaście któren to wół miał w głowie mózg zgniły y niepiękny co Aktor powiada że ten wół był warta zły [mniej?], pozwany zaś się wymawia że o tym defekcie niewiedział. Sąd między stronami sprawy wyrozumiawszy nakazuie unikaiąc obrazy Pana Boga ażeby oddał pozwany aktorowi nazad złotych cztery po jarmarku urzędowskim na wstępny tydzień.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sancti Valentini proxima Anno Dni 1745"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "471",
        "pagina": "pag. 230v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Katarzyna po Wawrzyńcu Kasiu [Łasiu?] (Uczciwa, z Urzędowa); Izydor Stasic (Uczciwy, mąż Katarzyny, z Urzędowa); "
            "Kazimierz Stolarski (Uczciwy, pozwany); Zofia Stolarska (nieboszczka, małżonka Kazimierza Stolarskiego); "
            "Jan Morel (Sławetny, protestant); Wojciech Żakowski (Uczciwy, obwiniony); "
            "Marcin Raraś [Kuraś?] (pracowity, ze wsi Wyżnicy, aktor); Jakub Gorączka (Niewierny, rzeźnik, pozwany)"
        ),
        "kategoria": "Sprawa sukcesyjna Katarzyny i Izydora Stasica vs Stolarski / Protestacja Morela vs Żakowski / Sprawa Rarasia vs Gorączka",
        "opis_sprawy": (
            "1) Sprawa Uczciwej Katarzyny (po zmarłym Wawrzyńcu Kasiu [Łasiu?]) i jej męża Izydora Stasica wyniesionych z Kraśnika do Urzędowa przeciw Uczciwemu Kazimierzowi Stolarskiemu o sukcesję po nieboszczce Zofii (krów i innych rzeczy nieruchomych); dylacja za trzy niedziele na okazanie dokumentów lub ugodę. "
            "2) Protestacja Sławetnego Jana Morela przeciw Uczciwemu Wojciechowi Żakowskiemu o wyzywanie publiczne na Rynku od złodzieja i chęć bicia. "
            "3) Początek sprawy pracowitego Marcina Rarasia [Kurasia?] ze wsi Wyżnicy przeciw Niewiernemu Jakubowi Gorączce rzeźnikowi o 40 zł za wołu sprzedanego na dworze."
        ),
        "kwoty_i_podatki": "40 zł (za wołu)",
        "transkrypcja": (
            "230v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Dominicam Sexagesimam Proxima Anno Dni 1745\n"
            "Przed tymże Urzędem Oboygim przysięgłym kraśnickim osobiście stanąwszy Uczciwa Katarzyna niegdy zmarłego Wawrzyńca Kasia [Łasia?] małżonka y Uczciwy Izydor Stasic tychże pomienionych osób tak nieboszczyka męża teyże Katarzyny tak y ociec Izydora Stasica z Kraśnika do Urzędowa wynieśli się y tam pomarli, ciż tedy upominaią sukcesyi po nieboszczce Zofii małżonce Uczciwego Kazimierza Stolarskiego iako to krów y innych rzeczy nieruchomych których rzeczy nieprodukowali przed sądem żadnym regestrem o co się upominaią y o też to pożycie nieboszczki Zofii. Pomieniony Kazimierz Stolarski niema żadney także gotowizny co spendował na pogrzeb y siłę może kosztować obiad dla ubogich ponieważ go iutro dopiero będzie sprawował. Więc tymże pomienionym obiema stronom Sąd daie dyllacyi aż od dnia dzisieyszego za niedziel trzy ażeby te strony w tychże niedzielach maią się przysposobić na wszystkie dokumenta iako na dowód także y odwód lub też między sobą przez przyjaciół dobrowolnie zgodzić się.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi in Vigilia Sancti Mathiae Proxima Anno Dni 1745\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Jan Morel ławnik solennie z wielkim żalem protestował się przeciw Uczciwemu Wojciechowi Żakowskiemu który zapomniawszy boiaźni Bożey y miłości bliźniego protestantowi powtórnie złodzieystwo zadał y woła ty złodzieiu raz publice na rynku a drugi raz na gospodzie y bić chciał na co protestant ma świadectwo o co iterum protestant protestuie się.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między pracowitym Marcinem Rarasem [Kurasem?] ze wsi Wyżnicy Aktorem sprawy a Pozwanym Niewiernym Jakubem Gorączką rzeźnikiem oto ratione złotych 40 za wołu którego Aktor pozwanemu przedał na dworze zło: 40 Aktor powiada..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "472",
        "pagina": "pag. 231",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Marcin Raraś [Kuraś?] (aktor); Jakub Gorączka (pozwany); Chromy Stary (wzm.); "
            "Herszko Baran (Niewierny, rzeźnik, aktor); Jan Cielej (Uczciwy, pozwany); "
            "Marcin Rataiec (pracowity, ze wsi Wyżnicy, aktor); Jakub Gorączka (Niewierny, rzeźnik, pozwany)"
        ),
        "kategoria": "Sprawa Rarasia vs Gorączka / Sprawa Herszka Barana vs Jan Cielej / Sprawa Ratajca vs Gorączka",
        "opis_sprawy": (
            "1) Dokończenie sprawy Marcina Rarasia przeciw Jakubowi Gorączce o 40 zł za wołu (pozwany twierdzi, że dał 12 zł na furę i po tynfowi i jest winien tylko 12 zł, a 3 zł 24 gr dał u Starego Chromego; dylacja do piątku na stawienie świadka i inkwizycję). "
            "2) Sprawa Niewiernego Herszka Barana rzeźnika przeciw Uczciwemu Janowi Cielejowi o 7 talarów bitych pożyczonych przed półtrzecia rokiem (według rejestrów żydowskich wydał przez ten czas mięsem na 76 zł 10 gr; dylacja do piątku dla przypomnienia z żoną). "
            "3) Dekret w sprawie pracowitego Marcina Ratajca ze wsi Wyżnicy przeciw Niewiernemu Jakubowi Gorączce rzeźnikowi o 40 zł za wołu (aktor przyznaje wzięcie 1 szóstaka bitego, pozwany twierdzi że dał 28 zł i został 12 zł; sąd nakazuje aktorowi przysiąc w rotę z jednym wiary godnym sąsiadem)."
        ),
        "kwoty_i_podatki": "40 zł (wół Rarasia: spór o 12 zł i 3 zł 24 gr); 7 talarów bitych = 76 zł 10 gr (mięsem); 40 zł (wół Ratajca: 28 zł vs 1 szóstak bity)",
        "transkrypcja": (
            "231.\n"
            "żem niewziął od pozwanego tylko szóstak bity w ten czas kiedym tego wołu zaprowadził. Pozwany zaś wymawia w oczy pozwanemu żem ci co fura dawał po dwa potroyne y po tynfowi z któr [którym] wydatkiem i żem ci iuż niewinien tylko złotych 12, na które pozwany ma mieć świadków że pozwanemu dał u Starego Chromego złotych trzy y groszy 24 których pozwany neguie. Więc Sąd daie dyllacyi do piątku blisko przyszłego aby pozwany tegoż świadka stawił iako przy nim dał Aktorowi po wysłuchaney Inkwizycyi Dekret w teyże sprawie nastąpi.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Herszkiem Baranem Rzeźnikiem Aktorem a Pozwanym Uczciwym Janem Cielejem oto ratione talerów bitych siedmiu które pożyczył pozwany aktorowi temu iest półtrzecia roku na które siedm talerów bitych Aktor żydowskim regestrzykiem produkował że wydał przez ten czas mięsem na złotych siedmdziesiąt sześć y groszy 10, z których czego pozwany neguie. Sąd między stronami sprawy wyrozumiawszy daie dyllacyi do Piątku przyszłego ażeby pozwany starszy [starzy?] z swoią małżonką y sam aby sobie przypominał co mógł wziąć od Aktora.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sancti Mathiae Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między pracowitym Marcinem Rataicem ze wsi Wyżnicy a Pozwanym Niewiernym Jakubem Gorączką Rzeźnikiem oto ratione złotych czterdziestu które Aktor pretenduie u Pozwanego za wołu na które złotych 40 Aktor powiada żem nie wziął tylko szóstak bity, pozwany zaś powiada żem mu iuż wydał zło: 28 y iuż mu niewinienem tylko zło: 12. Sąd między stronami sprawy wyrozumiawszy bliższym czyni do wykonania Juramentu Aktora przy swoiey pracy któremu Sąd nakazuie aby u piątek przyszły przysiągł samo wtór czyli z sąsiadem tylko innym człowiekiem byle był wiary godnym w tę rotę przysięgać że ia iako na zło: 40 nic a nic niewziął Aktor od Pozwanego tylko szóstak bity ieden. Pozwanemu zaś Sąd nakazuie ażeby miał gotowe pieniądze na co przysięgnie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "473",
        "pagina": "pag. 231v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jan Morel (Sławetny, aktor); Wojciech Żakowski (Uczciwy, pozwany); "
            "Leybuś Aizykiewicz (Niewierny, aktor); Paweł Biegan [Biegay?] (Uczciwy, pozwany); "
            "Stanisław Wilczyński (Uczciwy, młynarz bełżycki, poręczony) z małżonką"
        ),
        "kategoria": "Sprawa Morela vs Żakowski (dylacja) / Dekret Leybusia Aizykiewicza vs Biegan za dług Wilczyńskiego",
        "opis_sprawy": (
            "1) Dylacja do piątku przyszłego w sprawie Sławetnego Jana Morela przeciw Uczciwemu Wojciechowi Żakowskiemu o wołanie i zadawanie złodziejstwa na gospodzie i na ulicy (aby strony stawiły świadectwa). "
            "2) Dekret w sprawie Niewiernego Leybusia Aizykiewicza przeciw Uczciwemu Pawłowi Bieganowi [Biegayowi?] o 22 zł długu za Uczciwego Stanisława Wilczyńskiego młynarza bełżyckiego (którego żonę aresztowaną w Kraśniku pozwany wyręczył w 1743 r. — `Feria 4ta post Festum Visitationis BMV 1743`). Ponieważ pozwany dał już 10 zł, sąd nakazuje oddać brakujące 12 zł (po potrąceniu 22 zł, a aktor ma złożyć przysięgę, że to prawdziwy dług; potem Biegan ma wolne prawo regresu do Wilczyńskich)."
        ),
        "kwoty_i_podatki": "22 zł (dług Wilczyńskiego: 10 zł oddane, 12 zł zasądzone pod przysięgą)",
        "transkrypcja": (
            "231v\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Janem Morelem Aktorem a Pozwanym Uczciwym Wojciechem Żakowskim oto ratione wołania y zadawania złodzieystwa Aktorowi po dwa razy na gospodzie y na ulicy na co strony świadectwo maią, tak Aktor o zadaniu złodzieystwa iako y Pozwany o pobiciu. Sąd w tey sprawie daie dyllacyi do piątku przyszłego aby strony świadectwa swoie stawili pod tąż dyllacyą pozwany ma stanąć bez pozwu.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Leybusiem Aizykiewiczem Aktorem sprawy a Pozwanym Uczciwym Pawłem Bieganem [Biegayem?] oto ratione złotych 22 które sobie pretenduie Aktor u Uczciwego Stanisława Wilczyńskiego młynarza bełżyckiego za który dług przyiechawszy do Kraśnika małżonka pomienionego Stanisława Wilczyńskiego była od Aktora przyaresztowana z którego aresztu wyręczył ią Pozwany y zapisał się za nią sub Actu Feria 4ta post Festum Visitationis Beatissimae Mariae Virginis Proxima Anno Dni 1743 iako ten dług inquantum niebędzie temuż Leybusiowi od Wilczyńskich małżonków oddany powinien będzie Pozwany za nich zapłacić. A ponieważ przez tak długi czas pomienieni Wilczyńscy małżonkowie niechcą uspokoić w tymże długu, chociaż byli kilka razy przysyłani od Pozwanego a do tego y sama Wilczyńska w ten czas kiedy była zaaresztowana zapisała się iako mieli w krótkim czasie ziechać y rozsądzić z tymże Leybusiem o ten dług. Zaczym ponieważ iuż dał na ten dług Pozwany Aktorowi złotych 10 a o złotych 12 exekucyami dworskiemi bywa trapiony które bywaią zesłane na prośbę Aktorową więc Sąd nakazuie aby Aktorowi złotych 12 oddał a w tych zło: 22 aby kwit Sąd trzymał do tąd poko mu zło: 22 oddane nie będą. Jednak Sąd Aktorowi nakazuie ażeby przysiągł iako prawdziwie y za prawdziwy dług bierze te zło: 22. Wtenczas Wilczyńscy małżonkowie z Aktorem swego czasu wolne będą mieli prawo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "474",
        "pagina": "pag. 232",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jan Szubartowski (Uczciwy, młynarz podmłyński, instancyonujący); Bartłomiej Dziadkowski (Uczciwy, poręczyciel); Kazimierz Łysak (Uczciwy, poręczyciel); Adam Młynarczyk (czeladnik Jana Szubartowskiego, wyręczony z więzienia); "
            "Jan Morel (Sławetny, instancyonujący); Wojciech Czostkowicz (Uczciwy, 1mus Testis); Wojciech Żakowski (obwiniony); Franciszkowa Potokowiczowa (Sławetna, 2dus Testis); "
            "Krzysztof Grzymek (Uczciwy, instancyonujący); Wojciech Wilczyński (Sławetny, 1mus Testis); Tomasz Kępka (wzm.)"
        ),
        "kategoria": "Poręka za młynarczyka / Inkwizycja Morela vs Żakowski / Inkwizycja Grzymka o bójkę w Nowym Mieście",
        "opis_sprawy": (
            "1) Poręka Uczciwych Bartłomieja Dziadkowskiego i Kazimierza Łysaka na prośbę Jana Szubartowskiego młynarza podmłyńskiego za jego młynarczyka (wyręczonego z więzienia), aby stawił się na rozkaz urzędowy. "
            "2) Inkwizycja z instancji Sławetnego Jana Morela przeciw Wojciechowi Żakowskiemu: świadkowie Wojciech Czostkowicz i Franciszkowa Potokowiczowa zeznali o publicznym wyzywaniu Morela od jawnych złodziei („wróć mi chleb iak byś mi go ukradł”). "
            "3) Początek inkwizycji z instancji Uczciwego Krzysztofa Grzymka (1mus Testis Sławetny Wojciech Wilczyński) o wielkiej bójce w ostatni dzień zapustny w gospodzie w Nowym Mieście, gdzie Jan młynarz z czeladnikiem i z Tomaszem Kępką pobili się z Grzymkiem (dokończenie na #475)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "232.\n"
            "Na Instancyą Uczciwego Jana Szubartowskiego Młynarza Podmłyńskiego\n"
            "Przed Urzędem Oboygim stanąwszy Uczciwi Bartłomiej Dziadkowski y Kazimierz Łysak którzy na prośbę pomienionego Szubartowskiego wyręczyli z więzienia młynarczyka iego, którego iż rękomią zań deklarowali do sprawy stawić kiedy tego będzie potrzeba za rozkazem urzędnym bez pozwu dawania.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Quadragesimam Proxima Anno Dni 1745to\n"
            "Na Instancyą Sławetnego Jana Morela wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy\n"
            "1mus Testis Uczciwy Wojciech Czostkowicz tacto pectore recognovit iż wyszliśmy z Janem Morelem z gospody y spotkaliśmy się z Wojciechem Żakowskim y zaraz począł wołać na Jana Morela ty złodzieiu iawny co tych słów kilkadziesiąt razy było ty złodzieiu, iam się o to temu sprzeciwił y począłem się iemu o to upominać a on mnie uchwycił za szyię potym przyszła Sławetna Franciszkowa Potokowiczowa y nie dała mnie iemu bić, on mnie dalszy pokój począł y besztać zniewažać że się upominasz przy nim za iawnym złodzieiem.\n"
            "2dus Testis Sławetna Franciszkowa Potokowiczowa zeznała że ty złodzieiu wróć mi chleb iak byś mi go ukradł kiedy mi go niechcesz wrócić niech da mi to Bóg... niemal powtarzał przy których słowach bić go chciał tylko iakom mogłam broniłam za co mnie kłął y różnemi słowy znieważał alem ia tego nieuważała.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Krzysztofa Grzymka wysłuchana iest Inkwizycya\n"
            "1mus Testis Sławetny Wojciech Wilczyński tacto pectore recognovit iż siedzieliśmy w Dzień Poniedziałkowy ostatni zapustny na gospodzie w Nowym [Mieście] w tym przyszedł Jan młynarz y stanął u drzwi iam go postrzegłszy prosiłem go na piwo on przystąpiwszy do mnie y do innych, a Krzysztof Grzymek z tyłem siedział za izbą w tym obejrzawszy się Grzymek rzekł temi słowy za co wy iego prosicie tego durnia błamna [błazna?], y począł słowy besztać tegoż Jana młynarza, a młynarz mu nic niemówił do miast [natomiast] młynarczyk wziąwszy go za rękę młynarzu rzekł siądź nie pnąc mówić y siadł w tym siedząc znowu z kąd im poszło zarzucił młynarz konewkę z piwem y piwo się rozlało po stole y w tym się zerwali do siebie ale się nieuchwycili Grzymek z młynarzem tylko Tomasz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "475",
        "pagina": "pag. 232v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Tomasz Kępka (wzm.); Krzysztof Grzymek (Uczciwy, instancyonujący); Jan Szubartowski (młynarz podmłyński, obwiniony); Adam Czeladnik (młynarczyk); "
            "Antoni Tokarczyk (Uczciwy, 2dus Testis); Tomasz Młynarczyk (Uczciwy, 3tius Testis); Tomasz Piotrowczyk (wzm.); "
            "Katarzyna Troyczakowa (Uczciwa, 1mus Testis ex parte Melioris); Ewa Kozina (Uczciwa, 2dus Testis); Żyd Sława (gospodarz, wzm.); "
            "Mikołaj Grzymek (Sławetny, aktor w prawie brata swego Krzysztofa)"
        ),
        "kategoria": "Inkwizycja o bójce w gospodzie u Żyda Sławy / Początek dekretu Mikołaja Grzymka vs Jan Młynarz Podmłyński",
        "opis_sprawy": (
            "1) Dokończenie inkwizycji z instancji Krzysztofa Grzymka (świadkowie Antoni Tokarczyk i Tomasz Młynarczyk zeznali o uderzeniu kijami przez młynarza i czeladnika oraz odebraniu kija). "
            "2) Inkwizycja z drugiej strony (`Testimonium ex parte Melioris`): Katarzyna Troyczakowa i Ewa Kozina zeznały pod przysięgą, że w gospodzie u Żyda Sławy w niedzielę przed zapustami Krzysztof Grzymek wyzwał młynarza od świni i flejtucha, młynarz porwał garniec, a Tomasz Kępka pochwycił młynarza za czuprynę; potem młynarz z czeladnikiem Adamem przyszedł z kijem i uderzył ludzi. "
            "3) Początek dekretu w sprawie Sławetnego Mikołaja Grzymka (w prawie brata swego Krzysztofa Grzymka) przeciw Uczciwemu Janowi Młynarzowi Podmłyńskiemu z Adamem czeladnikiem o pobicie kijami na drodze publicznej."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "232v\n"
            "Kępka uchwycił młynarza za czuprynę w tym się tak wiele się poruszyli za czuprynę młynarza y czeladnika iego, młynarz wydarł się im z czeladnikiem swoim y uciekli z tey gospody do drugiey, po małej chwili przybiegłszy młynarz y z czeladnikiem z innemi parobczakami z kijmi do izby, zaraz młynarz kijem bił y pięściami ludzi porotował [poturbował] y dostało się to iest Krzysztofowi Grzymkowi, Tomaszowi Kępce, Tomaszowi młynarczykowi, Antoniemu Tokarczykowi y Franiowi [Stanisławowi?] Piotrowczykowi, po tym iakeśmy za ten kij uchwycili młynarzowi y wydarlismy go potym iuż cicho było. Wydzieraiąc siekierkę czeladnik młynarzów my wam kraśniczanie puścemy poko ze trzech niezabiiemy na które słowa swego czasu przysiądz gotowem.\n"
            "2dus Testis Uczciwy Antoni Tokarczyk de verbo ad verbum similia recognovit\n"
            "3tius Testis Uczciwy Tomasz Młynarczyk similia recognovit\n"
            "Testimonium ex parte Melioris\n"
            "1mus Testis Uczciwa Katarzyna Troyczakowa tacto pectore zeznała że w dzień niedzielny na tydzień przed zapusty będąc na gospodzie u Żyda Sławy samam słyszała na uszy swoie że mówił Krzysztof Grzymek na młynarza że ten świnia fleychuch [flejtuch] w naszey pracy siedzi y innych słów było tak wiele które mówił na młynarza ale młynarza przy tym niebyło tylko czeladnik iego.\n"
            "2dus Testis Uczciwa Ewa Kozina zeznała że przyszedł młynarz do izby na gospodę y stanął u drzwi zawołali go ludzie do stołu y częstowali go piwem w tym zaraz go Krzysztof Grzymek znieważać począł bezecnie flejtuchu w naszey pracy siedzisz, potym w tymże znieważaniu młynarz pochwycił garniec y chciał Grzymka uderzyć Tomasz Kępka przy skoczywszy pochwycił go za czuprynę y drudzy z nim potym natargawszy go za czuprynę po niedługim czasie przybiegł z kijem y z swoim czeladnikiem y uderzył tym kijem kilku ludzi w tym ten kij wydarli y znowu za czuprynę włożyli wypchnąwszy przed dom wyżgawszy [wytargawszy].\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Mikołaiem Grzymkiem Panem po ten czas w prawie brata swego Krzysztofa Grzymka brata iego Sławetnego o zadaniu kijmi stłuknionemi na drodze publiczney Uczciwy Jan Młynarz Podmłyński z Adamem Czeladnikiem..."
        ),
        "link_swa": LINK_SWA,
    },
]

data = part18 + records_part19
out_path = "/home/ubuntu/workspace/Gen/main_data_j31_part19.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(data)} rekordów (skany 1-{len(data)}).")
