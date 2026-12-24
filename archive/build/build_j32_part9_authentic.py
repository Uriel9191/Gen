import json

with open("/home/ubuntu/workspace/Gen/main_data_j32_part8.json", "r", encoding="utf-8") as f:
    part8_records = json.load(f)

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990281"

part9_records = [
    {
        "nr_skanu": "201",
        "pagina": "99v",
        "data_rok": "1747 (12 VII)",
        "osoby_i_podmioty": "Józef Szymkowski (Imć Ksiądz, Przeor Kanoników Regularnych Lateraneńskich Konwentu Kraśnickiego, protestant); Starsi Synagogi Kraśnickiej (obwinieni); Florian (wzm.); Krawiec (wzm.); Icek Jarosławski (Szkolny, wzm.); Tomasz Młynarczyk (Uczciwy, aktor); Józef Troyczak (Uczciwy, pozwany); Jakub Zyśko (nieboszczyk, wzm.); Bractwo Różańca Świętego (wzm.)",
        "kategoria": "Protestacja przeciw Starszym Synagogi / Spór o ćwierć po Jakubie Zyśko",
        "opis_sprawy": "Dokończenie protestacji Przeora ks. J. Szymkowskiego przeciw Starszym Synagogi Kraśnickiej o niewykonanie ugody w sprawie Floriana i Krawca (zatrzymanie posłańca w drodze do Zamościa przez Szkolnego Icka Jarosławskiego i ucieczka przed terminem); początek sprawy Tomasza Młynarczyka przeciw Józefowi Troyczakowi o ćwierć pola po nieboszczyku Jakubie Zyśko (nakaz wizji i taksy gruntu oraz nawozu).",
        "transkrypcja": """99v.
ckiemi Oblicznie stanąwszy IMć Xiądz Józef Szymkowski Przeor Kanonik R. L. Przeor Konwentu Kraśnickiego Solennie się przeciw Starozakonnym Starszym Synagogi Kraśnickiey protestował którym pomieniony Protestant wydał Pozew Autentyczny do Sądów Kommissarskich Państwa Zamoyskiego o nieuczynienie sprawiedliwości z Floriana y Krawca na Dzień Siódmy Miesiąca Lipca w Roku Teraźnieyszym 1747 iako tenże Pozew o tym wydany świadczy. Wybrawszy się tedy pomieniony Protestant w Dzień Środy który był Piąty Lipca aby w drogę do Zamościa na Termin naznaczony w Pozwie, dla Starszych Żydowskich nie mógł wyiechać którzy go pod pretekstem ugody po dwa kroć razy za Miasto wyieżdżającego drogę zastąpiwszy wracali. A nawet widząc się być zwiedzionym gdy pod wieczór wyiechał y nocował na Folwarku do Panien Zakonnych należącym y tam przed wschodem słońca przez Icka Jarosławskiego Szkolnego Posłańca Żydowskiego miał być przez niego na godzinę dziewiątą dnia tegoż Czwartkowego to iest Szóstego Lipca pod swoich pretensyjach zgodzony, na tegoż Assekuracyją który to na siebie wziął od Starszych Synagogi powrócił się, ale potym żukani żałował y Manifestował się w Sądzie naszym że to uczynili na Zwłokę Terminu ponieważ iakie słowa wyrzekli z Protestantem, Słów swych y Ugody zysćie nie chcieli Oco iterum atque iterum Protestant protestuie się y świadectwo ma iako przy tychże świadkach ugodę uczynili y z podróży wrócili.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Tomaszem Młynarczykiem Aktorem sprawy A Pozwanym Ucciwym Józefem Troyczakiem oto ratione Ćwierci Pola którą Nieboszczyk Jakub Zyśko Testamentem nakazał aby ią sprzedano y te pieniądze oddane były do Bractwa Różańca Świętego znowu w drugim Mieyscu w tymże Testamencie dołożył Nieboszczyk Jakub Zyśko aby ta z rąk potocznych nie wychodziła o którą to ćwierć Aktor iako Sukcessor po Żonie swey upomina się y chce oddać te Złotych Trzydzieści które dał Pozwany Bractwu. A ponieważ Pozwany tey ćwierci kilkoro staiek nawozem uprawił Zaczyn Sąd nakazuie Obiema Stronom aby wzięli na uwagę ludzi z Urzędu po dwóch każdy na swą stronę y z sąsiadów także po dwóch ci tedy tak Urzędnicy z czteroma sąsiadami maią uważyć ile ta ćwierć pusta warta y nawóz zmiarkować ile staiek nawożonych po tey uwadze maią na Piątek przyszły stanąć w który dzień finalny Dekret nastąpi.""",
        "kwoty_podatki": "30 zł (ćwierć Zyśkowska)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "202",
        "pagina": "100",
        "data_rok": "1747 (12–14 VII)",
        "osoby_i_podmioty": "Tomasz Młynarczyk (Uczciwy, aktor); Bartłomiej Łapka (Uczciwy, pozwany); Paweł Rymarczyk (nieboszczyk, wzm.); Grzegorz Pilaszkiewicz (Burmistrz, taksator); Antoni Tokarczyk (Ławnik, taksator); Marcin Zdyb (Uczciwy, taksator); Krzysztof Grzymek (Uczciwy, taksator/poszkodowany); Józef Troyczak (Uczciwy, wzm.); Pan Dąbrowski (wójt, wzm.); Antoni Troyczak (poszkodowany); Wojciech Potokowicz (Burmistrz Kraśnicki, taksator); Jan Szubartowski (Ławnik, taksator); Wawrzyniec Jos (wzm.); Szymon Rymarczyk (wzm.)",
        "kategoria": "Taksa ćwierci Zyśkowskiej / Wizja szkody / Sprawa o łąkę Skarżykowską (15 zł)",
        "opis_sprawy": "Dylacja w sprawie T. Młynarczyka przeciw B. Łapce o 15 zł po Pawle Rymarczyku; taksa ćwierci Zyśkowskiej na Piasku (50 zł grunt, 24 zł nawóz, 12 zł kopanina); wizja szkody w życie i tatarce K. Grzymka i A. Troyczaka; sprawa T. Młynarczyka przeciw B. Łapce o łąkę Skarżykowską i drugą łąkę (15 zł w trzech ratach).",
        "transkrypcja": """100.
Sub Eodem Actu.
W sprawie między Ucciwym Tomaszem Młynarczykiem y Ucciwym Bartłomiejem Łapką ratione Złotych piętnastu które miał Nieboszczyk Paweł Rymarczyk na łące którey używa pomieniony Bartłomiey Łapka, w tey sprawie daie Sąd dylacyją do piątku przyszłego aby Tomasz Młynarczyk pokazał dokumenta na dowód iako ta Łąka była zastawiona a Bartłomiey Łapka aby pokazał dokument na odwód pod któremi Terminami aby stawali na piątek bez pozwu Pozwani.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sanctae Margarithae Virginis et Martyris Proxima Anno Dni 1747.
Taxa Ćwierci Zyśkowskiey na Przedmieściu Piasku leżącey którą otaxowali niżej wyrażeni Złotych pięćdziesiąt. Na teyże Ćwierci Nawozu Czworo staiek ćwierćnich które stayka sędziował Ucciwy Józef Troyczak Złotych Dwadzieścia Cztery który to nawóz włożony na dwoie staiek tak roczny, tego rocznego nawozu dwoie staiek, Kopaniny staiek pięcio w teyże kopaninie tak Czwartoletnią trzey letnią y dwuletnią na tey uwadze y taxie byli Sławetni Mężowie Grzegorz Pilaszkiewicz Burmistrz, Antoni Tokarczyk Ławnik y Ucciwi Marcin Zdyb, Krzysztof Grzymek.
Sub Eodem Actu.
Wizya Szkody w życie ozimym y tatarce którey szkody uznali w życie w iednym mieyscu od tatarki snopów 30 tatarki sno: 2, item w drugim mieyscu w życie szkody sno: 15 którey szkodzie daie winę Pan Dąbrowski wóyt Przedmieszczanom Górskim Krzysztofowi Grzymkowi y Antoniemu Troyczakowi na tey uwadze byli Sławetni Mężowie Woyciech Potokowicz Bur: Kraś: Jan Szubartowski Ławnik.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Tomaszem Młynarczykiem Aktorem A Pozwanym Ucciwym Bartłomiejem Łapką oto ratione Łąki Skarżykowskiey na którey był długu Złotych Dwadzieścia także y na drugiey łące byto tylko którą otrzymał Wawrzyniec Jos y zgodził się z Szymonem Rymarczykiem za Złotych piętnaście. Aktor się żalił przed Sądem że się z Pozwanym zgodził przy iego Matce która zeznała że zgodzili iako miał móy Syn dawać mu corocznie to iest będzie sprzątał po Zło: trzy na co Aktor przystał którą łąkę Pozwany siekł przez lat dwa a według ugody za te dwa lata nie dał Pozwany Aktorowi y grosza Sąd między Stronami sprawy wyrozumiawszy...""",
        "kwoty_podatki": "50 zł (ćwierć) + 24 zł (nawóz) + 12 zł (kopanina); 15 zł / 20 zł (łąka)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "203",
        "pagina": "100v",
        "data_rok": "1747 (14 VII)",
        "osoby_i_podmioty": "Tomasz Młynarczyk (Uczciwy, aktor); Bartłomiej Łapka (Uczciwy, pozwany); Józef Troyczak (Uczciwy, pozwany); Jakub Zyśko (nieboszczyk, wzm.); Bractwo Matki Najświętszej Różańcowej w Kraśniku (wzm.); Imć Ksiądz Promotor (wzm.); Jan Przecławski (Uczciwy, instancyonujący); Mikołaj Okoń (Sławetny, Deputat Najwyższych Sądów Trybunału Zamoyskiego, pozwany)",
        "kategoria": "Wyrok o łąkę (3 raty po 5 zł) / Wyrok o ćwierć Zyśkowską (60 zł + 28 zł nawóz) / Kondemnata M. Okonia",
        "opis_sprawy": "Dokończenie wyroku T. Młynarczyka przeciw B. Łapce (15 zł w trzech ratach po 5 zł); wyrok T. Młynarczyka przeciw J. Troyczakowi o ćwierć Zyśkowską (sąd taksuje ćwierć na 60 zł i nawóz na 28 zł, nakazuje dopłatę 30 zł aktorowi ponad 30 zł dane Bractwu); kondemnata zaocznie na Deputacie T.Z. Mikołaju Okoniu z instancji Jana Przecławskiego (7 grzywien i tydzień wieży).",
        "transkrypcja": """100v.
nakazuie Pozwanemu ażeby Złotych piętnaście Aktorowi na trzy raty po złotych pięć oddawał, pierwsza rata w Niedziele Nawiedzenia Nayświętszey Panny Maryi, druga rata na Święty Franciszek, trzecia rata na Świętych Trzech Królów które raty ma punktualnie wypłacać bez żadnego kosztu gdyż ten koszt powinien będzie nagradzać co wyda Aktor.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Tomaszem Młynarczykiem Aktorem A Pozwanym Ucciwym Józefem Troyczakiem oto ratione Ćwierci pola Zyśkowskiey którą Nieboszczyk Jakub Zyśko Testamentem odkazał aby ią sprzedano y te pieniądze aby oddane były do Bractwa Matki Nayświętszey Różańcowey w Kraśniku. O które pieniądze Bractwo nalegało z IMcią Xiędzem Promotorem więc będący przyległym Pozwany dał Bractwu na tę ćwierć Złotych Trzydzieści z których odebrania kwitowali. Do tey zaś ćwierci będący naybliższym Sukcessorem Aktor po Żonie swey którey był Nieboszczyk Jakub Zyśko Wuiem rodzonym do tego w tymże Testamencie dołożył ażeby ta ćwierć z rąk krewnych nie wychodziła ponieważ pomieniony Aktor do tych czas o tę ćwierć nie upominał się co był powinien odezwać się y przestrzedz Pozwanego lubo dać mu su: Złotych Trzydzieści ażeby iey nienawoził z tym się deklaruie że ci te Złotych 30 będą oddane. Na którą ćwierć Sąd dla lepszey informacyi deputował Sławetnych dwóch Mężów y Sąsiadów wiadomych na Otaxowanie y uwagę nawozu którą otaxowano Zło: 50 a nawóz otaxowano Zło: 24. Sąd między Stronami sprawy wyrozumiawszy uważaiąc położenie mieysca tey ćwierci lubo bez tejże iednak ią Sąd otaxował Złotych 60 nawóz zaś Zło: 28. A lubo by był bliższym Aktor do tey ćwierci według testamentu aby nie wychodziła z rąk krewnych ale uważaiąc Sąd na to że nie opowiedział Pozwanego aby był nie nawoził Zaczyn nakazuie ażeby Pozwany oddał Aktorowi Złotych 30 a tey ćwierci ażeby iuż wiecznemi czasy trzymał.
Sub Eodem Actu.
Dla Instancyi Ucciwego Jana Przecławskiego będąc Pozwanym dwiema Pozwami pisanemi Sławetnego Mikołaja Okonia Deputata Naywyższych Sądów T. Z. za któremi Pozwami nie stanął więc za nieposłuszeństwo Prawu decernitur Contumax in Cuius Contumationem decernitur poena Septem Marcarum per medium parti et Judicio y wieży siedzenia tydzień.""",
        "kwoty_podatki": "15 zł (3x5 zł); 60 zł (ćwierć) + 28 zł (nawóz) -> 30 zł dopłaty; 7 grzywien (poena)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "204",
        "pagina": "101",
        "data_rok": "1747 (14–17 VII)",
        "osoby_i_podmioty": "Tomasz Młynarczyk (Uczciwy, zbywca); Ewa Młynarczykowa de gente Rymarzówna (żona Tomasza, zbywczyni); Józef Troyczak (Uczciwy, nabywca); Agnieszka Troyczakowa (żona Józefa, nabywczyni); Jakub Zyśko (nieboszczyk, wzm.); Bractwo Różańca Świętego (wzm.); Antoni Terykowski (Sławetny, Burmistrz Kraśnicki, urzędnik); Antoni Tokarczyk (Ławnik); Michał Grymuza (Ławnik); Andrzej Sadowski (Pisarz Miejski); Jędrzej Surowiak (Opatrzny, Sługa Miejski); Jan Przecławski (Uczciwy, instancyonujący); Mikołaj Okoń (Sławetny, Deputat Najwyższych Sądów Trybunału Zamoyskiego, obwiniony)",
        "kategoria": "Kwitacja i intromisja do ćwierci Zyśkowskiej (70 zł) / Deputacja do Sobieszczan (J. Przecławski)",
        "opis_sprawy": "Kwitacja T. Młynarczyka i jego żony Ewy de gente Rymarzówny dla J. Troyczaka na 30 zł (podpisy znakami krzyża '+'); intromisja do ćwierci Zyśkowskiej sprzedanej Józefowi i Agnieszce Troyczakom za łączną sumę 70 zł (wobec burmistrza A. Terykowskiego, ławników A. Tokarczyka i M. Grymuzy, pisarza A. Sadowskiego i sługi miejskiego J. Surowiaka); instancja Jana Przecławskiego o delegowanie dwóch mężów do Sobieszczan w sprawie pomówienia o kradzież 2 czerwonych złotych przez M. Okonia.",
        "transkrypcja": """101.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sanctae Margarithae Virginis et Martyris Proxima Anno Dni 1747.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Tomasz Młynarczyk y z Ewą Małżonką swoią de gente Rymarzówny Oboie zeznali y słowy wyraźliwemi wyznali iż nam stało się zadosyć według Dekretu Sub Actu Wyżey wyrażonym Anni praesentis od Ucciwego Józefa Troyczaka Przedmieszczanina Kraśnickiego z Ćwierci Zyśkowskiey od Nieboszczyka Jakuba Zyśka w Testamencie przekazaney do Bractwa Różańca Świętego Kraśnickiego za którą ćwierć dał był pomieniony Józef Troyczak Złotych Trzydzieści Bractwu, do tychże Złotych Trzydziestu według Dekretu odebraliśmy Złotych Trzydzieści z których kwitujemy wiecznemi czasy pomienionego Józefa Troyczaka y Sukcessorów Jego y do Wolney Intromissyi przypuszczamy. Na co iako pisać nieumiejętni swemi rękami Znaki Krzyża Świętego położyliśmy Tomasz Młynarczyk + Ewa Młynarczykowa + A inquantum by zaś kto na potym odzywał się z krewnych żony moiey to my pomienieni Młynarczykowie Małżonkowie powinni będziemy pomienionego Józefa Troyczaka zastąpić w Prawie y Ich oświadczać od wszelakich Impertyi osób pobliższych y odległych.
Sub Eodem Actu.
Intromissya do Wyżey pomienioney Ćwierci Zyśkowskiey którą przedali Ucciwy Tomasz Młynarczyk y Ewa de gente Rymarzówna Ucciwemu Józefowi Troyczakowi y Agnieszce Małżonce iego y ich Sukcessorom czasy wiecznemi za summę y z tym co dali do Bractwa Różańca Świętego Złotych Siedmdziesiąt na którey Intromissyi byli Sławetni Mężowie Antoni Terykowski Burmistrz, Antoni Tokarczyk, Michał Grymuza Ławnicy, Andrzej Sadowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Jędrzeja Surowiaka Sługę Mieyskiego pod Zieloną rózgą oddali.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sanctae Mariae Magdalenae Proxima Anno Dni 1747.
Na Instancyją Ucciwego Jana Przecławskiego któremu y małżonce iego alonest Sławetny Mikołay Okoń Deputat Naywyższych Sądów Trybunału Zamoyskiego zadał iż czerwone Złote Szlachcie Sobieszczańskiey pokradli. Więc tenże pomieniony Jan Przecławski z Małżonką swoią nieczuiąc się być uczynkami do tego...""",
        "kwoty_podatki": "30 zł (kwitacja); 70 zł (łączna cena ćwierci); 2 czerwone złote (rzekoma kradzież)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "205",
        "pagina": "101v",
        "data_rok": "1747 (17 VII)",
        "osoby_i_podmioty": "Jan Przecławski (Uczciwy, oskarżony/skarżący); Maryanna Przecławska (żona Jana, oskarżona/skarżąca); Antoni Terykowski (Sławetny, Burmistrz Kraśnicki, deputowany); Andrzej Sadowski (Pisarz Miejski, deputowany); Szlachcic Sobieszczański (świadek, wzm.); Żydak ze Stróży (wzm.); Wojciech Tokarski (Pan, świadek, wzm.); Mikołaj Okoń (Sławetny, Deputat Najwyższych Sądów Trybunału Zamoyskiego, obwiniony)",
        "kategoria": "Relacja delegatów z Sobieszczan (oczyszczenie Przecławskich) / Skarga na M. Okonia",
        "opis_sprawy": "Relacja burmistrza A. Terykowskiego i pisarza A. Sadowskiego z wysłuchania szlachcica w Sobieszczanach: potwierdził kupno krowy na kiermaszu u Żydaka ze Stróży, litkup przed bramą u Przecławskich oraz oświadczył pod przysięgą idąc na odpust do Zakrzewia w Niedzielę Szkaplerzną z W. Tokarskim, że żadne 2 czerwone złote mu nie zginęły; początek skargi Jana i Maryanny Przecławskich przeciw Mikołajowi Okoniowi.",
        "transkrypcja": """101v.
od pomienionego Urzędu aby z niemi deputować z Urzędu dwóch Mężów do Sobieszczan na wysłuchanie od Szlachty Sobieszczańskiey który by się upominał o czerwone złote czyli zgubione czyli kradzione. Zaczyn Urząd na ich żądanie tychże pomienionych Przecławskich Małżonków deputował Sławetnych Antoniego Terykowskiego Bur: Kraś: y Andrzeja Sadowskiego Pisarza którzy tamże ziechawszy do Sobieszczan słyszeli od Szlachetnego... Miechowa Sobieszczańskiego takowe słowa zeznane żem ia na Rudnickim Jarmarku w Kraśniku kupił krowę u Żydaka ze Stróży a wtenczas kiedym ią kupił tom niewiedział iak się ten człowiek zwał tylko żem z tym chłopcem pił litkup na stole przed bramą na targowisku gdyż ci Przecławscy Żydowskim trunkiem na ten czas szynkowali to oni widzieli iak się ten chłop zwał. Zatym tę krowę przywiedszy do domu ani iesc nie chciała gdyż była warchliwa y ślepa nie mniey było do nieba ni do ziemie żem z sobą niewiedziałem co czynić a do tego obawiałem się ażeby ci Przecławscy iakiey namowy z tym chłopcem nie mieli założyłem że mi zginęło dwa czerwone złote, ale to zeznaję przed Bogiem naprzód y przed Waszeciami że mi nic nie zginęło lubom miał czerwone złote ale m niemiał żadney szkody. Które słowa nieraz powtarzał iako mi nie zginęły żadne czerwone złote przy trzech Szlachty na drodze którzy z pomienionym Panem Woyciechem Tokarskim szli na Odpust do Zakrzewia w Dniu Niedzielnym Matki Nayświętszey Szkaplerzney y te słowa mówił że iako idę do świętey spowiedzi tak prawdziwie powiadam żem tylko założył ale mi nie zginęły żadne czerwone złote.
Sub Eodem Actu.
W Skardze wniesioney przed Sąd Oboyny przysięgły Kraśnicki Ucciwy Jan Przecławski y Maryanna Małżonka iego o zadanie Złodzieystwa Czerwonych Złotych którym zadał to Złodzieystwo Sławetny Mikołay Okoń Deputat Naywyższych Sądów Trybunału Zamoyskiego. Ci tedy pomienieni Przecławscy Małżonkowie nieczuiąc się być do tego uczynku winnemi o swą niewinność przypozywali do Sądu dwiema pozwami pisanemi pomienionego Mikołaja Okonia za któremi pozwami nie stawał. Więc za nieposłuszeństwo Prawu został Contumax co y po trzeci raz przypowali trzecim pozwem za którym żeby miał stanąć ale z Miasta poszedł. Sąd tedy widząc uporczywym a do tego że nie... nie udawszy się na pomienionych Przecławskich niemaiąc respektu na...""",
        "kwoty_podatki": "2 czerwone złote",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "206",
        "pagina": "102",
        "data_rok": "1747 (17–27 VII)",
        "osoby_i_podmioty": "Jan Przecławski (Uczciwy, oczyszczony); Maryanna Przecławska (żona Jana, oczyszczona); Mikołaj Okoń (Sławetny, Deputat T.Z., obwiniony); Cechmistrzowie i Cech Szewski (wzm.); Wojciech Wilczyński (Sławetny, mąż Anny); Anna Wilczyńska (żona Wojciecha); Ewa Tokarzówna (Panna, sierota); Jan Cielej (Uczciwy, przyjaciel); Maciej Łapka (Uczciwy, przyjaciel); Jakub Bielecki (Uczciwy, przyjaciel); Wojciech Michor [Michorek] (Uczciwy, przyjaciel); Jan Kępa (wzm.); Bartłomiej Kłopocik (młodzian, obdukowany); Russakowa Wdowa (Uczciwa, obwiniona)",
        "kategoria": "Oczyszczenie Przecławskich (wadium 20 grzywien) / Kompromis o ćwierć Tokarzowską / Obdukcja B. Kłopocika",
        "opis_sprawy": "Dokończenie dekretu oczyszczającego Jana i Maryannę Przecławskich przed całym cechem szewskim (20 grzywien wadium na ołtarz św. Anny na wosk i stronie, 2 tygodnie wieży na wypadek powtórzenia zarzutu); kompromis między Wojciechem i Anną Wilczyńskimi a sierotą Ewą Tokarzówną o ćwierć Tokarzowską na Piasku (podział pobudynków i kwater, spłata 6 zł zamiast 12 zł 14 gr); obdukcja Bartłomieja Kłopocika pobitego kijem przez Russakową Wdowę.",
        "transkrypcja": """102.
krew swoią na Zięcia y Córkę swoię ponieważ iedno nie tylko po gospodach ale y w Cechu poczynił złodzieiami. Na których to instancyją zasiadszy cała Sessyja tak Sławetnych Panów Urzędnych iako też y Panów Cechmistrzów tudzież y wszyscy Bracia Cechu Szewskiego przy którym zgromadzeniu Sąd pomienionych Przecławskich widzących być niewinnych od tego zadania oczyszcza, zakładaiąc na takowego Grzywien Dwadzieścia per medium tych grzywien do Ołtarza na Wosk Anny Świętey y Stronie drugą połowę który by się na potym ważył to zadanie Złodzieystwa wymawiać pomienionym Przecławskim Małżonkom y więzienia za kłódką Niedziel dwie siedzieć.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta in Crastino post Festum Sanctae Annae Proxima Anno Dni 1747.
Między Sławetnym Woyciechem Wilczyńskim y Anną Małżonką iego z iedney y Ewą Tokarzówną z drugiey strony Ucciwi Jan Cielej, Maciey Łapka, Jakub Bielecki y Woyciech Michor będący proszeni od wyżey pomienionych Wilczyńskich Małżonków y Ewy Tokarzówny Panny za przyjaciół ratione Ćwierci Pola Tokarzowskiey na Przedmieściu Piasku y pobudynków na niey stoiących. Ciż to tedy pomienieni przyjaciele naprzód przesłuchawszy kontrowersyi z obuch stron y wyrachowawszy dobrze pomienionych Wilczyńskich Małżonków tak z odebranych pieniędzy za ćwierć Smokowską iako też wyexpensowanych pieniędzy na różne tako Janowi Kępie iako też na oddanie skotu w którey expensie pokazało się że więcey wydali Wilczyńscy nad perceptę Złotych Dwanaście y groszy 14. Uważaiąc ci przyjaciele na Ewę Tokarzównę że się może iey trafić przyjaciel kiedy swe obejście będzie miała a do tego że iest na młodszey. Więc ciż przyjaciele przysądzili iey te pobudynki które są pod dziś dzień na tey ćwierci y kwaterę pola, a drugą kwaterę Wilczyńskim Małżonkom, a że zaś dochodzi do wyexpensowanych Zło: 12 y gro: 14 które by potrzeba oddać Wilczyńskim Małżonkom, ale uważaiąc na sieroctwo tey Ewy Tokarzówny y do tego Wilczyńskim Małżonkom aby na tę expensę sumieniem poprawili Zaczyn unikając Obrazy Pana Boga ci pomienieni przyjaciele odcinaią Wilczyńskim Złotych sześć y gro: 14, a sześć Złotych nakazuią aby pomieniona Ewa Tokarzówna z tych pobudynków y z kwatery pola oddała Wilczyńskim. Którą Ugodę Strony obiedwie kontentowały się.
Sub Eodem Actu.
Obdukcyja Bartłomieja Kłopocika Młodziana który pokazał oko lewe dużo w koło spuchłe sine y krwią zaszłe któremu uderzeniu kijem daie winę Ucciwey Russakowey Wdowie która go uderzyła bez dania żadney okazyi ani słowem urażenia.""",
        "kwoty_podatki": "20 grzywien (wadium); 12 zł 14 gr -> 6 zł (odcięto 6 zł 14 gr)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "207",
        "pagina": "102v",
        "data_rok": "1747 (2–9 VIII)",
        "osoby_i_podmioty": "Kazimierz Dąbski (Szlachetnie Urodzony Imć Pan, manifestant); Franciszek Potokowicz (Sławetny, obwiniony z małżonką); Michał Cichoński (Pan, pocztowy Imć Pana Dąbskiego, manifestant); Pan Strzygowski (aktor); Pan Załęski (Imć Pan, świadek, wzm.); Stanisław Kilianek (Uczciwy, pozwany z małżonką)",
        "kategoria": "Manifestacje K. Dąbskiego i M. Cichońskiego przeciw F. Potokowiczowi / Sprawa o pas i chustkę (14 szóstaków)",
        "opis_sprawy": "Manifestacja Szlachetnie Urodzonego Kazimierza Dąbskiego przeciw Franciszkowi Potokowiczowi i jego żonie o ciągłe lżenie mimo skryptu z 11 V 1747; manifestacja pocztowego Michała Cichońskiego przeciw Franciszkowi Potokowiczowi o zniewagę na ulicy przy P. Strzygowskim i P. Załęskim; sprawa Pana Strzygowskiego przeciw Stanisławowi Kiliankowi o zginienie pasa i chustki oraz zniesławienie żony (nakaz zapłaty 2 tynfów i szóstaka bitego oraz więzienie).",
        "transkrypcja": """102v.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Festum Transfigurationis Domini Proxima Anno Dni 1747.
Przed tymże Urzędem personaliter stanąwszy Szlachetnie Urodzony IMć Pan Kazimierz Dąbski Solennie Manifestował się przeciw Sławetnemu Franciszkowi Potokowiczowi który nie pamiętając na swóy skrypt pod datą 11 Miesiąca Maja w Roku Teraźnieyszym 1747 iako iest obwarowano pod Grzywnami ażeby się więcey nie ważył konfundować albo łaiąć tak On sam iako Małżonka iego, na to nic nie uważając iusz nie tylko raz ale iusz po kilka razy nie tylko Małżonkę iego ale y On sam Manifestanta różnemi słowami nieucciwemi skonfundowali które słowa przy Sądzie w Oczy będą wymówione Oco iterum atque iterum Manifestant manifestuie się.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta in Vigilia Sancti Laurentii Martyris Proxima Anno Dni 1747.
Przed tymże Urzędem Osobiście Pan Michał Cichoński Pocztowy IM Pana Dąbskiego Solennie Manifestował się przeciw Sławetnemu Franciszkowi Potokowiczowi Małżonce iego Manifestanta słowami nieucciwemi zbeształ mówiąc boday ziadłeś milion kroć sto tysięcy psie sobako bestyio otrąciłeś mi ćwierć gruszek które słowa publicznie na Ulicy na to Manifestant ma świadectwo Pana Strzygowskiego y IM Pana Załęskiego który na tę publikę nadszedł.
Sub Eodem Actu.
W sprawie y Akcyi między Panem Strzygowskim Aktorem sprawy A Pozwanym Ucciwym Stanisławem Kiliankiem y Małżonką iego oto ratione zpublikowania słowy nieucciwemi Małżonki Aktora y zginienia pasa y chustki które pas y chustkę przyszedłszy Aktor stoiący u Pozwanego położył na stole y ze stołu w nocy wzięto za który pas y chustkę pretenduie Aktor Czternaście Szóstaków bitych, Pozwany wymawia się że nie wiedział anim brał ani moia Żona na co Juramentem Pozwany chce poprawić. Sąd między Stronami sprawy wyrozumiawszy unikając Obrazy Pana Boga nakazuie Pozwanemu ażeby dał Aktorowi za Pas y Chustkę per medium to iest tynfów dwa y szóstak bity a za publikę Paney Małżonki Aktora ma iść na Więzienie z którego nie będzie dotąd wypuszczony...""",
        "kwoty_podatki": "14 szóstaków bitych -> 2 tynfy i 1 szóstak bity",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "208",
        "pagina": "103",
        "data_rok": "1747 (9–16 VIII)",
        "osoby_i_podmioty": "Pan Strzygowski (aktor); Stanisław Kilianek (pozwany); Łukasz Macal (Uczciwy, obwiniony); Marcin Mortek [Mrozek?] (Uczciwy, obdukowany); Jakub Gorayski (Niewierny, rzeźnik, kwitujący); Bartoszowa Decykowa Wdowa (Uczciwa, skwitowana); Maciej Łapka (Uczciwy, Wójt z Przedmieścia Piasku, obdukowany); Szymon Szankiewicz (Sławetny, Rezydent Kraśnicki, obwiniony); Jacek Kaczyński (pracowity ze wsi Stróży, zabity); Antoni Tariański [Dariański?] (Imć Pan, świadek); Antoni Jabłonkowski (Imć Pan, świadek)",
        "kategoria": "Obdukcje (M. Mortek, M. Łapka) / Kwitacja J. Gorayskiego / Zabójstwo Jacka Kaczyńskiego na jarmarku",
        "opis_sprawy": "Dokończenie wyroku Strzygowski vs Kilianek; obdukcja Marcina Mortka pogryzionego za brodę i podrapanego przez Łukasza Macala; kwitacja rzeźnika Jakuba Gorayskiego dla Bartoszowej Decykowej Wdowy na resztę 2 zł długu za Charaźniakowe (podpis hebrajski); obdukcja wójta Piasku Macieja Łapki pobitego na rynku w jarmark 15 VIII przez rezydenta Szymona Szankiewicza; opis tragicznego zabójstwa Jacka Kaczyńskiego ze Stróży podczas jarmarku 15 VIII (przy obecności A. Tariańskiego i A. Jabłonkowskiego).",
        "transkrypcja": """103.
póki nie odda Aktorowi albo się nie zaręczy rękomią na który czas odda a po wyjściu z więzienia aby przeprosił Aktora y Panią Małżonkę iego.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Laurentii Martyris Proxima Anno Dni 1747.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Łukasz Macal który bez dania okazyi Ucciwemu Marcinowi Mortkowi publicznie na podcieniu zębami uchwyciwszy za brodę do krwi brodę poprzeiadał iak z wierzchu tak ze spodu y drapów pazurami po szyi dziewięć uczynił za Uchem lewym drap ieden któro pokąsanie y podrapanie kędy zadawał widziało wiele Ludzi.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Festum Assumptionis in Coelum Gloriosissimae Mariae Virginis Proxima Anno Dni 1747.
Przed tymże Urzędem stanąwszy Niewierny Jakub Gorayski Rzeźnik któremu winna była Ucciwa Bartoszowa Decykowa Wdowa Dekretem przysądzonych za Charazniakowe długu winnego reszty Złotych dwa więc te Złotych dwa przy Sądzie odebrał y iuż wiecznemi czasy kwituie ze wszystkich pretensyi deklaruiąc że iuż ani ia ani moi Sukcessorowie upominać nie powinni gdyż mi się iuż stało zadosyć od teyże Bartoszowey Decykowey na co się podpisuie [podpis hebrajski].
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Maciey Łapka Wóyt z Przedmieścia Piasku prezentował razy trzciną pobite których razów było cztery na łopatkach y na plecach sinich y krwią zaszłych, dwa razy na długie śpiądzi a drugie dwa na pół piądzi, któremu pobiciu obduktant daie winę Sławetnemu Szymonowi Szankiewiczowi na ten czas Rezydentowi którego Obduktanta publicznie na rynku podczas Jarmarku w Dzień Wniebowzięcia Nayświętszey Matki pobił.
Sub Eodem Actu.
Casus nieszczęśliwy w Dzień Wtorkowy Dnia 15 Sierpnia w Roku Teraźnieyszym 1747 ze człowieka zabito podczas Jarmarku w Kraśniku iuż w twardy wieczór pracowitego Jacka Kaczyńskiego którego Urząd oglądał na którego ciele żadney rany na sobie niemiał tylko głowa y twarz sina była a nosem y gębą krew ciekła przy którey prezentacyi był w Mieście Kraśniku obłaz przy IM Panu Antonim Tariańskim y IM Panu Antonim Jabłonkowskim.""",
        "kwoty_podatki": "2 zł (kwitacja J. Gorayskiego)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "209",
        "pagina": "103v",
        "data_rok": "1747 (17 VIII)",
        "osoby_i_podmioty": "Szymon Marszałek (Sławetny, prezentujący, wzm.); Marcin Morel (Uczciwy, mieszczanin kraśnicki, skwitowany); Bractwo Różańca Świętego Kraśnickie (wzm.); Potokowiczowa (Pani, wzm.); Benedykt Strzałkowski (zmarły, wzm.); Maryanna Strzałkowska (zmarła, wzm.)",
        "kategoria": "Kwitacja z sumy brackiej (61 zł 10 gr) dla M. Morela",
        "opis_sprawy": "Kwitacja z 17 VIII 1747 r. (prezentowana z udziałem Sławetnego Szymona Marszałka) dla Uczciwego Marcina Morela na sumę 61 zł 10 gr spłaconą do Skarbony Bractwa Różańca Świętego z zapisu niegdyś Benedykta i Maryanny Strzałkowskich (karta z 12 II 1744 r.) na chałupie, stodole, chlewach i placu.",
        "transkrypcja": """103v.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Festum Assumptionis in Coelum Gloriosissimae Mariae Virginis Proxima Anno Dni 1747.
z Sław: Szy: Marszał: Prezen:
Niżey na podpisie wyrażony zeznaję tym skryptem moim żem odebrał y do Skarbony Brackiey niżej wyrażoney od Ucciwego Marcina Morela Mieszczanina Kraśnickiego Złotych sześćdziesiąt ieden y groszy dziesięć które były legowane do Bractwa Różańca Świętego Kraśnickiego od Paney Potokowiczowey a zapisane były przez niegdy zmarłych Benedykta y Maryanny Strzałkowskich Małżonków na swoich pobudynkach Chałupie y Stodole y Chlewach y Placu na którym te pobudynki stoią iako Karta opiewa Urzędnie dana Dnia 12 Lutego 1744 Roku gdyż od tychże Strzałkowskich summa zaciągniona była z którey Summy odebraney y rzetelnie wyliczoney kwituię Wiecznemi Czasy pomienionego Marcina Morela y Sukcessorów iego y na to własną moią ręką podpisuję się.""",
        "kwoty_podatki": "61 zł 10 gr (kwitacja bracka)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "210",
        "pagina": "105",
        "data_rok": "1747 (23–28 VIII)",
        "osoby_i_podmioty": "Jan Szubartowski (Sławetny, instygator/świadek); Adam Posoniak (Uczciwy, świadek); Pan Radliński (towarzysz, wzm.); Pryczyński (wzm.); Maryanna Przecławska de gente Okoniówna (Uczciwa, żona J. Przecławskiego, testatorka); Paweł Zychowski (nieboszczyk drugi mąż Maryanny, wzm.); Jan Przecławski (trzeci mąż Maryanny, zapisobiorca); Franciszka Zychowska (córka Maryanny i P. Zychowskiego, małoletnia); Stanisław Zychowski (syn Maryanny i P. Zychowskiego, małoletni)",
        "kategoria": "Inkwizycja J. Szubartowskiego (zeznanie A. Posoniaka) / Zapis dożywotni M. Przecławskiej",
        "opis_sprawy": "Inkwizycja na instancję J. Szubartowskiego: pierwszy świadek Adam Posoniak zeznaje o rozmowie w gospodzie między Szubartowskim a towarzyszem Panem Radlińskim; zapis dożywotni Uczciwej Maryanny de gente Okoniówny (wdowy po drugim mężu Pawle Zychowskim, obecnie żony Jana Przecławskiego) dla męża Jana na chałupie z ogródkiem (z zastrzeżeniem spadku po jego śmierci dla małoletnich dzieci Franciszki i Stanisława).",
        "transkrypcja": """105.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta in Vigilia Sancti Bartholomaei Apostoli Proxima Anno Domini 1747.
Na Instancyją Sławetnego Jana Szubartowskiego wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Ucciwy Adam Posoniak zeznał te słowa pod przysięgą Iż ia będąc na gospodzie z Janem Szubartowskim piwo pijąc w tym Pan Radliński Towarzysz przyszedł na gospodę Jan Szubartowski prosił go na piwo a On odpowiedział te słowa prosisz mnie na piwo a ia Zdrowie tracę y Konia mizeruię żem tu musiał ziechać z Pokopaczowa a Szubartowski odpowiedział iam WMPanu nic nie winien gdy żem ia po WMPana nie posyłał, potym rzekł Pan Radliński Boże mnie skarż y Matko Nayświętsza ieżeli ia miałem z twoią Żoną iaki zły uczynek albo y pomyślenie, a ieżeli nie wierzysz podź ze mną do Pana Wójta to choć mi nie należy tam przysięgać ale iednak śmiele przysięgnę. Co z Pryczyńskiego za nas nikt nie będzie chyba Bóg Jeden.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ipso Festo Sancti Augustini Episcopi Proxima Anno Dni 1747.
Przed tymże Urzędem y Aktami Ninieyszemi Wy. Z. Przysięgłemi Kraśnickiemi personaliter stanąwszy Ucciwa Maryanna de gente Okoniówna która iuż trzeciego Małżeństwa iest z pierwszym Mężem nie zostało potomstwa z drugim Mężem z nieboszczykiem Pawłem Zychowskim zostało dzieci dwoie Syn y Córka Małoletnich. Taż pomieniona Maryanna Okoniówna Małżonka teraźnieyszego Męża Jana Przecławskiego często w chorobę zapadaiąc tedy z czasu widząc będący zdrowa na ciele y umyśle nie przymuszona ani żadnym błędem uwiedziona iasnie świadomie dobrowolnie zeznała y wyraźliwemi słowy wyznała. Iż zapisuię swemu Małżonkowi Janowi Przecławskiemu póki żyw będzie Chałupę z Ogródkiem która Chałupa wielkiey reparacyi potrzebuie. Ta zaś Chałupa y z ogródkiem niech żyie w Bogu do tąd póki wola Pana Boga ale po śmierci iego aby się dostała Córce mey Franciszce y Synowi Stanisławowi którzy bliżsi czynię aby Bratu swemu spłaciła. Choway zaś Boże ażeby te dzieci miały pomrzeć wprzód niż pomieniony Mąż móy tedy ma trzymać iako swoią własną tę Chałupę y ogródek wiecznemi czasy lub iego dzieci inquantum by po mey śmierci ożenił się, do którey moi Bracia ani żadni krewni nie interessowali się do teyże Chałupy y Ogródka na co iako pisać nieumiejąca dla lepszey wagi kładę znak krzyża świętego Maryanna Przecławska +.""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "211",
        "pagina": "105v",
        "data_rok": "1747 (1–7 IX)",
        "osoby_i_podmioty": "Łukasz Macal (Uczciwy, aktor); Marcin Mortek [Mrozek?] (Uczciwy, pozwany); Icek Jarosławski (Niewierny, Starszy Kraśnicki, protestant); Mortha Izraelowicz (Niewierny, Arendarz Dzierzkowski, protestant); Leyzor Nawrotowicz (Niewierny, obywatel kraśnicki, obwiniony); Esterka Nawrotowa (matka Leyzora, obwiniona); Rabin Kraśnicki (wzm.)",
        "kategoria": "Dylacja (Macal vs Mortek) / Tumult żydowski u Rabina (I. Jarosławski i arendarz dzierzkowski vs Nawrotowicz)",
        "opis_sprawy": "Dylacja w sprawie Łukasza Macala przeciw Marcinowi Mortkowi o ukąszenie w brodę i podrapanie; protestacja Starszego Kraśnickiego Icka Jarosławskiego i arendarza dzierzkowskiego Mortha Izraelowicza przeciw Leyzorowi Nawrotowiczowi i jego matce Esterce Nawrotowej o znieważenie u Rabina podczas ściągania podatku od arendarzy wiejskich, wyzwiska, znieważenie żony protestanta oraz porwanie za czuprynę i rozdarcie kaftana.",
        "transkrypcja": """105v.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sancti Augustini Proxima Anno Dni 1747.
W sprawie y Akcyi między Ucciwym Łukaszem Macalem Aktorem A Pozwanym Ucciwym Marcinem Mortkiem oto ratione ukąszenia w brodę y podrapania po szyi pazurami Aktora. A ponieważ Strony zabieraią się na świadectwo Więc Sąd daie dylacyją do środy przyszłey ażeby na Termin wyżey wyrażony z świadkami stawał Pozwana zaś Strona ma stanąć bez Pozwu.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta ante Festum Nativitatis Beatissimae Mariae Virginis Proxima Anno Dni 1747.
Przed tymże Urzędem y Aktami Ninieyszemi Wy. Z. Przysięgłemi Kraśnickiemi personaliter stanąwszy Niewierni Icek Jarosławski Starszy Kraśnicki y Mortha Izraelowicz Arendarz Dzierzkowski Solennie protestowali się przeciw Niewiernemu Leyzorowi Nawrotowiczowi Obywatelowi Kraśnickiemu y Matce iego imieniem Esterce oto z tey racyi iż ziechawszy Arendarze ze wsiów na Święta swoie do Kraśnika po skończonych pierwszych świętach przypozwali Starsi Kraśniccy pomienionych Arendarzów do Rabina y sami do siebie aby im podatek należący oddawali. W tym Arendarz Dzierzkowski prosił się aby mu pofolgować dla czasu krótkiego, w tym odezwał się pomieniony Leyzor Nawrotowicz aby mu nie folgowali, Arendarz Dzierzkowski rzekł do niego te słowa móy kochany day mi pokóy co to do ciebie należy że nie iesteś Starszym dosyć cierpię od Starszych, a pomieniony Leyzor Nawrotowicz zaraz począł wołać na niego tyś pottawą piiaku mierniku co u mnie we młynie lepszy iako ty y besztal słowy różnemi których brzydko powiedzieć, tenże Arendarz prosił Rabina y Starszych aby sądził Leyzora za te słowa y Matka zaś tegoż była u Arendarza przy Rabinie y przypuściła że po szelągach parobków rozdłaził w Dzierzkowicach. Zasiadłszy Rabin z nami na sąd a pomieniona Esterka Nawrotowa matka iego pobiegła w dom pomienionego Protestanta, Małżonkę Protestanta znieważyła słowy nieucciwemi takowemi tyś złodziey parch co mi winien należny mi y innemi słowami które słyszało tak wiele Ludzi y Pachołków postawsszy iego po podatek skryptki do Leyzora zamiast oddania podatku wziął za czuprynę y kaftanik zdarł y stłukli na co świadectwo iest Oco iterum atque iterum protestant protestuie się.""",
        "kwoty_podatki": "podatek od arendarzy wiejskich",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "212",
        "pagina": "106",
        "data_rok": "1747 (11–13 IX)",
        "osoby_i_podmioty": "Jakub Rzadkowski (Uczciwy, protestant); Tomasz Kępa (Uczciwy, obwiniony); Jan Morel (Sławetny, Ławnik, taksator); Michał Grymuza (Sławetny, Ławnik, taksator); Bartłomiej Rzadkowski (Uczciwy, pozwany); Łukasz Krzeszowski (Uczciwy, poszkodowany); Antoni Dudkowicz (Uczciwy, protestant); Maciej Latoszowicz (Sławetny, obwiniony); Maciej Panek (Uczciwy z Urzędowa, świadek, wzm.); Ignacy Potokowicz (Uczciwy, obwiniony)",
        "kategoria": "Protestacja o pobicie (J. Rzadkowski) / Wizja tatarki / Protestacja cechowa A. Dudkowicza",
        "opis_sprawy": "Protestacja J. Rzadkowskiego przeciw T. Kępie o zadanie 3 razów do krwi i policzka; wizja szkody w tatarce bydłem górskim (pół korca tatarki od B. Rzadkowskiego dla Ł. Krzeszowskiego); protestacja A. Dudkowicza przeciw M. Latoszowiczowi o uderzenie brata w głowę w cechu (apelacja od sądu cechowego, 2 funty wosku) i przeciw Ignacemu Potokowiczowi o uderzenie dwa razy w gębę (wzm. Maciej Panek z Urzędowa).",
        "transkrypcja": """106.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Exaltationis Sanctae Crucis Proxima Anno Domini 1747.
Przed tymże Urzędem y Aktami Ninieyszemi Wy. Z. Przysięgłemi Kraśnickiemi personaliter stanąwszy Ucciwy Jakub Rzadkowski Solennie z Wielkim żalem protestował się przeciw Ucciwemu Tomaszowi Kępie który zapomniawszy boiaźni Bożey y miłości bliźniego protestantowi razów trzy do krwi przeciętych zadał y policzek uderzył aż się krew z nosa puściła o co iterum atque iterum protestant protestuie się.
Sub Eodem Actu.
Wizya Szkody w tatarce bydłem górskim popasioney którey szkody otaxowali Sławetni Mężowie Jan Morel Michał Grymuza Ławnicy y Ucciwy Bartłomiey Rzadkowski ażeby oddał pół korca tatarki Ucciwemu Łukaszowi Krzeszowskiemu któren ma tę tatarkę popasioną zebrać.
Sub Eodem Actu.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Antoni Dudkowicz Solennie protestował się przeciw Sławetnemu Maciejowi Latoszowiczowi który niewidziawszy na swoje oczy aby miał Protestant uderzyć czego brata iego w głowę o które uderzenie sądził się w Cechu z protestantem którego za to uderzenie pociągłem niewiadomie y niechcąc gdy się na kogo innego zamierzył a tego brata wzięło stojąc za nim w głowę więc bez żadnego okuliczenia ani zbytecznego uderzenia sąd cechowy w Cechu postawił ażeby dał wosku funtów dwa z wieloma kosztami które miałem aby wstać y deprekacyją aby uczynił, którym sądem protestant nie kontentował się ale appellował do Sądu Wójtowskiego, na co ia to żartuiąc z Sobkiem... niewiadomie trząsł w głowę ale nie w gniewie żadnym przy którym żartowaniu był także Ucciwy Maciej Panek z Urzędowa którego ma świadectwo sprowadzić do Kraśnika. Przy tymże protestowaniu się powtórnie protestuie się przeciw Ucciwemu Ignacemu Potokowiczowi że za to uderzenie skoczywszy do protestanta y dał mu dwa razy w gębę o którym protestant o to policzkowanie nie wadził się tyle się oświadczył.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Exaltationis Sanctae Crucis Proxima Anno Dni 1747.""",
        "kwoty_podatki": "pół korca tatarki; 2 funty wosku",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "213",
        "pagina": "106v",
        "data_rok": "1747 (13–27 IX)",
        "osoby_i_podmioty": "Janowa Ragunczyna [Bagunczyna?] (Uczciwa, protestantka); Joachim Wolik (syn Stanisława Wolika, obwiniony); Stanisław Wolik (ojciec Joachima, wzm.); Stasio Ragunczyn [Bagunczyn] (syn protestantki, obdukowany); Jan Skrzypek (pracowity ze wsi Rzeczycy, obdukowany/aktor); Józef Gęska (Uczciwy, obwiniony/pozwany); Szymon Marszałek (zacnie Sławetny, Wójt Kraśnicki, świadek); Szymon Szankiewicz (Sławetny, Rezydent Kraśnicki, świadek); Saul Wigdorowicz (Niewierny, wpłacający); Pan Grabkowski (Wielmożny Imć, odbiorca); Starsi Synagogi Kraśnickiej (wzm.); Berek Abramowicz (Niewierny, Starszy Synagogi, świadek); Icek Jarosławski (Niewierny, Starszy Synagogi, świadek); Andrzej Sadowski (Pisarz Miejski, świadek); Tomasz Łyżwa (świadek z Rzeczycy)",
        "kategoria": "Obdukcje (syn Ragunczyny, J. Skrzypek) / Wypłata 1528 zł i 29 cz. zł P. Grabkowskiemu / Sprawa o czarostwo i rusznicę",
        "opis_sprawy": "Protestacja Janowej Ragunczyny przeciw Joachimowi synowi Stanisława Wolika o pobicie przy kopach i wysmaganie biczem jej syna Stasia; obdukcja pracowitego Jana Skrzypka z Rzeczycy pobitego i pozbawionego rusznicy przez Józefa Gęskę; kwitacyjna wpłata przez Saula Wigdorowicza i Starszych Synagogi Kraśnickiej (B. Abramowicza, I. Jarosławskiego) W. Imć Panu Grabkowskiemu sumy 1528 zł i 29 czerwonych złotych w domu wójta Sz. Marszałka przy rezydencie Sz. Szankiewiczu i pisarzu A. Sadowskim; początek sprawy J. Skrzypka z J. Gęską o zarzut czarostwa (świadek T. Łyżwa).",
        "transkrypcja": """106v.
Przed tymże Urzędem personaliter stanąwszy Ucciwa Janowa Ragunczyna Solennie z Wielkim żalem protestowała się przeciw Joachimowi... synowi Ucciwego Stanisława Wolika który zapomniawszy boiaźni Bożey y miłości bliźniego protestantkę tejże potłukł po kopach y rękę ieden palec wyrwał od którego wyrwania ręka się iątrzy także Syna iey Stasia biczem pociął y ciało poprzecinał do krwi y krew zbroczoną prezentowała protestantka także y czapczynę biczem poprzecinaną o co iterum atque iterum protestantka protestowała się.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sancti Matthaei Apostoli Proxima Anno Domini 1747.
Obdukcyja pracowitego Jana Skrzypka ze Wsi Rzeczyce który pokazał raz na Jagodzie lewey do krwi bity, Jagoda sina y krwią zaszła od którego uderzenia Uchem krew szła na szczękę y na plecach ułystkuie mówiąc że mnie pochwyciwszy za ramiona uderzył mną o ziemię y ku ziemie bił rusznicą y kolanami któremu pobiciu daie winę Ucciwemu Józefowi Gęsce czemuż Obduktantowi pobiwszy go iego własną rusznicą y wziął.
Sub Eodem Actu.
Działo się w Domu Zacnie Sławetnego Szymona Marszałka Wóyta Kraśnickiego przy bytności iego y przy bytności Sławetnego Szymona Szankiewicza Rezydenta Kraśnickiego że oddał Niewierny Saul Wigdorowicz z rąk Starszych Synagogi Kraśnickiey Wielmożnemu IMCi Panu Grabkowskiemu ad rationem Czerwonych Złotych Dwadzieścia Ośm oraz Tysiąc pięćset Złotych których Czerwone Złote 29 przez ręce Starszych Synagogi Kraśnickiey są oddane Niewiernego Berka Abramowicza y Icka Jarosławskiego, przy tymże oddawaniu byłem praesens Andrzej Sadowski y swego czasu powinienem zeznać.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sancti Michaelis Archangeli Proxima Anno Dni 1747.
W sprawie y Akcyi między pracowitym Janem Skrzypkiem ze Wsi Rzeczyce Aktorem A Pozwanym Ucciwym Józefem Gęską oto ratione czarostwa które oznaymił przed Sądem Pozwany że widział kiedy czarował a w lesie iako to czarowanie widział Tomasz Łyżowka... na co się oświadczył Pozwany. W tey sprawie daie Sąd dylacyją do Piątku w drugim tygodniu przyszłym ażeby Pozwany do celu stawił Tomasza Łyżwę...""",
        "kwoty_podatki": "1528 zł i 29 czerwonych złotych (wypłata P. Grabkowskiemu)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "214",
        "pagina": "107",
        "data_rok": "1747 (27 IX – 9 X)",
        "osoby_i_podmioty": "Tomasz Łyżwa (pracowity ze wsi Rzeczycy, świadek); Józef Gęska (Uczciwy, pozwany/instygator); Jan Skrzypek (pracowity ze wsi Rzeczycy, aktor/wzm.); Antoni Latoszkowicz [Latoszowicz] (Uczciwy, aktor); Marcin Morel (Uczciwy, pozwany); Paweł Bieniek (Uczciwy, obdukowany/obwiniony); Bartłomiej Łapka (Uczciwy, obwiniony/obdukowany z małżonką)",
        "kategoria": "Zwrot rusznicy / Wyrok o wieprza (13 zł + 1 zł) / Wzajemne obdukcje Bieńka i Łapki / Inkwizycja o czarostwo",
        "opis_sprawy": "Nakaz zwrotu rusznicy J. Skrzypkowi przez J. Gęskę; wyrok A. Latoszkowicza przeciw M. Morelowi o wieprza, który uciekł z zamknięcia (13 zł ponad żyto i 1 zł kosztów); wzajemne obdukcje pobicia Pawła Bieńka oraz Bartłomieja Łapki z małżonką; początek inkwizycji na instancję Józefa Gęski: świadek Tomasz Łyżwa zeznaje o polowaniu na ptaki z Janem Skrzypkiem na polach podleskich.",
        "transkrypcja": """107.
wkę y iako też Pozwany nie stanie na wyżey wyrażony Termin bez Pozwu Sąd Pozwanemu nakazuie ażeby dnia dzisieyszego oddał Aktorowi rusznicę.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Antonim Latoszkowiczem Aktorem A Pozwanym Ucciwym Marcinem Morelem oto ratione wieprza który to Wieprzek z zamknięcia Aktorowi uszedł a Pozwany go nadybawszy na drodze ze sły uciekaiącego do swego domu zagnał o którego to Wieprzka Aktor upominał się Pozwanemu ale będąc podpiłym niechciał oddać, potym zrekobligowawszy chciał oddać a Aktor niechciał odebrać obawiaiąc się że u Pozwanego Samica zdechła teraz niedawno. Sąd między Stronami sprawy wyrozumiawszy nakazuie Pozwanemu ażeby oddał Aktorowi Zło: 13 po zaspokojeniu za żyto co dał tamtego za koszta zaś y lichwę aby dał Złoty ieden.
Sub Eodem Actu.
Obductio Ucciwego Pawła Bieńka który pokazał takowe razy na czole raz do krwi kijem przecięty, na paznogieć w skroni rany napuchłe y sine, na plecach raz sini między łopatkami sini y krwią zaszły długi na chromą piędź, na ręce lewey raz sini y krwią zaszły któremu pobiciu daie winę Ucciwemu Bartłomiejowi Łapce.
Sub Eodem Actu.
Obductio Ucciwego Bartłomieja Łapki y Małżonki iego napierw na uchu raz krwawy kijem uderzony od którego uderzenia ciało narożne rany wyrosły, ręce obiedwie nad łokciami do krwi po przebijane rany na paznogieć sine opuchłe y krwią zaszłe. Żona iego takowe razy pokazała na ramieniu ręce lewey blisko łokcia czyście na samym łokciu raz sini y krwią zaszły na długości chromą piędź szerokim odłon na prawey łopatce raz sini y krwią zaszły na piądzi długi szeroki na półtora członka któremu pobiciu daią winę Obduktanci Ucciwemu Pawłowi Bieńkowi.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sanctae Hedvigis Proxima Anno Dni 1747.
Na Instancyją Ucciwego Józefa Gęski wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis pracowity Tomasz Łyżwa ze Wsi Rzeczyce to zeznał Iż ia ku pewney potrzebie z Janem Skrzypkiem na ptaki z rusznicami za...""",
        "kwoty_podatki": "13 zł + 1 zł (wieprz M. Morela)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "215",
        "pagina": "107v",
        "data_rok": "1747 (9–11 X)",
        "osoby_i_podmioty": "Tomasz Łyżwa (świadek z Rzeczycy); Józef Gęska (Uczciwy, instygator); Jan Skrzypek (pracowity z Rzeczycy, wzm.); Berek Abramowicz (Niewierny, Starszy Synagogi Kraśnickiej, zeznający); Icek Jarosławski (Niewierny, Starszy Synagogi Kraśnickiej, zeznający); Rabin Kraśnicki (wzm.); Icek Oszyiowicz (Niewierny, nabywca); Leybuś Ayzykowicz (Niewierny, zbywca); Mosiek Rzeźnik (Niewierny, instygator); Agnieszka Kaskówna (świadek); Stanisław Zdyb (odbiorca skór, wzm.)",
        "kategoria": "Inkwizycja o czarowanie przy strzelaniu / Wykup domostwa (500 zł) / Inkwizycja Mośka Rzeźnika",
        "opis_sprawy": "Dokończenie zeznań Tomasza Łyżwy o tym, jak Jan Skrzypek przy strzelaniu do celu w chojce kreślił palcem i szeptał, mówiąc 'niechaj tu kto chce strzela to mi nic zrobią'; zeznanie Starszych Synagogi Kraśnickiej Berka Abramowicza i Icka Jarosławskiego wg Rabina Kraśnickiego o kupnie domostwa przez Icka Oszyiowicza od Leybusia Ayzykowicza za 500 zł (plus 60–70 zł do rozrachunku); początek inkwizycji na instancję Mośka Rzeźnika (zeznanie służącej Agnieszki Kaskówny o zrzuceniu skór Stanisławowi Zdybiowi).",
        "transkrypcja": """107v.
szliśmy na pola Podleskie tam żeśmy sobie ogień napaliwszy nocowali potym rano przyszedł do nas Józef Gęska y zmówiliśmy się strony rusznice aby mu Józef Gęska przedał iakąś onę rusznicę z sobą mieliśmy którą targował u niego potym Jan Skrzypek wziął rusznicę od Gęski y strzelił dwa razy do celu iakiego ale za żadnym razem nie trafił, potym wziął swoię rusznicę y strzelił do celu y trafił ze swoiey rusznice do celu, potym trafiwszy do celu po tey chwili rzekł te słowa do nas poczekaycie ieszcze wam tu ieden sposób pokażę y poszedł do tey Choyki na którey był cel y przykląknąwszy palcem kryślił po celu tego nie słyszał czyli co mówił albo szeptał gdyż my opodal stali o kilkadziesiąt kroków, ieśliby przyszedłszy do nas te słowa rzekł że niechaj tu kto chce strzela to mi nic zrobią.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia ante Festum Sanctae Hedvigis Proxima Anno Dni 1747.
Przed tymże Urzędem osobiście stanąwszy Niewierni Starsi Synagogi Kraśnickiey to iest Berek Abramowicz y Icek Jarosławski którzy zeznali według zeznania Rabinowego Kraśnickiego iako Niewierny Icek Oszyiowicz zapłacił Niewiernemu Leybusiowi Ayzykowiczowi summę wszystkę za domostwo u tegoż Leybusia Ayzykowicza kupione, lubo dał Icek Oszyiowicz Panu do ręki Rabina do zapłacenia reszty Złotych pięciuset według ugody między niemi, ale teraz wyżey pomienieni Starsi z Rabinem zeznali że iuż y ta reszta według tey karty iest wypłacona tylko do doskonałego porachunku miarkuiąc że się ieszcze może nałożyć Złotych albo sześćdziesiąt albo siedmdziesiąt na wszystko wypłacenie Domostwa.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sanctae Hedvigis Proxima Anno Dni 1747.
Na Instancyją Niewiernego Mośka Rzeźnika wysłuchana iest Inkwizycyja
1mus Testis Agnieszka Kaskówna zeznała że ia służąc u Mośka Rzeźnika y kazał mi Mosiek zrzucić skór trzy z góry iako wlazłam na górę y zrzuciłam skór trzy Stanisławowi Zdybiowi.
Sub Eodem Actu.""",
        "kwoty_podatki": "500 zł + 60–70 zł (domostwo I. Oszyiowicza)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "216",
        "pagina": "108",
        "data_rok": "1747 (11 X)",
        "osoby_i_podmioty": "Mosiek Rzeźnik (Niewierny, aktor); Stanisław Zdyb (Sławetny, pozwany); Błażej Jeprziak [Ieprziak?] (Uczciwy, aktor); Łukasz Pełka (Uczciwy, pozwany); Kazimierz Tokarski (Uczciwy, zeznający); Marta Tokarska (nieboszczka żona Kazimierza, wzm.); Mortek Abramowicz (Niewierny, arendarz, wierzyciel, wzm.); Żydówka (wzm.)",
        "kategoria": "Wyrok o 4 skóry (Mosiek vs S. Zdyb) / Sprawa o zabitego wieprza / Długi po Marcie Tokarskiej",
        "opis_sprawy": "Wyrok w sprawie Mośka Rzeźnika przeciw Sławetnemu Stanisławowi Zdybiowi o 4 skóry (wzajemne rozliczenia, nakaz przysięgi pozwanego i zapłaty 2 zł 15 gr za wyprawę skór); wyrok w sprawie Błażeja Jeprziaka przeciw Łukaszowi Pełce o zabicie wieprza (nakaz przysięgi pozwanego z dwoma sąsiadami); zeznanie Kazimierza Tokarskiego o spłaconych długach po zmarłej żonie Marcie (m.in. 28 zł arendarzowi Mortkowi Abramowiczowi, 8 zł + 3 zł 15 gr prowizji za fantę, 2 bite szóstaki Żydówce).",
        "transkrypcja": """108.
W sprawie y Akcyi między Niewiernym Mośkiem Rzeźnikiem Aktorem A Pozwanym Sławetnym Stanisławem Zdybiem oto ratione skór czterech za które dał Pozwany Aktorowi Złotych pięć y gro: 10 a skór nie odbierał, Aktor zaś świadectwem dowodzi że mu kazał one cztery skóry z góry zrzucić a z świadectwa zaś pokazało się że tylko zrzuciła skór trzy Sąd tedy maiąc posądzenie że to mogły być trzecie skóry gdyż y Aktor y Pozwany powiadaią o czterech a świadectwo zeznało o trzech, za które skóry pozwany mniey cztery skóry wziął co dał do wyprawy Aktor Pozwanemu Aktor pretenduie u pozwanego co nabrał to między innemi rzeczami złotych dwa y groszy 15 y za te skóry co ich wziął pozwany Zło: ośm, Pozwany zaś swoich pretensyi ma do Aktora naprzód Zło: pięć y gro: 10 co wziął Aktor na skury item Zło: dwa y gro: 15 od naprawy kożucha item gro: 5 od wyprawy skórek, Aktorowych pretensyi Zło: 10 a pozwanego pretensyi Zło: ośm Sąd między stronami sprawy wyrozumiawszy nakazuie Pozwanemu ażeby przysiągł w piątek przyszły w tę rotę przysięgi iako tych 4 skór nie brał co dał był Zło: pięć y groszy dziesięć a po wykonanym Juramencie ma dać Pozwany Aktorowi Zło: 2 y gro: 15 te zaś skóry które ma u siebie pozwany ma się przy nich ostać y nie powinien ich iuż wydawać.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Błażejem Jeprziakiem Aktorem a Pozwanym Ucciwym Łukaszem Pełką oto ratione zabitego wieprza Aktorowego któren ma porozumienie że nie kto inny zabił tylko Pozwany a ponieważ świadectwa nie masz aby kto widział kto by go zabił Zaczyn Sąd nakazuie Pozwanemu ażeby się od tego zabił przysięgą w piątek przyszły iako wieprza ani nie zabił ani nie prosił go zabić z dwoma sąsiadami przeprowadziwszy pozwanego.
Sub Eodem Actu.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Kazimierz Tokarski żądał od pomienionego Urzędu ażeby miał spisane długi które płacił po nieboszczce Marcie Żonie swoiey. Naprzód Niewiernemu Mortkowi Abramowiczowi Arendarzowi za wymiar co nieboszczka Marta nazbierała Złotych Dwadzieścia Ośm. Item pomieniony dał Nieboszczce Marcie Żony iego fantę swoię którą fantę zastawiła w Złotych ośmiu prowizyi narosło Złotych trzy y groszy piętnaście te Zło: ośm y prowizyją oddał. Item Żydówce oddał za Martę Nieboszczkę dwa bite szóstaki.""",
        "kwoty_podatki": "5 zł 10 gr, 2 zł 15 gr, 8 zł (skóry); 28 zł + 8 zł + 3 zł 15 gr + 2 szóstaki bite (długi M. Tokarskiej)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "217",
        "pagina": "108v",
        "data_rok": "1747 (13–23 X)",
        "osoby_i_podmioty": "Szymon Jerszowski (Sławetny, aktor); Bartłomiej Zdyb (Uczciwy, pozwany); Chaimowa Wdowa (Niewierna, aktorka); Józef Koza (Uczciwy, pozwany); Wojciechowa Jazdzykowa Wdowa (Uczciwa, aktorka); Tomasz Rachoń (Uczciwy, pozwany); Żydówka (wzm.)",
        "kategoria": "Spólna tatarka / Dług w bóżnicy (5 zł 13 gr) / Spór o zgubioną siekierę",
        "opis_sprawy": "Wyrok w sprawie Sz. Jerszowskiego przeciw B. Zdybowi o równą młóckę i podział spólnej tatarki (42 snopy); wyrok Niewiernej Chaimowej Wdowy przeciw J. Kozie o 5 zł 13 gr długu (uznane 2 zł 10 gr od razu, sporne 3 zł 3 gr po przysiędze aktorki w Bóżnicy na Rodale); początek sprawy Wojciechowej Jazdzykowej Wdowy przeciw T. Rachoniowi o siekierę zgubioną przez synów (pozwany twierdzi, że kupił ją u Żydówki).",
        "transkrypcja": """108v.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Festum Sanctae Hedvigis Vet: Martyris Proxima Anno Dni 1747.
W sprawie y Akcyi między Sław: Szymonem Jerszowskim Aktorem A Pozwanym Ucciwym Bartłomiejem Zdybiem oto ratione spólney tatarki którey tatarki zgromadzili kopę iedną snopów 42 według powieści Pozwanego a że zaś żali się Aktor na Pozwanego że połowę tatarki zabrał co lepsze snopy a co zrosłe to zostawił na część Aktora. Sąd między Stronami sprawy wyrozumiawszy nakazuie ażeby Aktor tę tatarkę która została iest na polu ażeby ią zabrał y zawiózł do tey tatarki którą Pozwany na swoią część wziął potym ażeby tę tatarkę w kupie omłócili y ażeby się ziarnami y słomą podzielili ażeby dali pewnym młockom.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sancti Lucae Evangelistae Proxima Anno Dni 1747.
W sprawie y Akcyi między Niewierną Chaimową Wdową Aktorką A Pozwanym Ucciwym Józefem Kozą oto ratione długu Zło: pięciu groszy trzynaście których Pozwany nie przyznaie tylko Złotych dwa y gro: 10 a Zło: 3 y gro: 3 sprzeczka Sąd między Stronami sprawy wyrozumiawszy nakazuie aby pozwany te Zło: dwa przyznanych y gr: 10 oddał zaraz a na sprzecznych Zło: 3 gr: 3 aby Aktorka przysięgła we środę przyszłą po wykonaney przysiędze w Bóżnicy na Rodale ma pozwany Aktorce te Zło: 3 y gro: 3 oddać.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwą Woyciechowką Jazdzykową Wdową Aktorką A Pozwanym Ucciwym Tomaszem Rachoniem oto ratione Siekiery którą poznał Pozwany y powiada że ią synowie zgubili jadąc z pola z pługiem Aktorka zaś powiada że ią kupiła u Żydówki czego Żydówka w tem nie przyznaie aby kupiła tylko powiada że mogła kupić y czego nie pamiętam nie maiąc Sąd pewney wiadomości...""",
        "kwoty_podatki": "5 zł 13 gr (2 zł 10 gr + 3 zł 3 gr)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "218",
        "pagina": "109",
        "data_rok": "1747 (23 X – 6 XI)",
        "osoby_i_podmioty": "Wojciechowa Jazdzykowa Wdowa (Uczciwa, aktorka); Tomasz Rachoń (Uczciwy, pozwany); Lewkowa Wdowa (Niewierna, aktorka); Michał Posoniak (Uczciwy, pozwany); Maciej Latoszowicz (Sławetny, Ławnik, świadek); Maciej Fruga (Uczciwy, świadek); Mikołaj Okoń (Sławetny, Deputat T.Z., ugodzony); Jan Przecławski (Uczciwy, zięć M. Okonia, ugodzony); Maryanna Przecławska (żona Jana, córka M. Okonia, ugodzona)",
        "kategoria": "Przysięga o siekierę / Dług Lewkowej Wdowy (24 gr) / Ugoda M. Okonia z zięciem J. Przecławskim",
        "opis_sprawy": "Dokończenie nakazu przysięgi Wojciechowej Jazdzykowej Wdowy w sprawie siekiery; wyrok Niewiernej Lewkowej Wdowy przeciw Michałowi Posoniakowi o resztę długu 24 gr (apelacja pozwanego do Sądów Komisarskich Państwa Zamoyskiego); uroczysta ugoda (przy ławniku Macieju Latoszowiczu i Macieju Frudze) między Deputatem T.Z. Mikołajem Okoniem a jego zięciem Janem Przecławskim i córką Maryanną umarzająca sprawę o zadanie złodziejstwa z 17 VII pod wadium 10 grzywien i tygodnia wieży.",
        "transkrypcja": """109.
informacyi ani dowodu rozkazuie aby Aktorka we środę przyszłą przysięgła iako ią kupiła po wykonanym Juramencie Sąd nastąpi czyia będzie siekiera.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sanctorum Simonis et Judae Apostolorum Proxima Anno Dni 1747.
W sprawie y Akcyi między Niewierną Lewkową Wdową Aktorką A Pozwanym Ucciwym Michałem Posoniakiem oto ratione długu Zło: 24 gr za iednego któren to dług Aktorka powiada że nie wydała Pozwanemu, a Pozwany zaś powiada że na żadnego nie brał y z tego nie winien. Sąd między Stronami sprawy wyrozumiawszy zeznał z niemi Pozwanemu aby do siebie przybrał dwóch Ludzi z sąsiadów z któremi ma z tego długu odprzysiądz się iako nie winien ten zaś Jurament ma wykonać w Piątek przyszły a po wykonanym Juramencie wolny iuż będzie od zapisu od Aktorki tym Dekretem nie kontentował się Pozwany appellował do Sądów Kommissarskich Państwa Zamoyskiego.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sancti Martini 1747 Anno.
Przed tymże Urzędem personaliter stanąwszy Sławetny Maciey Latoszowicz Ławnik y Ucciwy Maciey Fruga będący proszonemi na ugodę między Sławetnym Mikołaiem Okoniem Deputatem T. Z. y Ucciwym Janem Przecławskim zięciem jego ratione Złodzieystwa zadania o które zadanie mieli Prawo Sub Actu Feria Secunda ante Festum Sanctae Mariae Magdalenae Anno Dni 1747. Tenże pomieniony Jan Przecławski z Maryanną Małżonką swoią wypuszczaią z tego Prawa iako Oyca swego y wszystkie koszta które mieli umarzaią y wszystkie pretensyje do siebie maiące. Jednak wyżey pomienieni którzy byli na ugodzie założyli Vadium na Sławetnego Mikołaia Okonia inquantum by kiedy miał ponowić to zadanie będzie powinien dać grzywien dziesięć per Medium Parti et Judicio y wieży tydzień siedzieć na co sam swą ręką własną znak krzyża Świętego położył Mikołay Okoń +.""",
        "kwoty_podatki": "24 gr (dług M. Posoniaka); 10 grzywien (wadium ugody)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "219",
        "pagina": "109v",
        "data_rok": "1747 (8 XI)",
        "osoby_i_podmioty": "Pan Cichoński (pocztowy, aktor); Wojciech Łukowski (Uczciwy, pozwany i żona jego); Imć Pan Kapitan (przełożony P. Cichońskiego, wzm.)",
        "kategoria": "Bójka na gospodzie (pocztowy Cichoński vs W. Łukowski)",
        "opis_sprawy": "Wyrok w sprawie pocztowego Pana Cichońskiego przeciw Uczciwemu Wojciechowi Łukowskiemu o pobicie na gospodzie (aktor targał go żartem za koniec czupryny, pijany pozwany go lżył, dostał policzek i z żoną dusił aktora za gardło; sąd skazuje Łukowskiego na 4 grzywny i więzienie oraz przeprosiny, zaś skargę na pocztowego odsyła do Imć Pana Kapitana).",
        "transkrypcja": """109v.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sancti Martini Episcopi Proxima Anno Dni 1747.
W sprawie y Akcyi między Panem Cichońskim Pocztowym Aktorem A Pozwanym Ucciwym Woyciechem Łukowskim oto ratione pobicia Aktora na gospodzie iako się z Inkwizycyi pokazało że Pozwanemu mówił aby na podskór poszedł robić a Pozwany kazał Aktorowi czapkę przed sobą zdjąć y kazał się prosić aby do roboty poszedł, Aktor zdjąwszy czapkę y kłaniał się przed nim, potym Aktor iako sam dobrowolnie zeznał że go wziął za koniec czupryny y pociągnął żartem o co się sprzeciwił Pozwany będący podpiłym y począł kpać Aktora o którą zniewagę także Aktor sprzeciwiwszy się dał policzek Pozwanemu y za tym policzkiem skoczywszy do Aktora y uchwycił za czuprynę y według powieści Aktora że y Żona Pozwanego za gardło dusiła. Sąd między Stronami sprawy wyrozumiawszy lubo według zeznania Aktorowego że sam przyznał że go po zwanego za koniec czupryny żartem targnął, które targnienie powinien był cierpliwie znieść y użalić się na niego przed Kommendą a sobie sprawiedliwości nie czynić y nie mścić się. Za co ma dać Grzywien cztery per medium parti et Judicio y w więzienie ma iść z którego nie wyjdzie póki nie uspokoi w Grzywnach iako Aktora tak y Sąd a po wyściu z więzienia ma przeprosić Aktora. A że zaś Aktor nie należy do Sądu Mieyskiego a był Motorem do tey zwadki y pobicia tak Pozwanego iako y swego gdyż widząc pijanego nie powinien był na gospodzie dawać okazyi zaczyn Pozwany ma się skarżyć na Aktora przed IMcią Panem Kapitanem.""",
        "kwoty_podatki": "4 grzywny (sądowi i stronie)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "220",
        "pagina": "110",
        "data_rok": "1747 (10 XI)",
        "osoby_i_podmioty": "Bartłomiej Błaszczyk (pracowity, gumienny ze Stróży, obdukowany); Wojciech Buś (Uczciwy, aktor); Szymon Jerszowski (Sławetny, pozwany)",
        "kategoria": "Obdukcja gumiennego ze Stróży (B. Błaszczyk) / Wyrok o najem wołów i areszt płótna",
        "opis_sprawy": "Obdukcja ciężko pobitego pracowitego Bartłomieja Błaszczyka gumiennego ze Stróży (zbity trzonem barbary w plecy, na łopatce i pod pachą razy sine i krwią zaszłe, targany za włosy i kopany nogami); wyrok w sprawie Wojciecha Busia przeciw Szymonowi Jerszowskiemu o najem pary wołów z pługiem i poganiaczem oraz samowolne zaaresztowanie płótna przez pozwanego (1 grzywna sądowi i dobrowolne więzienie za samowolny areszt, 6 gr dopłaty od aktora).",
        "transkrypcja": """110.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Festum Sancti Martini Episcopi Proxima Anno Dni 1747.
Przed tymże Urzędem Osobiscie stanąwszy pracowity Bartłomiey Błaszczyk Gumienny Stróżki takowe pokazał razy łopatka prawa wszystka iako ręka zbita na chromy piędź wzdłuż a na szerz na półczwarta członka zbita napuchła sinia y krwią zaszła, na boku prawym raz sini na wzdłuż trzy członki, wszerz na dwa członki, lewa łopatka od ramienia do pół boku wszystka sinia napuchła y krwią zaszła na lewey ręce blisko pachy raz na wzdłuż na trzy członki a wszerz na dwa członki, tenże Obduktant uskarża się na wnętrze od uderzenia trzonem barbary w plecy mówiąc żem był kilkanaście razy uderzony z czego są we mnie wnętrza otrzęste, które to pobicie Obduktant obszerniey będzie opowiadał gdyż y za włosy był targany y policzkowany y na ziemi nogami kopany.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Festum Sancti Stanislai Kostka Proxima Anno 1747.
W sprawie y Akcyi między Ucciwym Woyciechem Busiem Aktorem A Pozwanym Sławetnym Szymonem Jerszowskim oto ratione że dał Pozwany Aktorowi parę wołów z Pługiem y z poganiaczem na dzień a Aktor miał mu dać koni dwoie do bron a nie dał tylko iednego konia. Założenie dał konia drugiego maiąc u siebie płótno Pozwany Aktorowe y wydać nie chciał powiadając że mu za pozwoleniem Urzędowym przyarestował płótno, czego mu Urząd nie pozwalał gdyż oto nie mówił. A ponieważ zaś konia nie dał Aktor według słowa iako obiecał ma oddać Pozwanemu do wołów groszy sześć. Za to zaś że się ważył Pozwany sam sobie sprawiedliwość czynić zaaresztować płótno bez pozwolenia Urzędnego ma dać Sądowi grzywnę iednę y Aktorowi aby koszta prawne wrócił po przeczytanym Dekrecie ma Pozwany iść na dobrowolne więzienie z którego nie ma wychodzić póki nie uspokoi tak Aktora iako y Sąd.""",
        "kwoty_podatki": "6 gr (do wołów); 1 grzywna (sądowi)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "221",
        "pagina": "110v",
        "data_rok": "1747 (10–21 XI)",
        "osoby_i_podmioty": "Augustyn Piotrowczyk (Uczciwy, aktor); Maciej Rybak (Uczciwy, pozwany); Herszek Mickowicz (Niewierny, obywatel kraśnicki, prezentujący); Izrael Leybusiowicz (Niewierny, wierzyciel zastawny); Jędrzej Potokowicz (Uczciwy, właściciel kontusza)",
        "kategoria": "Wyrok o czynsz (1 zł 6 gr) / Prezentacja potłuczonego szkła i braków towaru H. Mickowicza / Taksa kontusza",
        "opis_sprawy": "Wyrok w sprawie Augustyna Piotrowczyka przeciw Maciejowi Rybakowi o czynsz z trojga staiek (nakaz zapłaty 1 zł 6 gr i umorzenie reszty z powodu choroby pozwanego); prezentacja potłuczonego szkła (21 szklanic, 6 kieliszków, 4 słoiki lekarstw m.in. z żywym srebrem) i skradzionego towaru (pończochy wrocławskie, fuzki, noże francuskie, żelazka, świdry, cukier) Niewiernego Herszka Mickowicza; początek taksy granatowego kontusza zastawionego u Izraela Leybusiowicza.",
        "transkrypcja": """110v.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Augustynem Piotrowczykiem Aktorem A Pozwanym Ucciwym Maciejem Rybakiem oto ratione niezapłacenia czynszu ze troyga staiek Aktorowi Pozwany zaś pretenduie u Aktora podszycie a Aktor powiada że na tym samym polu siał troie staiek a czynszu nie dał to sobie niech wytrzyma za to podszycie albo niech czynsz odda to mu od podszycia zapłaci, także Pozwany pretenduie tatarkę na co odpowiada Aktor żem się z nim nie godził na tatarkę także Aktor powiada że mi do czasu nie dosłużył Sąd między Stronami sprawy wyrozumiawszy nakazuie ażeby pozwany Aktorowi oddał czynszu Złoty y groszy sześć a resztę Sąd między Stronami umarza wszystkie pretensyje na to uważaiąc że pozwany chorował a po chorobie nie dosłużył.
Sub Eodem Actu.
Prezentacja Szkła potłuczonego Niewiernego Herszka Mickowicza Obywatela Kraśnickiego Szklanic Wielkich y Małych szlifowanych Dwadzieścia y ieden Kieliszków także szlifowanych sześć pomnieyszych cztery a dużych dwa szkła prostego na Złoty ieden, Słoyków z lekarstwami cztery potłuczonych w iednym słoiku według powieści pomienionego Herszka że było Radzyny półtorey ćwierci w drugim słoiku Olbrotu pół funta w trzecim słoiku Szrofu pół funta w czwartym słoiku żywego srebra funt tenże Herszek Mickowicz powiada że mu niedostaie do Towaru pończoch wrocławskich granatowych par dwie item białogłowskich pończoch białych par dwie fuzek zamykanych pięć Nożów Francuskich dużych sześć, małych nożów ośm, item wrocławskich żelazek dwie, świdrów dwie, cukru głowę.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Tertia ante Festum Sanctae Catharinae Virginis et Martyris Proxima Anno Dni 1747.
Taxa Kontusza małego Granatowego zastawionego u Niewiernego...""",
        "kwoty_podatki": "1 zł 6 gr (czynsz); 1 zł (szkło)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "222",
        "pagina": "111",
        "data_rok": "1747 (21 XI – 1 XII)",
        "osoby_i_podmioty": "Izrael Leybusiowicz (Niewierny, wierzyciel zastawny); Jędrzej Potokowicz (Uczciwy, właściciel kontusza); Grzegorz Jazdzyk (Uczciwy, aktor); Józef Jazdzyk (Uczciwy, pozwany); Pasieccy Ludzie (aktorzy); Jan Ćwiek (pozwany); Maciej Fruga (Uczciwy, instygator); Kazimierz Surowiak (pracowity, świadek); Wojciech Ćwiek (obwiniony); Maciej Jabłoński (gospodarz, wzm.); Kazimierz Skatka (wzm.); Frużyna (żona M. Frugi, obita)",
        "kategoria": "Taksa kontusza (6 zł) / Spór braci Jazdzyków / Dylacja Pasieckich Ludzi / Inkwizycja M. Frugi (bójka u M. Jabłońskiego)",
        "opis_sprawy": "Dokończenie taksy granatowego kontusza Jędrzeja Potokowicza u Izraela Leybusiowicza (6 zł); wyrok między braćmi Grzegorzem i Józefem Jazdzykami o żupan, pas i siekierę (1 zł do siekiery i 3 zł do pasa po wykupie żupana); dylacja między Pasieckimi Ludźmi a Janem Ćwiekiem (ma stawić swoich dwóch synów bez pozwu); początek inkwizycji na instancję Macieja Frugi: świadek Kazimierz Surowiak zeznaje o bójce u Macieja Jabłońskiego i uderzeniu w gębę żony Frugi przez Wojciecha Ćwieka.",
        "transkrypcja": """111.
Taxa Kontusza małego Granatowego zastawionego u Niewiernego Izraela Leybusiowicza dużo przechodzonego y podartego któren otaxowany iest Złotych sześć ten Kontusz iest Ucciwego Jędrzeia Potokowicza.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sancti Andreae Apostoli Proxima Anno Dni 1747.
W sprawie y Akcyi między Ucciwym Grzegorzem Jazdzykiem Aktorem A Pozwanym Ucciwym Józefem Jazdzykiem oto ratione żupana, pasa y siekiery. A ponieważ pokazało się że Pozwany dał swój pas Aktorowi na rekuperacyją żupana z zastawu y czapkę któren pas zgorzał za który pas dał Pozwany złotego pięć, potym zaś tym czasem Aktor Pozwanemu swój pas y powiada że tylko na iednym końcu był zerwany a teraz wszystek podarty, item jadący Pozwany do lasa wziął siekierę u Aktora na polu y swą zostawił o którey Aktor powiada że nie wiedział y z pola ludzie nie wzięli iey y zginęła. Sąd między Stronami sprawy wyrozumiawszy a dla lepszey zgody iako między bracią tak decyduie ażeby Pozwany dał do tey siekiery którą wziął za swoią siekierę Aktorowi Złoty ieden Aktor zaś do pasa swego ma dodać Pozwanemu Zło: trzy po odebraniu Złotych trzech aby żupan wydał Aktorowi.
Sub Eodem Actu.
W sprawie y Akcyi między Pasieckiemi Ludźmi y Janem Ćwiekiem daie Sąd dylacyją do Poniedziałku przyszłego aby Pasieccy Ludzie stawili świadectwo Jan zaś Ćwiek aby synów swych stawił oba dwa aby bez Pozwu stanęli.
Sub Eodem Actu.
Na Instancyją Ucciwego Macieia Frugi wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis pracowity Kazimierz Surowiak zeznał że przyszedł Woyciech Ćwiek do Macieia Jabłońskiego y mówił że ia zbić nie mam Kazimierza Skatkę a Frużyna Małżonka odezwała się że będzie co inszego bił na mnie za to słowo uderzył w gębę Frugowę Małżonkę tenże powtórnie zeznał że przyszedł pomieniony Woyciech Ćwiek...""",
        "kwoty_podatki": "6 zł (taksa kontusza); 5 zł, 1 zł, 3 zł (rozliczenie braci Jazdzyków)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "223",
        "pagina": "111v",
        "data_rok": "1747 (1 XII)",
        "osoby_i_podmioty": "Kazimierz Surowiak (świadek); Wojciech Ćwiek (obwiniony); Maciej Jabłoński (gospodarz, wzm.); Tomasz Młynarczyk (świadek, wzm.); Maciej Bryczek (Uczciwy, świadek); Kazimierz Skatka (aktor); Maciej Fruga (Uczciwy, aktor z małżonką)",
        "kategoria": "Inkwizycja o bójkę u M. Jabłońskiego / Wyrok w sprawie W. Ćwieka",
        "opis_sprawy": "Dokończenie zeznań Kazimierza Surowiaka (wzm. Tomasz Młynarczyk) oraz zeznanie Macieja Bryczka o bójce Wojciecha Ćwieka z Kazimierzem Skatką na gospodzie (wyrywanie ławek i pobicie żony Macieja Frugi); początek wyroku w sprawie Macieja Frugi i Kazimierza Skatki przeciw Wojciechowi Ćwiekowi.",
        "transkrypcja": """111v.
do Macieia Jabłońskiego na Gospodzie siedzącego y rzekł do niego za cóż mnie ty wprzódy biedzisz a Jabłoński mu na to bój się Boga nie biłem cię byłam was rozwadzał a Ćwiek iednak mówił żeś bił co tego mówienia kilka razy było żeś bił potym mu dał w gębę za to słowo że był przy tym kiedyś my się przeprosili to był Tomasz Młynarczyk a Ćwiek mówił że taki on tego iako y ty y dał mu w gębę potym się za piersi uchwycili, a Maciey wtedy wziął za czuprynę Jabłończuka.
2dus Testis Ucciwy Maciey Bryczek zeznał przyszliśmy na gospodę nas czterech y widzieliśmy co się wadził Woyciech Ćwiek u komina tegoż my nie uważali z kim, potym przyszedł od komina do Kazimierza Skatki y wyciął go w gębę potym Skatka rzekł do niego co ia tobie winien y wziąłszy Skatka ławkę y rzucił nim pod stół potym się zerwawszy Ćwiek z pod stoła skoczył do Skatki y pochwytali się za łby za ławki aleśmy do nich przyszli z Frugą y niedaliśmy się im bić. Potym w przeszłą niedzielę gdy nas czterech y siedzieliśmy za stołem przyszedł do nas Kazimierz Surowiak mówiąc do nas niedobrze się dzieie co się śmieć króre słowa mówił do Frugi że Woyciech Ćwiek waszey Żonie dał w gębę wybiegłszy my z izby a Woyciech Ćwiek iuż był uciekł y potym się wróciliśmy na swoie mieysca.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Maciejem Frugą y Kazimierzem Skatką Aktorami A Pozwanym Woyciechem Ćwiekiem ratione pobicia na gospodzie iako się z Inkwizycyi pokazało że nie winnie bez dania okazyi Małżonce Macieia Frugi dał policzek któren policzek dawszy uciekł potym powtórnie także niewinnemu Kazimierzowi Skatce dał w gębę co się mu prosił za co mnie biiesz kiedy ci nic niewinien ieszcze y więcey chciał bić ale się mu nie dano. Sąd między Stronami sprawy wyrozumiawszy nakazuie ażeby...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "224",
        "pagina": "112",
        "data_rok": "1747 (1–22 XII) – 1748 (17 I)",
        "osoby_i_podmioty": "Wojciech Ćwiek (pozwany); Maciej Fruga (Uczciwy, aktor z małżonką); Kazimierz Skatka (aktor); Gertruda Rymarzowa Wdowa (Uczciwa, zbywczyni); Jan Cielej (Uczciwy, nabywca); Ewa Cielejowa (żona Jana, nabywczyni); Dominik Młynarski (Uczciwy, zbywca); Maryanna Młynarska (żona Dominika, zbywczyni); Michał Posoniak (Uczciwy, nabywca); Agnieszka Posoniakowa (żona Michała, nabywczyni); Antoni Świetliński (Uczciwy młodzian, Mieszczanin, kwitujący); Paweł Świetliński (nieboszczyk ojciec Antoniego, wzm.); Maryanna Świetlińska (Sławetna, macocha Antoniego, skwitowana)",
        "kategoria": "Wyrok za bójkę (Ćwiek) / Intromisja ćwierci Rymarzowskiej (60 zł) / Chałupka przy łaźni żydowskiej (50 zł) / Kwitacja A. Świetlińskiego (1748)",
        "opis_sprawy": "Dokończenie wyroku na W. Ćwieka (grzywny stronom i 2 grzywny sądowi, więzienie z kłódką na nodze od godziny do godziny); intromisja Jana i Ewy Cielejów do ćwierci Rymarzowskiej na Zarzeczu kupionej od Gertrudy Rymarzowej Wdowy za 60 zł; intromisja Michała i Agnieszki Posoniaków do chałupki i ogródka za furtką pod miastem (przy łaźni żydowskiej) kupionych od Dominika i Maryanny Młynarskich za 50 zł; początek kwitacji Antoniego Świetlińskiego z 17 I 1748 r. dla macochy Maryanny Świetlińskiej po ojcu Pawle Świetlińskim.",
        "transkrypcja": """112.
krótko za syna dał ponieważ go w karności nie trzyma Macieiowi Frudze za policzek Małżonki iego grzywnę iednę, Kazimierzowi Skatce także za policzek y niewinne prześladowanie y nieraz pogoń po łbach grzywien dwie, Sądowi grzywien dwie y w więzieniu od godziny do godziny aby dzień siedział w kłódce na nodze bez którego nie będzie puszczony póki nie uspokoi tak Strony iako y Sąd a po wyściu z więzienia aby przeprosił Strony.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sancti Nicolai Episcopi Proxima 1747.
Intromissya do Ćwierci Pola Rymarzowskiey na Przedmieściu Zarzeczu leżącey którą przedała Ucciwa Gertruda Rymarzowa Wdowa Ucciwemu Janowi Cieleiowi y Ewie Małżonce iego za Zło: sześćdziesiąt dała darowała y wiecznemi czasy rezygnowała ta zaś ćwierć między miedzami z iedney ćwierci pola pomienionego Jana Cieleja z drugiey strony kwatery Rymarzowskiey.
Actum Crasnicii Coram Officio Composito Feria Sexta post Festum Sancti Thomae Apostoli Proxima Anno Dni 1747.
Intromissya do Chałupki y Ogródka za furtką pod Miastem z iedney strony drogi ku rzece od Podlesia płynącey z drugiey strony Łaźni Żydowskiey którą chałupkę y ogródek Ucciwy Dominik Młynarski y Maryanna Małżonka iego Ucciwemu Michałowi Posoniakowi y Agnieszce Małżonce iego y ich sukcesorom za Summę Złotych Pięćdziesiąt przedali dali darowali y wiecznemi czasy rezygnowali.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sanctae Agnetis Virginis et Martyris Proxima Anno Dni 1748.
Przed tymże Urzędem y Aktami Ninieyszemi Wy. Z. Przysięgłemi Kraśnickiemi personaliter stanąwszy Ucciwy Antoni Świetliński Młodzian Mieszczanin Miasta Glinian [lub Gli...] będący na ciele y umyśle zeznał y wyznał iż mi się stało zadosyć od Sławetney Maryanny po wtórym Małżeństwie Nieboszczyka Pawła Świetlińskiego Oyca mego Małżonki a Macochy moiey od którey odebrałem do rąk moich rzetelnie odliczonych Złotych dziesięć...""",
        "kwoty_podatki": "1 + 2 + 2 grzywny (Ćwiek); 60 zł (ćwierć Rymarzowska); 50 zł (chałupka przy łaźni); 10 zł (kwitacja A. Świetlińskiego)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "225",
        "pagina": "112v",
        "data_rok": "1748 (17–20 I)",
        "osoby_i_podmioty": "Antoni Świetliński (Uczciwy młodzian, kwitujący); Maryanna Świetlińska (Sławetna, macocha, skwitowana); Paweł Świetliński (nieboszczyk, wzm.); Józef Prasak (pracowity ze wsi Dzierzkowic, aktor); Paweł Michałek (pracowity ze wsi Dzierzkowic, aktor); Bartłomiej Zdyb (Uczciwy, pozwany)",
        "kategoria": "Kwitacja A. Świetlińskiego (znak krzyża) / Wyrok za pobicie i kradzież butów (Dzierzkowice vs B. Zdyb)",
        "opis_sprawy": "Dokończenie kwitacji Antoniego Świetlińskiego dla macochy Maryanny Świetlińskiej (podpis znakiem krzyża '+'); wyrok w sprawie pracowitych Józefa Prasaka i Pawła Michałka ze wsi Dzierzkowic przeciw Bartłomiejowi Zdybiowi o pobicie i kradzież nowych butów z zapasia (nakaz przysięgi Pawła Michałka oraz zapłaty za buty, 2 grzywien dla Michałka, 1 grzywny dla Prasaka, 2 grzywien sądowi i więzienia dla Zdybia); początek wpisu z 20 I 1748 r.",
        "transkrypcja": """112v.
z których odebrania swemi wiecznemi czasy zapisuie się że nie iuż nie powinien ani nikt z moich krewnych żadney pretensyi mieć ani nikogo z Kraśnickich Ludzi infestować w tym interessie że pomieniona Maryanna Świetlińska za moim Nieboszczykiem Oycem była w tej chacie by zeznała cokolwiek pracy słudzy Oyca mego to iuż y z tego kwituię y nigdy się oto upominać nie powinien. Na co iako pisać nieumieiętny swą ręką własną kładę znak krzyża Świętego Antoni Świetliński +.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Festum Sanctae Agnetis Proxima 1748.
W sprawie y Akcyi między pracowitemi Józefem Prasakiem y Pawłem Michałkiem ze Wsi Dzierzkowic Aktorami sprawy A Pozwanym Ucciwym Bartłomiejem Zdybiem oto ratione pobicia Aktorów y butów nowych które podczas tego hałasu z zapasia wydarł Pawłowi Michałkowi. Sąd między Stronami sprawy wyrozumiawszy nakazuie aby Paweł Michałek przysiągł dnia dzisieyszego iako mu w tymże hałasie buty ukradziono iako nie dał nikomu z swoich ludzi do schowania ani pamięta komu dał także y na to ma przysiądz że Bartłomieia Zdybia nie prosił stabatkę ale go sam poczęstował y nie z niego okazyja wszczęła się po wykonanym Juramencie ma Bartłomiey Zdyb buty zapłacić y za poniewieranie pomienionych Aktorów ma dać grzywien dwie Pawłowi Michałkowi, Józefowi Prasakiowi grzywnę iednę, Sądowi grzywien dwie tychże Aktorów ma przeprosić, po wykonanym Juramencie ma iść Bartłomiey Zdyb na więzienie z którego nie wyjdzie póki według Dekretu zadosyć nie uczyni tak Stronom iako y Sądowi.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Die Sabbathi ante Festum Sanctae Agnetis Proxima A. Dni 1748.""",
        "kwoty_podatki": "2 grzywny + 1 grzywna + 2 grzywny (nawiązki i sądowi)",
        "link_swa": SWA_LINK
    }
]

all_records = part8_records + part9_records
with open("/home/ubuntu/workspace/Gen/main_data_j32_part9.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j32_part9.json: {len(all_records)} rekordów (part8={len(part8_records)}, part9={len(part9_records)})")
