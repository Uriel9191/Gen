import json

SWA_URL = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 451,
        "pagina": "fol. 222r (przekr. 221)",
        "data_rok": "1760 (ok. 25 X)",
        "osoby_i_podmioty": (
            "Andrzej Janiczek (aktor); "
            "Wawrzyniec Janiczek (aktor); "
            "Antoni Panek (PK, brat jednej matki, aktor); "
            "Wojciech Koza (PK, pozwany); "
            "Chaim Rzeźnik [Haimek Rzeźnik] (starozakonny obywatel kraśnicki, aktor); "
            "Stanisław Tokarski (stolarz, magister, pozwany)"
        ),
        "kategoria": "Dylacja i sprawa o pobicie",
        "opis_sprawy": (
            "Sprawa braci Andrzeja i Wawrzyńca Janiczków oraz Antoniego Panka P.K. przeciwko Wojciechowi Kozie P.K. o "
            "sukcesję kwatery Janiczkowskiej (pozwany twierdzi, że to kwatera Pastuszyńska) — dylacja do poniedziałku "
            "na przedstawienie dokumentów. 'Sub eodem actu': początek sprawy starozakonnego Haimka Rzeźnika przeciwko "
            "Stanisławowi Tokarskiemu stolarzowi (cd. na skanie #452)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "W sprawie przez uczciwych Andrzeia y Wawrzyńca Janiczków, y uczciwego Antoniego Panka PK: braci jednej "
            "Matki aktorowie sprawy osobiscie iedney, a pozwanego uczciwego Woyciecha Kozy PK: osobiscie z drugiey, "
            "a to racyone sukcesyi kwatery pola nazwany Janiczkowskiey, o ktorey possessyą aktorowie upominaią się "
            "powiadaiąc że to nasza possessya kwatery po dziadku naszym, a pozwany przed sądem naszym powiadał że nie "
            "Janiczkowska tylko Pastuszyńska, sąd nasz obopulny uważywszy między stronami kontrowersyą osobliwie że "
            "gruntowa sprawa powinna być sądu naszego wielkiey Deliberacyi dla tey racyi daie Dylacyą do poniedziałku "
            "następuiącego ażeby obie strony z lepszymi stawały Dokumentami tak na dowód jako na odwód bez pozwu, a "
            "dopiero surowa sądu naszego nastąpi Egzekucya.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Starozakonnego Haimka Rzeźnika obywat: krasni: aktora sprawy osobiscie iedney, a pozwanego "
            "uczciwego Stanisława Tokarskiego kunsztu stolarskiego magistra..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 452,
        "pagina": "fol. 222v",
        "data_rok": "1760 (ok. 25 X)",
        "osoby_i_podmioty": (
            "Stanisław Tokarski (stolarz, pozwany); "
            "Chaim Rzeźnik [Haimek Rzeźnik] (aktor); "
            "Ignacy Wizner [X. Ignacy Wizner] (kustosz farny kraśnicki, kanonik lateraneński, aktor); "
            "Piotr Tokarczyk (pozwany); "
            "Jan Wolak (młodzian, pozwany); "
            "Jan Tokarz [ś.p. Jan Tokarz] (zmarły zapisodawca)"
        ),
        "kategoria": "Dekret i sprawa o legat",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie Haimka Rzeźnika ze Stanisławem Tokarskim: pozwany za uderzenie aktora ma "
            "dać 1 grzywnę sądowi per medium i oddać futro natychmiast (z zachowaniem regresu w sprawie zniewagi). "
            "'Sub eodem actu': sprawa X. Ignacego Wiznera przeciwko Piotrowi Tokarczykowi i Janowi Wolakowi o 25 złt "
            "legowanych przez umierającego Jana Tokarza na kwaterze Pielachowskiej (cd. na skanie #453)."
        ),
        "kwoty_i_podatki": "1 grzywna (kara sądowa); 25 złt (legat na Mszę św.)",
        "transkrypcja": (
            "...osobiście z drugiey, a to racyone pobicia aktora w domu jako się pozwany sam przyznał przed sądem "
            "naszym lubo aktor skarżył się że był bity od pozwanego, ale pozwany exkurował się że mi wiele garcie "
            "zginęło y do tego że aktor uciekał, ponieważ nie czuiąc się ni do czego nie potrzebnie by uciekać y po "
            "nocy chodzić y dlatego gospodarowi się opowiedzieć, sąd nasz obopulny schiliwszy się do sprawiedliwości "
            "nakazuie ażeby pozwany za uderzenie aktora ponieważ w domu, ma dać grzywnę jednę sądowi per medium y futro "
            "oddać powinien instantanee aktorowi, salwę zaś zostawia się pozwanemu na aktora do starszych strony "
            "pobicia y dyffamacyi tak pozwanego jako y żony jego na mieście.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Wielebnego Jgomości X. Ignacego Wiznera Custosza Farnego Wiel: Jchmościów XX Kanoników "
            "Lateraneńskich aktora sprawy osobiscie iedney, a pozwanych uczciwych Piotra Tokarza y Jana Wolaka młodziana "
            "osobiscie z drugiey, a to racyone kwatery pola nazwany Pielachowska, ponieważ ś.p. pamięci uczciwy Jan "
            "Tokarz umieraiąc zeznał że mi należy na tey kwaterze należy mi złot 25, y inkwizycye wyprowadzone zeznali..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 453,
        "pagina": "fol. 223r (przekr. 222)",
        "data_rok": "1760 (ok. 25 X)",
        "osoby_i_podmioty": (
            "Jan Wolak (młodzian, pozwany); "
            "Jan Tokarz [nieboszczyk Jan Tokarz] (wspomniany); "
            "Ignacy Wizner [X. Ignacy Wizner] (aktor); "
            "Michał Posuniak (MK, aktor); "
            "Posuniakowa [żona Michała Posuniaka] (aktorka); "
            "Szymon Nowacki (pozwany)"
        ),
        "kategoria": "Dekret i sprawa kryminalna",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie X. Ignacego Wiznera z Janem Wolakiem: pozwany (uznany za sukcesora po babce "
            "i matce) ma zapłacić 13 złt do kościoła farnego za duszę zmarłego Jana Tokarza i wyprowadzić intromisję, "
            "a sukcesorowie Tokarzów nie mają już pretensji do kwatery. 'Sub eodem actu': początek sprawy Michała "
            "Posuniaka M.K. z żoną przeciwko Szymonowi Nowackiemu (cd. na skanie #454)."
        ),
        "kwoty_i_podatki": "13 złt (na Mszę św. do kościoła farnego)",
        "transkrypcja": (
            "...że prawdziwie zeznał że należy temuż ale nie taka summa ponieważ był już agonizant, ale przy dobrey "
            "refleksyi, a był cytowany od nieboszczyka Jana Tokarza ktory przyszedłszy pozwany do tegoż dawał złot 13 "
            "y sam się przyznał przed sądem naszym, a do tego uważaiąc analogią pozwanego prawdziwym go nasz uznał "
            "go sukcesorem perpetuis temporibus z tey racyi że ta sukcessya jest po babie y po matce pozwanego y "
            "inni zaś sukcessorowie z domu Tokarzów do tegoż Jana Wolaka interesować się nie powinni. Sąd nasz obopulny "
            "schiliwszy się do sprawiedliwości nakazuie ażeby pozwany jak na święty na Mszę Świętą ma dać z testamentu "
            "za duszę zmarłego y krewnych rodu jego złot 13 do kościoła Farnego y intromissyą wyprowadzić powinien lubo "
            "podług zeznania nieboszczyka Jana Tokarza zeznanych złot 25 ale sądowi naszemu na te dwadzieścia złotych "
            "inkwizycye nie wyprowadzone ani żadnych dokumentów nie pokazano, a do tego na tę kwaterę dług był, inne "
            "zaś pretensye sąd umarza, obie strony kontentowały się Dekretem.\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Michała Posuniaka y żony swoiey w asystencyi tegoż MK: aktora sprawy osobiscie "
            "iedney a pozwanego uczciwego Szymona Nowackiego osobiscie..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 454,
        "pagina": "fol. 223v",
        "data_rok": "1760 (ok. 25 X)",
        "osoby_i_podmioty": (
            "Michał Posuniak (aktor); "
            "Posuniakowa [żona Michała Posuniaka] (aktorka); "
            "Szymon Nowacki (pozwany); "
            "Jan Wolak (młodzian, sprzedający chałupkę); "
            "Grzegorz Zdybł (MK, nabywca chałupki)"
        ),
        "kategoria": "Dylacja (sprawa kryminalna) i rezygnacja",
        "opis_sprawy": (
            "Dokończenie sprawy Michała Posuniaka i jego żony przeciwko Szymonowi Nowackiemu o zarzut zabójstwa/kryminału "
            "('zadanie śmierci godne') — dylacja do poniedziałku na dowód. 'Sub eodem actu': rezygnacja Jana Wolaka "
            "młodziana ze sprzedaży chałupki po rodzicach na rzecz Grzegorza Zdybła M.K. za 40 złt pol. z kosztami "
            "(cd. na skanie #455)."
        ),
        "kwoty_i_podatki": "40 złt pol. (cena chałupki z kosztami)",
        "transkrypcja": (
            "...osobiscie z drugiey, a to racyone rożney kalumnii jako się obie strony przed sądem naszym przyznały, "
            "sąd nasz uważywszy między temi stronami kontrowersyą a osobliwie że pozwanemu aktora żona zadała że "
            "miał swoie dziecię zadusić z tey racyi sąd nasz daie dylacyą do poniedziałku następuiącego ażeby się "
            "pozwany z tego wywiódł ponieważ ta akcya jest kryminalna y śmierci godna, y obie strony bez pozwu na "
            "termin następuiący stawać powinni, a jeżeli aktora żona dowiedzie pozwanemu zabójstwo, dopiero surowa "
            "sądu naszego nastąpi Egzekucya.\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter Jan Wolak młodzian zdrowy na ciele y umyśle "
            "zeznał jako chałupkę swoię własną po rodzicach swoich spadłą przez sukcessyą przedał uczciwemu "
            "Grzegorzowi Zdybłowi MK: y jego sukcessorom za sumę złot Pol: 40 z kosztami, ponieważ intromissyą "
            "urzędną na to wyprowadził, na co dla lepszey wiary jako nie umieiący pisać krzyżem świętym jako do tey "
            "chałupki żadney nie ma pretensyi ani jego..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 455,
        "pagina": "fol. 224r (przekr. 223)",
        "data_rok": "1760 (ok. 25 X i 27 X)",
        "osoby_i_podmioty": (
            "Jan Wolak (sprzedający, znak krzyża); "
            "Szymon Frankiewicz (burmistrz kraśnicki); "
            "Łukasz Knieszowski (burmistrz kraśnicki); "
            "Antoni Tokarz (burmistrz kraśnicki); "
            "Jan Szubertowski (ławnik kraśnicki); "
            "Antoni Suliczyński (ławnik kraśnicki); "
            "Antoni Pilaszkiewicz (ławnik kraśnicki); "
            "Szymon Knieszowski (ławnik kraśnicki); "
            "Stanisław Bryszkiewicz (pisarz kraśnicki); "
            "Michał Posuniak (MK, teść Szymona Nowackiego); "
            "Szymon Nowacki (zięć Michała Posuniaka)"
        ),
        "kategoria": "Rezygnacja i komplanacja",
        "opis_sprawy": (
            "Dokończenie rezygnacji Jana Wolaka (+) przy magistracie (burmistrzowie Szymon Frankiewicz, Łukasz "
            "Knieszowski, Antoni Tokarz; ławnicy Jan Szubertowski, Antoni Suliczyński, Antoni Pilaszkiewicz, Szymon "
            "Knieszowski; pisarz Stanisław Bryszkiewicz). Nowa sesja: Feria 2da post Festum S. Joannis Cantii "
            "(27 X 1760 r.) — ugoda Michała Posuniaka M.K. ze swoim zięciem Szymonem Nowackim przed wyrokiem w sprawie "
            "o dekret przysięgły (cd. na skanie #456)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...jego sukcessorowie na potym, y rzetelnie wszystkie pieniądze odebrał. Jan Wolak (+).\n"
            "Na tey intromissyi byli sław: mężowie Szymon Frankiewicz, Łukasz Knieszowski, Antoni Tokarz Burm:, "
            "Jan Szubertowski, Antoni Suliczyński, Antoni Pilaszkiewicz, Szymon Knieszowski ŁK: Pisarz Stan: Bryszkiewicz.\n"
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Crasni: Ferya Secunda post Festum Sancti Joanis Can[tii] 1760 anno.\n"
            "Ponieważ uczciwy Michał Posuniak MK: maiąc prawo z uczciwym Szymonem Nowackim zięciem swoim w sprawie "
            "wyrażonego Michała Posuniaka y prawie już Sąd nasz miał ferować Dekret na termin przysięgły naznaczony, "
            "alić obie strony przy ludziach godnych urzędnych niżej opisanych zgodę między sobą wieczną uczynili y "
            "przeprosili się, jako żadna strona do żadney nie ma pretensyi na potym pozywać się, jeżeliby która..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 456,
        "pagina": "fol. 224v",
        "data_rok": "1760 (27 X)",
        "osoby_i_podmioty": (
            "Michał Posuniak (teść, strona ugody, znak krzyża); "
            "Szymon Nowacki (zięć, strona ugody, znak krzyża); "
            "Łukasz Knieszowski (burmistrz kraśnicki, przy ugodzie); "
            "Szymon Knieszowski (ławnik kraśnicki, przy ugodzie); "
            "Antoni Panek (aktor); "
            "Wawrzyniec Janiczek (aktor); "
            "Andrzej Janiczek (aktor); "
            "Wojciech Koza (pozwany)"
        ),
        "kategoria": "Ugoda i sprawa gruntowa",
        "opis_sprawy": (
            "Dokończenie ugody Michała Posuniaka (+) i Szymona Nowackiego (+) pod wadium czterech 14 grzywien "
            "(judicio per medium), przy burmistrzu Łukaszu Knieszowskim i ławniku Szymonie Knieszowskim. 'Sub eodem actu': "
            "sprawa Antoniego Panka oraz Wawrzyńca i Andrzeja Janiczków przeciwko Wojciechowi Kozie o posesję kwatery "
            "— aktorowie nie przedstawili dokumentów, więc sąd zasądza od nich 3 grzywny sądowi per medium (cd. na skanie #457)."
        ),
        "kwoty_i_podatki": "56 grzywien (czwory czternaście wadium); 3 grzywny (kara aktorów)",
        "transkrypcja": (
            "...ktora strona jako rzecz nie potrzebną ponowiła, czyż sami komplanatorowie założyli czwory czternaście "
            "grzywien Party judicio per medium y więży cztery niedziele, na co dla lepszey wiary jako nie umieiący "
            "pisać znakiem krzyża świętego utwierdzaią.\n"
            "Michał Posuniak (+), Szymon Nowacki (+).\n"
            "Przy tey zgodzie byli sławetni mężowie Łukasz Knieszowski Burm: krasni: Szymon Knieszowski Ławnik.\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwych Antoniego Panka, Wawrzyńca, Andrzeia Janiczków aktorów sprawy osobiscie iedney, "
            "a pozwanego uczciwego Woyciecha Kozy osobiscie z drugiey, a to racyone possessyi jako by wyżey wyrażeni "
            "aktorowie upominali się, lecz żadnych dokumentów sądowi naszemu nie produkowali, a pozwany dokumentami "
            "różnemi sąd nasz oświecił a osobliwie Testamentem y jnnemi dokumentami, sąd nasz obopulny schiliwszy się "
            "do sprawiedliwości nakazuie ażeby aktorowie za nie winną wexę pozwanego skazaią dać grzywien trzy sądowi per medium..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 457,
        "pagina": "fol. 225r (przekr. 224)",
        "data_rok": "1760 (27 X)",
        "osoby_i_podmioty": (
            "Wojciech Koza (pozwany, posesor kwatery Pastuszyńskiej); "
            "Antoni Panek (aktor); "
            "Andrzej Janiczek (aktor); "
            "Wawrzyniec Janiczek (aktor); "
            "Jan Wiatrak (syn rodzonego Pawła, zrzekający się praw, znak krzyża); "
            "Paweł Wiatrak [nieboszczyk Paweł] (ojciec Jana)"
        ),
        "kategoria": "Dekret i zrzeczenie praw",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie Janiczków i Panka z Wojciechem Kozą: pozwany ma wyprowadzić intromisję do "
            "kwatery Pastuszyńskiej i trzymać drugą dożywotnio według testamentu, a aktorowie mają go przeprosić i iść "
            "do dobrowolnego więzienia do zaspokojenia sądu. 'Sub eodem actu': zrzeczenie praw do drugiej kwatery "
            "Jardzikowskiej przez Jana Wiatraka (+), syna rodzonego nieboszczyka Pawła, z zezwoleniem na intromisję "
            "dla Wojciecha Kozy."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...pozwany zaś ze dotychczas intromissyi do kwatery pola nazwany Pastuszyńskiej nie ma dać instantanee "
            "intromissyą wyprowadzić, kwatera zaś pola druga na ktorey ma dożywocie trzymać powinien do śmierci, a po "
            "śmierci pozwanego jeżeli się kto według Testamentu odezwie, a teraź prawne koszta sąd nasz umarza y "
            "dlatego aktorowie pozwanego maią przeprosić zgodnemi ludźmi, po przeczytanym Dekrecie aktorowie maią "
            "puść na dobrowolne więzienie y puty siedzieć będą putey pukiey stronę y sąd nie uspokoią.\n"
            "Sub eodem actu.\n"
            "Według zaś drugiey kwatery pola drugiey Jardzikowskiey nazwany syn rodzony nieboszczyka Pawła zeznał "
            "w urzędzie naszym jako być nieboszczyka wyżey wyrażonego sukcesorem Wiatraków do tey kwatery pola ni ma "
            "pretensyi, y na tę kwaterę pola uczciwemu Woyciechowi Kozie donacyą uczynił, y intromissyą pozwolił "
            "urzędney na co dla lepszey wiary jako nie umieiący pisać znakiem krzyża świętego utwierdza. Jan Wiatrak (+)."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 458,
        "pagina": "fol. 225v",
        "data_rok": "1760 (27 X)",
        "osoby_i_podmioty": (
            "Szymon Nowacki (magister kunsztu szewskiego MK, manifestant); "
            "Jan Przesławski (MK, pozwany); "
            "Wojciech Koza (PK, wyprowadzający intromisję)"
        ),
        "kategoria": "Manifestacja i intromisja",
        "opis_sprawy": (
            "Manifestacja Szymona Nowackiego, magistra kunsztu szewskiego M.K., przeciwko Janowi Przesławskiemu M.K. "
            "o napad na gospodzie, zalanie oczu, wyzwiska ('skurwysynie') i uderzenie w gębę. 'Sub eodem actu': "
            "początek intromisji Wojciecha Kozy P.K. do dwóch kwater (Jardzikowskiej i Pastuszyńskiej) (cd. na skanie #459)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter uczciwy Szymon Nowacki kunsztu szewskiego "
            "Magister MK: solennie y iak naysolenniey manifestował się y protestował przeciwko sław: Jana Przesławskiego "
            "MK: ktory przyszedłszy do urzędu naszego z wielkim żalem uskarżał się przeciw wyżey wyrażonego Jana "
            "Przesławskiego ktory zapomniawszy Boiaźni Pana Boga y miłości Bliźniego manifestanta napadłszy na gospodzie "
            "przódy zajrzawszy do gospody, a potym przyszedłszy w ucho swoie zalał oczy y potym mowił ty skurwysynie "
            "wiara, y potym w gębę uderzył w ktorey racyi swoiey manifestant maiąc tak wielką krzywdę y do tego okazyi "
            "nie dawszy jako naysolenniey qtem atq[ue] qtem manifestat[ur] et protest[atur].\n"
            "Sub eodem actu.\n"
            "Jntromissya uczciwego Kozy PK: ktory wyprowadził jntromissyą do dwuch kwater to jest kwatera dwie, primo "
            "na kwaterę pierwszą..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 459,
        "pagina": "fol. 226r (przekr. 225)",
        "data_rok": "1760 (27 X)",
        "osoby_i_podmioty": (
            "Wojciech Koza (wyprowadzający intromisję); "
            "Jan Wiatrak (sąsiad miedzy); "
            "Łukasz Knieszowski (burmistrz kraśnicki); "
            "Grzegorz Pilaszkiewicz (prezydent kraśnicki); "
            "Jan Szubertowski (ławnik kraśnicki); "
            "Szymon Knieszowski (ławnik kraśnicki); "
            "Franciszek Barankiewicz (ławnik kraśnicki); "
            "Adam Radło [Adam Radeł] (ławnik kraśnicki); "
            "Wawrzyniec Janiczek (PK, nabywca kwatery); "
            "Andrzej Janiczek (PK, nabywca kwatery); "
            "Pastucha (sprzedający kwaterę); "
            "Bartłomiej Kilianek (PK, manifestant)"
        ),
        "kategoria": "Intromisje i manifestacja",
        "opis_sprawy": (
            "Dokończenie intromisji Wojciecha Kozy do kwater Jardzikowskiej i Pastuszyńskiej przy burmistrzu Łukaszu "
            "Knieszowskim, prezydencie Grzegorzu Pilaszkiewiczu i ławnikach Janie Szubertowskim, Szymonie Knieszowskim, "
            "Franciszku Barankiewiczu i Adamie Radle. 'Sub eodem actu': intromisja Wawrzyńca i Andrzeja Janiczków P.K. "
            "do kwatery kupionej u Pastuchy za 60 złt pol. z kosztami (między miedzami Wojciecha Kozy a drogą Janicką). "
            "Na dole początek manifestacji Bartłomieja Kilianka P.K. (cd. na skanie #460)."
        ),
        "kwoty_i_podatki": "60 złt pol. (cena kwatery od Pastuchy)",
        "transkrypcja": (
            "...primo Jardzikowską, drugą Pastuszyńską ktory kupił od tegoż Pawła y Jana Wiatraka za sumę złotych "
            "100. z kosztami wiecznemi czasy ta zaś leży między miedzami z jednej strony samych Wiatraków z drugiey "
            "strony Andrzaszka, Wawrzyńca y Andrzeia, na tey jntromissyi byli sław: mężowie Łukasz Knieszowski Bur: "
            "Grzegorz Pilaszkiewicz Prezyd: Jan Szubertowski, Szymon Knieszowski, Fran: Barankiewicz, Adam Radeł ŁK:\n"
            "Sub eodem actu.\n"
            "Jntromissya wyprowadzona przez uczciwych Wawrzyńca y Andrzeia Janiczków PK: ktorzy kupili kwaterę pola "
            "u Pastuchy za sumę złotych polskich 60. z kosztami, ta kwatera leży między miedzami z jednej strony "
            "Woyciecha Kozy, z drugiey strony Janicka droga anczaska, na tey jntromissyi byli ciż sami wyżey wyrażeni.\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter uczciwy Bartł: Kilianek..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 460,
        "pagina": "fol. 226v",
        "data_rok": "1760 (27 X)",
        "osoby_i_podmioty": (
            "Bartłomiej Kilianek (PK, manifestant); "
            "Adam Radło (ławnik kraśnicki, pozwany); "
            "Mikołaj Nowak (pozwany); "
            "Walenty Jorgiel [Walenty Gargiel] (MK, manifestant); "
            "Szymon Knieszowski (ławnik kraśnicki, pozwany)"
        ),
        "kategoria": "Manifestacje",
        "opis_sprawy": (
            "Dokończenie manifestacji Bartłomieja Kilianka P.K. przeciwko ławnikowi Adamowi Radle i Mikołajowi Nowakowi "
            "o bezpodstawne położenie aresztu na kwaterze Kiliankowskiej i półsznurku na Rokicinie mimo wykonania "
            "dekretu. 'Sub eodem actu': manifestacja Walentego Jorgiela [Gargiela] M.K. przeciwko ławnikowi Szymonowi "
            "Knieszowskiemu o przedłużanie procesu i przyprawianie o koszty (cd. na skanie #461)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...PK: solennie y iak naysolenniey manifestował y protestował przeciw sław: Adama Radła ŁK: y uczciwego "
            "Mikołaia Nowaka, ktorzy zapomniawszy Boiaźni Pana Boga y Miłości Bliźniego, nie wiedzieć z iakiey racyi "
            "do kwatery pola nazwany Kiliankowskiey, y do półsznurka na Rokicinie, ktoren półsznurek przez komplanacyą "
            "aktorowi dany, y naznaczony, nie maiąc żadney manifestantowi aresztu dawać ponieważ już satysfakcyą uczynił "
            "y przeciwko Prawu wyżey wyrażeni uczynili ponieważ Dekret ostatki jako rzetelnie są w dekrecie opisane, "
            "więc manifestant z ktory strony oddawaiąc Adamowi Radłowi nie chciał ich precye przyjąć y Mikołay Nowak "
            "o co qtem atq[ue] qtem manifestat[ur] et protestat[ur].\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter uczciwy Walenty Gargiel MK: solennie y iak "
            "naysolenniey manifestował się y protestował przeciw sław: Szymona Knieszowskiego ŁK: o to jako manifestant "
            "upraszał o prolongacyą ktoren urząd pozwolił do czasu, y do tego na wszystkie pretensye juramentem "
            "y sumieniem poprzysiągł, y manifestanta do kosztów..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 461,
        "pagina": "fol. 227r (przekr. 226)",
        "data_rok": "1760 (27 X)",
        "osoby_i_podmioty": (
            "Walenty Jorgiel [Walenty Gargiel] (manifestant); "
            "Szymon Knieszowski (pozwany); "
            "Franciszek Barankiewicz (ławnik kraśnicki, obsyłający); "
            "Matyasz Łapka (MK, poseł); "
            "Matyaszowa Piotrowczykowa [Matyaszowa Piotroszykowa] (obsyłana); "
            "Radoń [mąż Matyaszowej Piotrowczykowej] (wspomniany); "
            "Bartłomiej Kilianek (PK, wyprowadzający intromisję); "
            "Piotr Kilianek (brat rodzony, sprzedający kwaterę); "
            "Grzegorz Jardzik (sąsiad miedzy)"
        ),
        "kategoria": "Manifestacja, obesłanie i intromisja",
        "opis_sprawy": (
            "Dokończenie manifestacji Walentego Jorgiela przeciw Szymonowi Knieszowskiemu. 'Sub eodem actu': obesłanie "
            "ławnika Franciszka Barankiewicza przez posła Matyasza Łapkę M.K. do Matyaszowej Piotroszykowej w sprawie "
            "3 sznurów Rapańczyńskich (odpowiedziała, że jej mąż Radoń zapłacił 3 talary bite). 'Sub eodem actu': "
            "intromisja Bartłomieja Kilianka P.K. do kwatery Kiliankowskiej kupionej od brata Piotra Kilianka za 30 złt "
            "z kosztami (cd. na skanie #462)."
        ),
        "kwoty_i_podatki": "3 talary bite (zapłata za sznury); 30 złt (cena kwatery z kosztami)",
        "transkrypcja": (
            "...kosztów prawnych przyprawiał, w ktorey materyi manifestant maiąc tak wielką krzywdę qtem manifestat[ur] et protestat[ur].\n"
            "Sub eodem actu.\n"
            "Obesłanie sław: Fran: Barankiewicza ŁK: ktory uprosił sobie w poselstwie uczciwego Matyasza Łapki MK: do "
            "uczciwey Matyaszowey Piotroszykowey strony sznurów Rapańczyńskich pytaiąc się posel co macie za pretensyą "
            "do tych sznurów czyli jest dziedziczką czyli nie, a Matyaszowa odpowiedziała niech sobie Franciszek "
            "Barankiewicz jak chce tak pocznie y potym niech sobie spyta do jego Matka była moiey matce, jeżeli tego "
            "chce dowieść ale moj rodzic jego rodzicowi za te sznury zapłacił dawszy taterów bitych trzy.\n"
            "Sub eodem actu.\n"
            "Jntromissya wyprowadzona przez uczciwego Bartłomieia Kilianka PK: ktory wyprowadził jntromissyą do "
            "kwatery pola nazwany Kiliankowskiey ktorą kwaterę kupił u brata swego rodzonego Piotra Kilianka Brata "
            "rodzonego za sumę złot 30. z kosztami, ta kwatera leży między miedzami z jednej strony uczciwego Grzegorza Jardzika..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 462,
        "pagina": "fol. 227v",
        "data_rok": "1760 (27 X)",
        "osoby_i_podmioty": (
            "Bartłomiej Kilianek (nabywca); "
            "Piotr Kilianek (sprzedający, znak krzyża); "
            "Łukasz Knieszowski (burmistrz kraśnicki); "
            "Grzegorz Pilaszkiewicz (prezydent kraśnicki); "
            "Antoni Suliczyński (ławnik kraśnicki); "
            "Antoni Pilaszkiewicz (ławnik kraśnicki); "
            "Szymon Knieszowski (ławnik kraśnicki); "
            "Franciszek Barankiewicz (ławnik kraśnicki); "
            "Lewek Judkowicz (starozakonny, ojciec Marianny); "
            "Perła Moszkowiczowa (żona Lewka, matka Marianny); "
            "Marianna Ickówna [Marianna] (córka Lewka i Perły, znak krzyża); "
            "Jakub Icko (mąż Marianny, znak krzyża)"
        ),
        "kategoria": "Intromisja i zapis posagowy",
        "opis_sprawy": (
            "Dokończenie intromisji Bartłomieja Kilianka przy burmistrzach Łukaszu Knieszowskim i Grzegorzu Pilaszkiewiczu "
            "oraz ławnikach Antonim Suliczyńskim, Antonim Pilaszkiewiczu, Szymonie Knieszowskim i Franciszku Barankiewiczu "
            "(donacja Piotra Kilianka +). 'Sub eodem actu': zapis donacji posagowej — starozakonny Lewek Judkowicz z żoną "
            "Perłą Moszkowiczową dali córce Mariannie i zięciowi Jakubowi Ickowi 400 złt oraz perynkę, a młodzi kwitują "
            "rodziców (Marianna + i Jakub Icko +)."
        ),
        "kwoty_i_podatki": "400 złt (posag córki)",
        "transkrypcja": (
            "...z drugiey strony samego kupca, na tey intromissyi byli sław: mężowie Łukasz Knieszowski, Grzegorz "
            "Pilaszkiewicz Bur: krasni: Anto: Suliczyński, Antoni Pilaszkiewicz, Szymon Knieszowski, Fran: Barankiewicz ŁK: "
            "ktorzy według Prawa kazali wywołać na co dla lepszey wiary wyżey wyrażony Piotr Kilianek donacyą uczynił "
            "jako nie umieiący pisać znakiem krzyża świętego utwierdza. Piotr Kilianek (+).\n"
            "Sub eodem actu.\n"
            "Ponieważ starozakonny Lewek Judkowicz z żoną swoią Perłą Moszkowiczową zadosyć uczyniła curce swoiey na "
            "jmie Marianny zadosyć uczyniła według porady, ponieważ matka y ociec dali ad præsens złot 400 y perynkę "
            "y na potym do rodziców swoich nie maią pretensyi wiecznemi czasy choćby kiedy ktokolwiek miał co do "
            "Marianny Jakub Icko żyć będzie chciał, y dla lepszey wiary y uwagi jako nie umieiący pisać znakiem krzyża "
            "świętego utwierdza. Marianna Ickówna (+), Jakub Icko z małżonką (+)."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 463,
        "pagina": "fol. 228r (przekr. 227)",
        "data_rok": "1760 (27 X)",
        "osoby_i_podmioty": (
            "Samuel Wynborkowski [JMć Pan Samuel Wynborski] (komisarz generalny); "
            "Teresa Łysakowa (wdowa, rezygnująca z ćwierci); "
            "Sebastian Łysak [Sobestyan] (syn Teresy); "
            "Marianna Łysakówna [Marianna] (córka Teresy); "
            "Garcef Pabaj (sąsiad miedzy); "
            "Olechawska wdowa (sąsiadka miedzy); "
            "Łukasz Knieszowski (burmistrz); "
            "Grzegorz Pilaszkiewicz (prezydent); "
            "Antoni Suliczyński (ławnik); "
            "Szymon Knieszowski (ławnik); "
            "Adam Radło [Adam Radeł] (ławnik); "
            "Gresława Boruchowa (starozakonna mężatka, manifestantka)"
        ),
        "kategoria": "Rezygnacja gruntowa i manifestacja",
        "opis_sprawy": (
            "Za konsensem komisarza generalnego Samuela Wynborskiego, urząd przyznaje rezygnację Teresy Łysakowej wdowy "
            "wraz z synem Sebastianem i córką Marianną na ćwierć Mierkowską [Niewirkowską?] (między miedzami Garcefa Pabaja "
            "i Olechawskiej wdowy), przy burmistrzu Łukaszu Knieszowskim, prezydencie Grzegorzu Pilaszkiewiczu oraz ławnikach "
            "Antonim Suliczyńskim, Szymonie Knieszowskim i Adamie Radle. Na dole początek manifestacji starozakonnej "
            "Gresławy Boruchowej (cd. na skanie #464)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "Za konsensem Wiel: Jgomości Pana Samuela Wynborskiego Generalnego Komisarza na ten czas do ćwierci "
            "niewirkowskiey [Mierkowskiey] ktorą trzyma uczciwa Teresa Łysakowa wdowa z synem swoim Sobestyanem y "
            "Marianną siostrą ktorą ćwierć pola urząd nasz pozwolił trzymać ażeby matka z dziećmi swoimi trzymała "
            "y sukcessorami uczyniła wiecznemi czasy, ta ćwierć leży między miedzami z jednej strony uczciwego Garcefa "
            "Pabaia, z drugiey strony Olechawski wdowy y ta ćwierć wiecznemi czasy rezygnowana przez jntromissyą "
            "na tey jntromissyi byli sław: mężowie Łukasz Knieszowski, Grzegorz Pilaszkiewicz Bur: kras: Antoni "
            "Suliczyński, Szymon Knieszowski, Adam Radeł ŁK: ktorzy według Prawa uczynili y wywołać kazali.\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 464,
        "pagina": "fol. 228v",
        "data_rok": "1760 (27 X i 23 X)",
        "osoby_i_podmioty": (
            "Gresława Boruchowa (starozakonna mężatka, manifestantka); "
            "Paweł Piątkowski (ławnik, aktor); "
            "Józef Bogusławski (aktor); "
            "Maciej Bogusławski (młodzian, obwiniony i aktor); "
            "Icek Lejbusiewicz [Icek Leybusiewicz] (starozakonny, pozwany); "
            "Gitla Lejbusiewiczowa [Gitla Leybusiewiczowa] (żona Ićka, pozwana); "
            "Wojciech Wasek [Wojciech Wasko] (sławetny, pozwany); "
            "Zofia Kurowa (wdowa, pozwana)"
        ),
        "kategoria": "Manifestacja i sprawa o kradzież korali",
        "opis_sprawy": (
            "Dokończenie manifestacji starozakonnej Gresławy Boruchowej przeciwko mieszczanom urzędowskim o pobicie w domu "
            "(krwawa rana na prawej jagodzie na dwa członki). Nowa sesja: Feria 5ta ante Festum SS. Symonis et Judae "
            "(23 X 1760 r.) — sprawa ławników Pawła Piątkowskiego i Józefa Bogusławskiego oraz Macieja Bogusławskiego "
            "młodziana przeciwko Ićkowi Lejbusiewiczowi z żoną Gitlą, sławetnemu Wojciechowi Waskowi i Zofii Kurowej wdowie "
            "o skradzione korale Zofii Kurowej (cd. na skanie #465)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...personaliter Starozakonna Gresława Boruchowa mężatka solennie y iak naysolenniey manifestowała się y "
            "protestowała przeciw mieszczanom urzędowskim ktory na tę manifestantkę w domu jej wybili z gęby, naprzód "
            "na prawey stronie cała jagoda zasiniała krwią zaszła y rana chla na samey jagodzie siniak na dwa członki "
            "w ktory materyi manifestantka maiąc tak wielką krzywdę qtem atq[ue] qtem manifestat[ur] et protest[atur].\n"
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Cr: Ferya 5ta ante Festum SS. Symonis et Judae proxima 1760 anno.\n"
            "W sprawie przez sław: mężów Pawła Piatkowskiego, Jozefa Bogusławskiego, a obwinionego Macieia Bogusławskiego "
            "młodziana aktorów sprawy osobiscie iedney, a pozwanych Starozakonnego Jcka Leybusiewicza z żoną swoją "
            "Gitlą Leybusiewiczową, także sław: Woyciecha Waska y Zofii Kurowy wdowy osobiscie z drugiey, a to racyone "
            "korali ukradzionych sław: Zofii Kurowy wdowy, o ktore są korale..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 465,
        "pagina": "fol. 229r (przekr. 228)",
        "data_rok": "1760 (23 X)",
        "osoby_i_podmioty": (
            "Icek Lejbusiewicz [Icek Lewkowicz / Leybusiewicz] (pozwany); "
            "Gitla Lejbusiewiczowa (żona Ićka, uderzona przez M. Bogusławskiego); "
            "Maciej Bogusławski (młodzian, oskarżony o pobicie); "
            "Wojciech Wasek (sławetny, pozwany); "
            "Zofia Kurowa (wdowa, zeznała że Bogusławski niewinny)"
        ),
        "kategoria": "Dekret",
        "opis_sprawy": (
            "Dokończenie sprawy o korale Zofii Kurowej: Kurowa zeznała, że Maciej Bogusławski jest niewinny, lecz "
            "Bogusławski uderzył w zęby Gitlę Lejbusiewiczową za pomówienie. Sąd nakazuje Ićkowi Lejbusiewiczowi zapłacić "
            "aktorom 5 grzywien, sądowi per medium i przeprosić, a Maciejowi Bogusławskiemu za pobicie żony 3 grzywny "
            "sądowi per medium oraz przysiąc, że korali nie wziął (cd. na skanie #466)."
        ),
        "kwoty_i_podatki": "5 grzywien (kara Ićka); 3 grzywny (kara Macieja Bogusławskiego)",
        "transkrypcja": (
            "...korale zginęły u mieście urzędowie y te korale w urzędzie naszym do dalszey dyspozycyi sądu naszego "
            "miasta tuteyszego, y pozwany Jcek Leybusiewicz exkurował się przed sądem naszym że może ten a może "
            "jnszy ale nie mogę poznać y ten młodzian został sub Dubio y sław: Woyciechowi Waskowi pokazał żadnego "
            "nie poznał, y żadnych świadków pozwany nie pokazał, z tey racyi Maciey Bogusławski uderzył w zęby "
            "Leybusową, y do tego sław: Zofia Kurowa zeznała że nie winny y dlatego nie mam racyi do niego y dlatego "
            "przestrzegał Woyciecha Waska P: Woyciechu przestrzegam pana oto ażeby go nie pociągać do Prawa ponieważ "
            "nie winnie o tę rzecz pociąga, z tey racyi że mówiła że u siebie przódy targała w tym pijąc uderzył "
            "w zęby żonę jako się y sam Maciey Bogusławski przed sądem przyznał. Sąd nasz obopulny schiliwszy się "
            "do sprawiedliwości nakazuie ażeby pozwany Jcek Lewkowicz ze żoną za to złodzieystwo u siebie w domu ma "
            "dać aktorowi grzywien 5. sądowi per medium y solenną uczynić deprekacyą y honor temuż wrócić aktorowi "
            "za urodzenie żony, a Lewkowiczowi za bicie żony w domu ma dać Maciey Bogusławski..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 466,
        "pagina": "fol. 229v",
        "data_rok": "1760 (23 X)",
        "osoby_i_podmioty": (
            "Maciej Bogusławski (młodzian, składający przysięgę i manifestant); "
            "Icek Lejbusiewicz (pozwany); "
            "Wojciech Wasek (sławetny, pozwany); "
            "Zofia Kurowa (wdowa, pozwana); "
            "Paweł Piątkowski (sławetny, manifestant); "
            "Józef Bogusławski (sławetny, manifestant)"
        ),
        "kategoria": "Dekret i manifestacja",
        "opis_sprawy": (
            "Dokończenie dekretu: Maciej Bogusławski ma zapłacić 3 grzywny sądowi per medium i przysiąc na rocie, że "
            "korali nie wziął ani nie sprzedał (z zachowaniem regresu do Wojciecha Waska i Zofii Kurowej). 'Sub eodem actu': "
            "manifestacja Pawła Piątkowskiego, Józefa Bogusławskiego i Macieja Bogusławskiego przeciwko Wojciechowi Waskowi "
            "i Zofii Kurowej wdowie o niesłuszne posądzenie o złodziejstwo (cd. na skanie #467)."
        ),
        "kwoty_i_podatki": "3 grzywny (kara sądowi per medium)",
        "transkrypcja": (
            "...ma dać grzywien 3. sądowi per medium y odprzysiągł się instantanee w tę rotę że ja o tych koralach "
            "nie wiem, ani ich skrycił, ani przedawał, po przysiędze Jcek grzywny oddać powinien. Salwę zaś zostawia "
            "sąd nasz do sław: Woyciecha Waska y wdowy Kurowy ażeby sobie rekurował na gruncie z tey racyi że ludzi "
            "Woyciech Wasko zwodził y nie winnie do obrazy P. Boga przywiódł.\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter sław: mężowie Paweł Piatkowski, Jozef "
            "Bogusławski y Maciey Bogusławski młodzian urodzony MK: solennie y iak naysolenniey manifestowali się y "
            "protestowali przeciwko sław: Woyciecha Waska y Zofii Kurowy wdowy ktorzy zapomniawszy Pana Boga y miłości "
            "Bliźniego y Prawa ktory wielkiemi jest zaostrzone karaniami manifestanta sław: Macieia Bogusławskiego "
            "młodziana uczynili złodzieiem y temuż honor wzięty y złodzieystwo zadane y Dekret stanął ażeby manifestant "
            "juramentem kontrobował..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 467,
        "pagina": "fol. 230r (przekr. 229)",
        "data_rok": "1760 (23 X)",
        "osoby_i_podmioty": (
            "Maciej Bogusławski (manifestant); "
            "Wojciech Wasek (pozwany); "
            "Zofia Kurowa (pozwana); "
            "Walenty Jorgiel [Walenty Jargiel] (contumax); "
            "Szymon Knieszowski (ławnik kraśnicki, powód); "
            "Adam Radło [Adam Radeł] (ławnik, strona ugody); "
            "Bartłomiej Kilianek (strona ugody)"
        ),
        "kategoria": "Manifestacja, dekret zaoczny i ugoda",
        "opis_sprawy": (
            "Dokończenie manifestacji Macieja Bogusławskiego (złożył przysięgę i oczyścił się z zarzutu przeciw "
            "Wojciechowi Waskowi i Zofii Kurowej). 'Sub eodem actu': dekret zaoczny ('Contumax') przeciwko Walentemu "
            "Jargielowi za niestawiennictwo z pozwu ławnika Szymona Knieszowskiego (6 grzywien sądowi per medium i areszt "
            "do zaspokojenia). 'Sub eodem actu': początek ugody ławnika Adama Radła z Bartłomiejem Kiliankiem (cd. na skanie #468)."
        ),
        "kwoty_i_podatki": "6 grzywien (kara zaoczna)",
        "transkrypcja": (
            "...kontrobował y rzetelnie sumieniem poprawił według Dekretu y czysty został ponieważ na tego Macieia "
            "Bogusławskiego nic się nie pokazało w ktory materyi sław: Woyciech popirał sprawę y do prawa namawiał, "
            "y tak kłutnia poszła sław: tego Woyciecha Waska y Zofii Kurowey, w ktorey materyi maiąc krzywdę qtem "
            "atq[ue] qtem manifestant[ur] et protestan[tur].\n"
            "Sub eodem actu.\n"
            "Ponieważ uczciwy Walenty Jargiel nie stanął za pozwem sław: Szymona Knieszowskiego ŁK: ktory był "
            "pozwany razy zakrotnym pozwem nie stanął więc pro inobedyencia Contumax zostaie zaczem sąd nasz za "
            "nieposłuszeństwo Prawa party naznacza grzywien 6. sądowi per medium y puty nie spuszczony będzie więzienia "
            "puki stronę y sąd nie uspokoy.\n"
            "Sub eodem actu.\n"
            "Maiąc między sobą sprawę sław: Adam Radeł ŁK: z uczciwym Bartłomiejem Kiliankiem strony statków pozostałych..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 468,
        "pagina": "fol. 230v",
        "data_rok": "1760 (23 X)",
        "osoby_i_podmioty": (
            "Adam Radło [Adam Radeł] (ławnik, strona ugody, znak krzyża); "
            "Bartłomiej Kilianek (strona ugody, znak krzyża); "
            "Marcin Madeyczyk [nieboszczyk Marcin Madeyczyk] (wzmiankowany); "
            "Łukasz Knieszowski (burmistrz kraśnicki, przy ugodzie); "
            "Szymon Knieszowski (ławnik kraśnicki, przy ugodzie i manifestant); "
            "Walenty Jorgiel [Walenty Jargiel] (wzmiankowany); "
            "Jorgielowa [żona Walentego Jargiela] (pozwana o obrazę sądu)"
        ),
        "kategoria": "Ugoda i manifestacja",
        "opis_sprawy": (
            "Dokończenie ugody między ławnikiem Adamem Radłem (+) a Bartłomiejem Kiliankiem (+) o ruchomości po ś.p. "
            "Marcinie Madeyczyku (Radło wziął za ostatki 2 złt 15 gr, wadium dwoje 14 grzywien i 2 niedziele wieży), "
            "przy burmistrzu Łukaszu Knieszowskim i ławniku Szymonie Knieszowskim. 'Sub eodem actu': początek manifestacji "
            "ławnika Szymona Knieszowskiego przeciwko Walentemu Jargielowi i jego żonie, która obraziła sąd (cd. na skanie #469)."
        ),
        "kwoty_i_podatki": "2 złt 15 gr (ugoda za ostatki); 28 grzywien (dwoje czternaście wadium)",
        "transkrypcja": (
            "...pozostałych po śmierci nieboszczyka Marcina Madeyczyka, więc sław: Adamowi Radłowi uczciwego "
            "Bartłomieia Kilianka z żoną jego w wiecznem kłutnie ponieważ sław: Adam Radeł wziął za ostatki złot 2 "
            "gro 15. y tak się zgodzili obie strony jako żadna strona ni ma pretensyi sub vadio grzywien dwoie "
            "czternaście y wieży niedziel dwie na co dla lepszey wiary y uwagi jako nie umieiący pisać znakiem "
            "krzyża świętego utwierdzaią y podpisuią się.\n"
            "Adam Radeł (+), Bartłomiey Kilianek (+).\n"
            "Działo się ta zgoda przy sław: mężach Łukaszu Knieszowskim B:K: Szymonie Knieszowskim ŁK:\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter sław: Szymon Knieszowski ŁK: solennie y iak "
            "naysolenniey manifestował przeciwko uczciw: Jargiela y żony jego ktora przyszedłszy do sądu naszego "
            "śmiała mówić że nie stanie moy mąż bo ni ma czasu do tych łychmanów, w ktorey..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 469,
        "pagina": "fol. 231r (przekr. 230)",
        "data_rok": "1760 (23 X)",
        "osoby_i_podmioty": (
            "Szymon Knieszowski (ławnik, manifestant); "
            "Jorgielowa [żona Walentego Jargiela] (pozwana); "
            "Walenty Jorgiel [Walenty Jargiel] (mąż); "
            "Bartłomiej Kilianek (PK, nabywca); "
            "Grzegorz Jardzik (sąsiad miedzy); "
            "Startek [Startek / Starobrat?] (sąsiad miedzy); "
            "Łukasz Knieszowski (burmistrz kraśnicki); "
            "Grzegorz Pilaszkiewicz (prezydent); "
            "Antoni Suliczyński (ławnik); "
            "Antoni Pilaszkiewicz (ławnik); "
            "Franciszek Barankiewicz (ławnik)"
        ),
        "kategoria": "Manifestacja i intromisja",
        "opis_sprawy": (
            "Dokończenie manifestacji Szymona Knieszowskiego w obronie honoru całego sądu przeciwko żonie Walentego "
            "Jargiela ('ej y ty taki', 'dziada nie zaprzysz'). 'Sub eodem actu': intromisja Bartłomieja Kilianka P.K. "
            "do półsznurka na Rokicinie kupionego za 24 złt z kosztami (między miedzami Grzegorza Jardzika i Startka), "
            "przy burmistrzu Łukaszu Knieszowskim, prezydencie Grzegorzu Pilaszkiewiczu oraz ławnikach Antonim Suliczyńskim, "
            "Antonim Pilaszkiewiczu, Szymonie Knieszowskim i Franciszku Barankiewiczu."
        ),
        "kwoty_i_podatki": "24 złt (cena półsznurka z kosztami)",
        "transkrypcja": (
            "...racyi manifestant mowiąc o cały urząd dla tey racyi manifest uczynił o dyshonor Urzędu całego sędziów "
            "y o swoy ponieważ manifestant ludźmi oświadczył się na ten czas będącemi y pytał się czy ja taki to jest "
            "żony Walentego Jargiela, a ona odpowiedziała ej y ty taki, a manifestant z niomo się samo oświadczył "
            "mowiąc do niey żebyś się tego nie zaparła a ona odpowiedziała dziada nie zaprzysz, w ktorey materyi "
            "manifestant uimuiąc się o honor całego y magistratu y sądu qtem atq[ue] qtem manifestat[ur] et protestat[ur].\n"
            "Sub eodem actu.\n"
            "Jntromissya wyprowadzona przez uczciwego Bartłomieia Kilianka PK: krasni: ktory wyprowadził jntromissyą "
            "do pół sznurka na rokicinie ktoren pół sznurek leży między miedzami z jednej strony uczciwego Grzegorza "
            "Jardzika z drugiey strony uczciwego Startka PK: ktoren pół sznurek kupiony wiecznemi czasy za sumę złot "
            "24 y z kosztami, na tey jntromissyi byli sław: mężowie Łukasz Knieszowski B:K: Grzegorz Pilaszkiewicz "
            "Prezyd: na ten czas, Antoni Suliczyński, Antoni Pilaszkiewicz, Szymon Knieszowski, Fran: Barankiewicz ŁK:"
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 470,
        "pagina": "fol. 231v",
        "data_rok": "1760 (27 X)",
        "osoby_i_podmioty": (
            "Szymon Knieszowski (ławnik, manifestant); "
            "Walenty Jorgiel [Walenty Jargiel] (MK, pozwany); "
            "Jorgielowa [żona Walentego Jargiela] (pozwana o znieważenie urzędu)"
        ),
        "kategoria": "Manifestacja",
        "opis_sprawy": (
            "Sesja z 27 X 1760 r. (Feria 2da ante Festum SS. Symonis et Judae): manifestacja ławnika Szymona Knieszowskiego "
            "przeciwko Walentemu Jargielowi M.K. i jego żonie, która w izbie sądowej lżyła go słowami 'ty łotrze' i "
            "'ty szczekaczu' (cd. na skanie #471)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Cras: Ferya Secunda ante Festum SS. Symonis et Judae 1760 anno.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter sław: Szymon Knieszowski ŁK: solennie y iak "
            "naysolenniey manifestował się y protestował przeciwko uczciw: Walen: Jargiela Skarusa MK: y żony jego, "
            "ktory zapomniawszy Boiaźni Pana Boga y miłości Bliźniego, tudzież o Prawie ktory jest wielkiemi zaostrzone "
            "karaniami manifestanta Jn izba Judicyi żona Walen: Jargiela przyszedłszy mówiła manifestantowi te słowa "
            "słyszysz ty czego tym za mego poniewirasz ty łotrze, a gdy manifestant odpowiedział przepraszam do "
            "sprawiedliwości nie winney racyi aby mnie zaco łotrem zwać ma, a ona Walen: Jargiela stoiąc w sądowy "
            "izbie pyta się manifestant zaco mnie dyffamuiesz a ona odpowiedziała track szczekasze, w tym manifestant "
            "stanowszy..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 471,
        "pagina": "fol. 232r (przekr. 231)",
        "data_rok": "1760 (27 X)",
        "osoby_i_podmioty": (
            "Szymon Knieszowski (manifestant); "
            "Walenty Jorgiel [Walenty Jargiel] (pozwany); "
            "Wojciech Ziemba (PK, manifestant); "
            "Matyasz Piotrowczyk (pozwany); "
            "Grymkowa wdowa (dawna posiadaczka kwatery)"
        ),
        "kategoria": "Manifestacje",
        "opis_sprawy": (
            "Dokończenie manifestacji Szymona Knieszowskiego przeciw Walentemu Jargielowi (nie stawił się mimo wezwań, "
            "narażając na kondemnatę i koszty). 'Sub eodem actu': manifestacja Wojciecha Ziemby P.K. przeciwko "
            "Matyaszowi Piotrowczykowi o kwaterę pola po Grymkowej wdowie, którą miał dobrowolnie obsiać, a pozwany "
            "zwodzi go i gra na zwłokę."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...do sprawy zdawszy pozw: do kondemnaty a na fety Jargiel nie stanął y winnie sił sobie drogę do "
            "alkoharnu w ktorey materyi manifestant maiąc tak wielką krzywdę, y na prawne koszta się spenduie "
            "ponieważ nie stawał do prawa zosławszy pozwany, qtem atq[ue] qtem manifestat[ur] et protestat[ur].\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter uczciwy Woyciech Ziemba PK: solennie y iak "
            "naysolenniey manifestował się y protestował przeciwko uczci: Maty: Piotrow: ktory zapomniawszy Boiaźni "
            "Pana Boga y miłości Bliźniego śmiał manifestantowi mówić z strony kwatery pola, Grymkowy wdowy ktora "
            "ta wdowa puściła dobrowolnie manifestantowi, a manifestant pytał się jeżeli będziesz siał, a Matyasz "
            "Piotrowczyk odpowiedział że tak się dorobisz jako y ja ponieważ gardymem poszedł, o ktory materyi "
            "manifestant qtem atq[ue] qtem manifest[atur] et protest[atur]."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 472,
        "pagina": "fol. 232v",
        "data_rok": "1760 (27 X)",
        "osoby_i_podmioty": (
            "Józef Kaliszyński (magister kunsztu mularskiego, manifestant); "
            "Paweł Suski (MK, pozwany); "
            "Kazimierz Deryk (MK, aktor); "
            "Michał Twardziak (pracowity na gruncie miejskim, pozwany)"
        ),
        "kategoria": "Manifestacja i sprawa o zniesławienie",
        "opis_sprawy": (
            "Sesja z 27 X 1760 r. (Feria 2da ante Festum SS. Omnium): manifestacja Józefa Kaliszyńskiego, magistra "
            "kunsztu mularskiego, przeciwko Pawłowi Suskiemu M.K. o zaczepkę na rynku i wyzwiska ('szelmo, bestyo'). "
            "'Sub eodem actu': początek sprawy Kazimierza Deryka M.K. przeciwko pracowitemu Michałowi Twardziakowi "
            "(cd. na skanie #473)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Crasn: Ferya Secunda ante Festum SS. Omnium proxima 1760 anno.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter uczciwy Jozef Kaliszyński kunsztu mularskiego "
            "Magister solen: y iak naysol: manifestował się y protestował przeciwko uczciwego Pawła Suskiego MK: ktory "
            "zapomniawszy Boiaźni Pana Boga y miłości Bliźniego manifestanta napotkawszy na rynku naprzód mowił nie "
            "powinieneś panie moiey robić a manifestant odpowiedział pokaż mi sąda a zaraz Paweł Suski począł "
            "manifestanta niegodziwemi lżyć słowami mówiąc ty szelmo, bestyo, ty wermiesz kryjmy o ktory krzywdę "
            "swoią manifestant jako naysolen: qtem atq[ue] qtem manifestat[ur] et protestat[ur].\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Kazim: Deryka MK: aktora sprawy osobiscie iedney, a pozwanego pracowitego Michała..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 473,
        "pagina": "fol. 233r (przekr. 232)",
        "data_rok": "1760 (27 X)",
        "osoby_i_podmioty": (
            "Michał Twardziak (pracowity na gruncie miejskim, pozwany); "
            "Kazimierz Deryk (MK, aktor); "
            "Matyasz Fruga (wzmiankowany); "
            "Jan Szubertowski (ławnik kraśnicki, pan parobka)"
        ),
        "kategoria": "Dekret",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie Kazimierza Deryka M.K. przeciwko pracowitemu Michałowi Twardziakowi o "
            "bezpodstawne posądzenie o złodziejstwo (z powołaniem na Matyasza Frugę i parobka ławnika Jana Szubertowskiego): "
            "pozwany ma zapłacić 1 grzywnę sądowi per medium, odsiedzieć 4 dni w więzieniu oraz przeprosić aktora i cały "
            "cech (cd. na skanie #474)."
        ),
        "kwoty_i_podatki": "1 grzywna (kara sądowa)",
        "transkrypcja": (
            "...Twardziaka ktory mieszka na gruncie Mieyskim, y do tego nie jest przysięgły Miastu osobiscie z drugiey, "
            "a to racyone zadania złodzieystwa aktorowi od pozwanego ktoren ratonem wyzewał przed uczciwym Matyaszem "
            "Frugą, ktoren toż samo przed tutejszym urzędem naszym zeznał że mi pozwany w domu moim powiadał, y toż "
            "samo pozwany aktora nie winnie do kalumnii przyprowadził y do nie winnych kosztów, y nie słuszney "
            "wexy. Ponieważ Prawo uczy Pana Boga jeżeli nie widzisz nie świadcz, lubo słyszał od Parobka sław: Jana "
            "Szubertowskiego nie powinien wierzyć y aktorowi nie dowiódł, a do tego był aresztowany w cechu y przez "
            "kilka dni nie robił rzemiosła. Sąd ninieyszy obopulny schiliwszy się do sprawiedliwości nakazuie ażeby "
            "pozwany pro inobedientia wexy y nie słuszne zadanie złodzieystwa ktoregoż nie dowiódł aktorowi ma dać za "
            "to grzywnę 1. sądowi przez połowę y cztery dni dwie siedzieć będzie, lubo by powinien być karany "
            "pozwany na środku rynku, ale sąd nasz sprawiedliwy y miłosierny pozwanemu daruie a na potym upomina sąd nasz..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 474,
        "pagina": "fol. 233v",
        "data_rok": "1760 (27 X)",
        "osoby_i_podmioty": (
            "Michał Twardziak (pozwany); "
            "Kazimierz Deryk (aktor); "
            "Matyasz Fruga (upomniany); "
            "Józef Kaliszyński (magister mularski, aktor); "
            "Paweł Fruga (pozwany); "
            "Wojciech Ziemba (PK, aktor)"
        ),
        "kategoria": "Dekret i dylacja",
        "opis_sprawy": (
            "Dokończenie dekretu Kazimierza Deryka z Michałem Twardziakiem (przeproszenie cechu i aktora, więzienie do "
            "zaspokojenia; upomnienie Matyasza Frugi). 'Sub eodem actu': sprawa Józefa Kaliszyńskiego, magistra kunsztu "
            "mularskiego, przeciwko Pawłowi Frudze o kalumnię — dylacja do piątku na świadków. Na dole początek sprawy "
            "Wojciecha Ziemby P.K. przeciwko Matyaszowi Piotrowczykowi (cd. na skanie #475)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...żeby pozwany nie znieważał y do tego cały cech y aktora przeprosić powinien, a uczciwy Matyasz Fruga "
            "na potym takich baśni nie powinien rozsiewać pod wielką karą, po przeczytanym Dekrecie pozwany ma puść "
            "na więzienie y puty siedzieć będzie pukiey według Dekretu nie uczyni, salwę zaś zostawia się pozwanemu "
            "ażeby się upominał u tego o ktorym wie o tym zlecenie.\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Jozefa Kaliszyńskiego kunsztu Mularskiego Magistra aktora sprawy osobiscie iedney, "
            "a pozwanego uczciwego Pawła Frugi osobiscie z drugiey, a to racyone kalumnii aktora od pozwanego, jako "
            "się aktor skarżył przed sądem naszym, a pozwany odwiódł się na świadków sąd nasz ninieyszy obopulny daie "
            "Dylacyą do piąntku następuiącego ażeby obie strony tak na dowód jako na odwód stawać powinni y obie "
            "strony bez pozwu stawać a dopiero po wysłuchanych inkwizycyach surowa sądu naszego nastąpi Egzekucya.\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Woyciecha..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 475,
        "pagina": "fol. 234r (przekr. 233)",
        "data_rok": "1760 (27 X)",
        "osoby_i_podmioty": (
            "Wojciech Ziemba (PK, aktor); "
            "Matyasz Piotrowczyk (pozwany); "
            "Anna Krzanowska (wdowa, aktorka); "
            "Marcinowa Morelowa (wdowa, pozwana); "
            "Franciszek Dziad (sprzedający wieprzka); "
            "Franciszkowa Dziadowa (wzmiankowana)"
        ),
        "kategoria": "Dylacja i dekret",
        "opis_sprawy": (
            "Dokończenie dylacji w sprawie Wojciecha Ziemby P.K. przeciwko Matyaszowi Piotrowczykowi o kwaterę pola "
            "Grymkowską. 'Sub eodem actu': sprawa Anny Krzanowskiej wdowy przeciwko Marcinowej Morelowej wdowie o "
            "podkupienie wieprzka u Franciszka Dziada za 23 złt 18 gr — sąd orzeka, że wieprzek zostaje przy pozwanej, "
            "ponieważ każdy ma prawo wolnej sprzedaży, a aktorka może dochodzić zwrotu pieniędzy u Dziada (cd. na skanie #476)."
        ),
        "kwoty_i_podatki": "23 złt 18 gr (cena wieprzka)",
        "transkrypcja": (
            "...Woyciecha Ziembi PK: aktora sprawy osobiscie iedney, a pozwanego uczciwego Matyasza Piotrowczyka "
            "osobiscie z drugiey, a to racyone kwatery pola nazwany Grymkowskiey ktorą aktor zasiał, lecz sąd nasz "
            "obopulny uważywszy między stronami kontrowersyą a że aktor przed sądem naszym exkurował się że mi "
            "pozwany pozwolił, więc dla tey racyi sąd nasz daie dylacyą do piąntku następuiącego, y obie strony z "
            "lepszemi stawać powinni dokumentami bez pozwu.\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwey Anny Krzanowskiey wdowy aktorki sprawy osobiscie iedney, a pozwaney sław: "
            "Marcinowey Morelowy wdowy osobiscie z drugiey, a to racyone podkupienia wieprzka u Franciszka Dziada, "
            "y tego wieprzka aktorka stargowała za złot 23 y gr 18. syn aktorki opowiedział że wam oddamy pieniądze "
            "mowiąc do Fran: Dziadowey, z tey racyi sław: Marcinowa Morelowa przedaiąc mowiąc że ja sobie ważę, "
            "sąd nasz obopulny schiliwszy się do sprawiedliwości tak deciduie ażeby pozwana lubo wydała rzecz że "
            "nikt nie powinien podkupować ma dać sądowi grzywien... y wieprzek przy pozwaney zostać powinien, "
            "salwę zaś zostawia się do Dziada ażeby sobie aktorka rekurowała a teraz... pieniędzy sobie osobno..."
        ),
        "link_swa": SWA_URL,
    },
]

out_path = "/home/ubuntu/workspace/Gen/main_data_j37_part19.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)
print(f"Zapisano {len(records)} rekordów do {out_path}")
