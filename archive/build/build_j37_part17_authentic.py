import json

SWA_URL = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 401,
        "pagina": "fol. 197r (przekr. 196)",
        "data_rok": "1760 (24 IX)",
        "osoby_i_podmioty": (
            "Walenty Zalewski [Walenty Zaliwski] (dzierżawca folwarku XX Franciszkanów Zawichojskich, aktor); "
            "XX Franciszkanie Zawichojscy [Franciszkanie Zawichojscy] (właściciele folwarku); "
            "Wojciech Potokowicz (pozwany); "
            "Jan Łopata (pozwany); "
            "Matyasz Witek (pozwany); "
            "Józef Gąska (pozwany); "
            "Józef Witecki [Józef Witecka] (pozwany); "
            "Pan Witecki [Pan Witecka] (pozwany); "
            "Słomkowska wdowa (pozwana); "
            "Benedykt Kawka (pozwany); "
            "Walenty Biegaj (pozwany)"
        ),
        "kategoria": "Sprawa o szkodę polową",
        "opis_sprawy": (
            "Sprawa szlachetnie urodzonego Walentego Zaliwskiego [Zalewskiego], dzierżawcy folwarku XX Franciszkanów "
            "Zawichojskich, przeciwko Wojciechowi Potokowiczowi, Janowi Łopacie, Matyaszowi Witkowi, Józefowi Gąsce, "
            "Józefowi i Panu Witeckim, Słomkowskiej wdowie, Benedyktowi Kawce i Walentemu Biegajowi o szkodę w owsie "
            "(1 kopa i 30 snopów według wizji); ponieważ Walenty Biegaj cytował wcześniej innych pozwanych, odpowiadają "
            "Józef Gąska i Walenty Biegaj (cd. na skanie #402)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "W sprawie przez Slachetnie urodzonego Jgomości Pana Zaliwskiego Dzierżawcy folwarku Wielebnych Xięży "
            "Franciszkanów Zawichoyskich, Slachetnie urodzonego aktora sprawy iedney osobiscie iedney, a pozwanych "
            "Sławet: Woyciecha Potokowicza, uczciwych Jana Łopaty, Matyasza Witka, Jozefa Gąski, Jozefa Witecka, "
            "Pana Witecka, Słomkowski wdowy, Benedykta Kawki, Walentego Biegaya osobiscie z drugiey, a to racyone "
            "szkody w owsie znaczney iako wizya urzędna świadczy że iest kopa y snopów 30. o którą szkodę slachetnie "
            "urodzony aktor skarżył się, y pozwanego Walentego Biegaya cytował za woyty wyrażonych pozwanych, "
            "ktoren to za wszystkich odpowiadać musiał, także y uczciwy Jozef Gąska. Sąd nasz ninieyszy obopulny "
            "schiliwszy się do sprawiedliwości, nakazuie, ażeby pozwani pomiłowawszy się między sobą tę szkodę "
            "gwałtowną nadgrodzili, za prawne..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 402,
        "pagina": "fol. 197v",
        "data_rok": "1760 (24 IX)",
        "osoby_i_podmioty": (
            "Walenty Zalewski [Walenty Zaliwski] (aktor); "
            "Józef Gąska (pozwany); "
            "Walenty Biegaj (pozwany); "
            "Antoni Łypa (wskazany do regresu); "
            "Antoni Witek (wskazany do regresu); "
            "Michał Zdybł (wskazany do regresu); "
            "Grzegorz Jardzik (PK, aktor); "
            "Antoni Tokarz (pozwany); "
            "Wojciech Tokarz (pozwany); "
            "Bartłomiej Kilianek (brat rodzony, pozwany); "
            "Piotr Kilianek (brat rodzony, pozwany)"
        ),
        "kategoria": "Dekret i sprawa gruntowa",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie Walentego Zalewskiego: Józef Gąska i Walenty Biegaj mają zapłacić aktorowi "
            "5 grzywien, sądowi per medium, przeprosić i iść do dobrowolnego więzienia do zaspokojenia (z zachowaniem "
            "regresu do Antoniego Łypy, Antoniego Witka i Michała Zdybła). 'Sub eodem actu': sprawa Grzegorza Jardzika "
            "P.K. przeciwko Antoniemu i Wojciechowi Tokarzom oraz braciom Bartłomiejowi i Piotrowi Kiliankom o aresztowanie "
            "kwatery pola zwanej Madeyczykowską (cd. na skanie #403)."
        ),
        "kwoty_i_podatki": "5 grzywien (kara aktorowi i sądowi)",
        "transkrypcja": (
            "...prawne zaś koszta, y omieszkanie czasu maią dać slachetnie urodzonemu aktorowi grzywien pięć sądowi "
            "per medium y solennie uczynić powinni deprekacyą instantanee, fscipierat sąd uczciwych Jozefa Gąski y "
            "Walentego Biegaya, że się endowali na terminy prawne, salwę zaś zostawia się pozwanym na dalszy czas, "
            "to jest do uczciwych Antoniego Łypy, Antoniego Witka, Michała Zdybła, ażeby sobie przez prawo rekurowali, "
            "po przeczytanym Dekrecie pozwani maią puść na dobrowolne więzienie y puty siedzieć będą pukiey slachetnie "
            "urodzonego aktora nie uspokoią, także y sąd, obie strony tym Dekretem kontentowali się.\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Grzegorza Jardzika PK: aktora sprawy osobiscie iedney, a pozwanych sławet: "
            "Antoniego Tokarza, Woyciecha Tokarza, Bartłomieia y Piotra Kilianków braci rodzonych ktorzy to aresztowali "
            "kwaterę pola nazwaną Madeyczykowską, o ktorą się teraź upominałą, sąd nasz obopulny zważywszy..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 403,
        "pagina": "fol. 198r (przekr. 197)",
        "data_rok": "1760 (24 IX i 25 IX)",
        "osoby_i_podmioty": (
            "Grzegorz Jardzik (PK, aktor); "
            "Bartłomiej Kilianek (PK, pozwany); "
            "Piotr Kilianek (PK, pozwany); "
            "Marcin Madeyczyk [ś.p. Marcin Madeyczyk] (wzmiankowany dawny posiadacz ćwierci)"
        ),
        "kategoria": "Dylacja i sprawa gruntowa",
        "opis_sprawy": (
            "Dokończenie dylacji w sprawie Grzegorza Jardzika z Kiliankami do piątku na przedstawienie dokumentów. "
            "Nowa sesja: Feria 5ta ante Festum S. Michaelis Archangeli (25 IX 1760 r.) — sprawa Grzegorza Jardzika "
            "przeciwko Bartłomiejowi i Piotrowi Kiliankom P.K. o ćwierć pola zwaną Madeyczykowską po ś.p. Marcinie "
            "Madeyczyku (cd. na skanie #404)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...wszelkie circumstancie daie dylacyą do piąntku następuiącego, a osobliwie Kiliankowie dokumenta "
            "przez Reverendo sądowi naszemu produkowali, z lepszemi bez pozwu stawali Dokumentami, a dopiero sądu "
            "naszego według uwagi surowa nastąpi Egzekucya.\n"
            "Actum Coram Officyo Advocatiali et Scabinali Consulari Jurato Crasni: Ferya 5ta Ante Festum Sancti "
            "Michaelis Archangeli proxima 1760 anno.\n"
            "W sprawie przez uczciwego Grzegorza Jardzika PK: aktora sprawy osobiscie iedney, a pozwanych uczciwych "
            "Bartłomieia y Piotra Kilianków PK: osobiscie z drugiey, a to racyone ćwierci nazwany Madeyczykowskiey "
            "ś.p. Marcina Madeyczyka, o ktorą ćwierć pozwani przez areszt urzędny upominałą się, Lecz pozwani żadney "
            "jnformacyi nie uczynili ani żadnych Dokumentów sądowi naszemu nie pokazali, y do tego żadnych Dokumentów "
            "sądowi naszemu nie pokazali, a że sąd nasz obopulny od pozwanych..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 404,
        "pagina": "fol. 198v",
        "data_rok": "1760 (25 IX i 1 X)",
        "osoby_i_podmioty": (
            "Grzegorz Jardzik (aktor); "
            "Bartłomiej Kilianek (pozwany); "
            "Piotr Kilianek (pozwany); "
            "Antoni Panek (PK, manifestant)"
        ),
        "kategoria": "Dylacja i manifestacja",
        "opis_sprawy": (
            "Dokończenie dylacji w sprawie Grzegorza Jardzika z Kiliankami (strony mają obrać po dwóch sąsiadów/przyjaciół "
            "do zgody przed piątkiem). Nowa sesja: Feria 4ta ante Festum S. Francisci (1 X 1760 r.) — początek manifestacji "
            "Antoniego Panka P.K. (cd. na skanie #405)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...nima dobrey jnformacyi y do tego tak aktor rea pars, jako y pozwany na dokumenta się odwołali y przed "
            "sądem naszym rzetelnie do dowodu odwoiedli się. Więc sąd nasz obopulny schiliwszy się do Sprawiedliwości "
            "nakazuie Dylacyą do piątku następuiącego, że ta sprawa gruntowa nie może być skwapliwa ani sądzona, "
            "więc z tey racyi sąd pod kodylacyą zdaie na przyiaciół, ażeby wziąwszy sobie po dwóch sąsiadów lub "
            "innych iak sami uważą między stronami uczynili zgodę, a in quantum by przyiaciele nie zgodzili, bez "
            "pozwu na termin następuiący stawać powinni, y dopiero sądu naszego surowa według Prawa Maydeburskiego "
            "nastąpi Egzekucya y finalny Dekret nastąpi.\n"
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Crasni: Ferya 4ta ante Festum Sancti Francisci 1760 anno.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter uczciwy Antoni Panek PK: solennie..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 405,
        "pagina": "fol. 199r (przekr. 198)",
        "data_rok": "1760 (1 X)",
        "osoby_i_podmioty": (
            "Antoni Panek (PK, manifestant); "
            "Józef Koza (pozwany); "
            "Małgorzata Kozina [żona Józefa Kozy] (pozwana o zniewagę matki Panka); "
            "Pankowa [matka Antoniego Panka] (poszkodowana); "
            "Łukasz Biegaj (świadek z przedmieścia Zarzyc); "
            "Wojciech Łypa (świadek z przedmieścia Zarzyc); "
            "Andrzej Ryman (świadek)"
        ),
        "kategoria": "Manifestacja",
        "opis_sprawy": (
            "Dokończenie manifestacji Antoniego Panka przeciwko Józefowi Kozie i jego żonie, którzy znieważali matkę "
            "i żonę manifestanta ('ty kurwo, bestio'), a żona Kozy zdarła matce Panka czepek i chustkę; świadkowie: "
            "Łukasz Biegaj i Wojciech Łypa z przedmieścia Zarzyc oraz Andrzej Ryman (cd. na skanie #406)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "y iak naysolenniey manifestował się y protestował przeciw uczciwego Jozefa Kozy ktory zapomniawszy Boiaźni "
            "Pana Boga y Miłości Bliźniego, manifestanta naprzód temi słowy nakarmił twoia matka nie podściwa, tudzież "
            "żonie wyżey wyrażonego Jozefa Kozy, manifestanta matce czepek zdarła żona Jozefa Kozy rzędziwszy żniwy "
            "Pańskiey, zdarła czepiec y chustkę y do siebie wzięła, y żona Jozefa Kozy matkę manifestanta łajała y "
            "publikowała temi słowy ty kurwo, bestio na mieście publikowano ciebie, y do tego manifestantowi mówił "
            "te słowa ia ciebie nie aprechenduię y jinemi niegodziwemi słowy łajał, y do tego urząd zwierzchność "
            "posponował, że ia zwierzchności nie aprechenduię ani stawać będę do sądu Woytowskiego, w ktorey racyi "
            "manifestant oświadczywszy się ludźmi naprzód Łukaszem Biegay wyżey z miasta, y Woyciechem Łypą z "
            "przedmieścia Zarzyca y Andrzeiem..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 406,
        "pagina": "fol. 199v",
        "data_rok": "1760 (1 X)",
        "osoby_i_podmioty": (
            "Andrzej Ryman (świadek); "
            "Antoni Panek (manifestant); "
            "Jan Wójcik [Jan Woycik] (obdukowany); "
            "Franciszek zięć Marcina Zdybła [Franciszek] (sprawca pobicia); "
            "Marcin Zdybł (teść Franciszka); "
            "Antoni Pilaszkiewicz (ławnik kraśnicki, świadek obdukcji); "
            "Adam Radło [Adam Radeł] (ławnik kraśnicki, świadek obdukcji)"
        ),
        "kategoria": "Manifestacja i obdukcja",
        "opis_sprawy": (
            "Dokończenie manifestacji Antoniego Panka. 'Sub eodem actu': obdukcja Jana Wójcika (krwawa rana nad uchem "
            "i koło skroni na półtrzecia członka, wyrwane włosy na środku głowy, krew z nosa, bity kołami, zakrwawiona "
            "suknia i koszula); winą obarcza Franciszka, zięcia Marcina Zdybła; obecni ławnicy Antoni Pilaszkiewicz i Adam Radło."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...Rymanowy [Rymanem] przedmie: o ktorą krzywdę swoią manifestant jako naysolenniey manifestuie się y protestuie.\n"
            "Sub eodem actu.\n"
            "Obdukcya uczciwego Jana Woycika ktory przyszedłszy do urzędu naszego prezentował rany swoie krwawe sine, "
            "y zapuchłe, naprzód na lewey stronie nad uchem niżey skroni rana krwawa syna y zapuchła długością na pół "
            "trzecia członka, szerokością na ieden członek, na środku głowy włosy wyrwane jako y włosy świadczą, "
            "tudzież y z nosa krew zasta, także y kołami był bity, do tego suknia była skrwawiona y koszula, winę daie "
            "Fran: zięciowi Marcina Zdybła, przy tey obdukcyi byli sław: Mężowie Antoni Pilaszkiewicz Adam Radeł."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 407,
        "pagina": "fol. 200r (przekr. 199)",
        "data_rok": "1760 (1 X)",
        "osoby_i_podmioty": (
            "Chaim Moszkowicz [Haimo Moszkowicz] (starozakonny obywatel kraśnicki, manifestant); "
            "Stanisław Stolarz (komornik na Marszałkowskiem, pozwany)"
        ),
        "kategoria": "Manifestacja",
        "opis_sprawy": (
            "Manifestacja starozakonnego Chaima Moszkowicza, obywatela kraśnickiego, przeciwko Stanisławowi Stolarzowi "
            "mieszkającemu na Marszałkowskiem: gdy manifestant szukał odpustu łaski Bożej w domostwie Marszałkowskiem, "
            "Stolarz pobił go po twarzy, nazwał złodziejem i zdarł z niego żupan (cd. na skanie #408)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter Starozakonny Haimo Moszkowicz obywatel krasnicki "
            "solennie y iak naysolenniey manifestował się y protestował się przeciw Stanisławowi Stolarzowi ktory "
            "mieszka na Marszałkowskiem, o to jako Manifestant szukając odpustu łaski Bożey, w domostwie marszałkowskiem "
            "chliwie nie zaporonym, więc wypadłszy komornik wyżey wyrażony manifestanta obdarł żupy, y nie kontentuiąc "
            "się tym uderzył Manifestanta kilka razy w gębę y zadał mu złodzieystwo y kaftan porwawszy manifestanta "
            "rozdał, o ktorą krzywdę swoią qtem atq[ue] manifest[atur] et protest[atur]..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 408,
        "pagina": "fol. 200v",
        "data_rok": "1760 (1 X)",
        "osoby_i_podmioty": (
            "Chaim Moszkowicz (manifestant); "
            "Stanisław Stolarz (pozwany); "
            "Jan Wójcik [Jan Woycik] (PK, manifestant); "
            "Franciszek zięć Marcina Zdybła [Franciszek] (pozwany); "
            "Franciszek Olszewski (PK, obdukowany)"
        ),
        "kategoria": "Manifestacja i obdukcja",
        "opis_sprawy": (
            "Dokończenie manifestacji Chaima Moszkowicza (zdarty żupan z futrem i zagubione pieniądze). 'Sub eodem actu': "
            "manifestacja Jana Wójcika P.K. przeciwko Franciszkowi, zięciowi Marcina Zdybła, który go na drodze pobił "
            "i zastąpił mu drogę. Poniżej początek obdukcji Franciszka Olszewskiego P.K. (cd. na skanie #409)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "y do tego do Manifestanta do sieki porwał się, jak z manifestanta żupę zdarł z futrem, w ten czas rozsypały "
            "pieniądze y zginęły.\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter uczciwy Jan Woycik PK: solennie y iak naysolenniey "
            "manifestował się y protestował, przeciwko uczciwego Franciszka zięcia Marcina Zdybła PK: ktory zapomniawszy "
            "Boiaźni Pana Boga y Miłości Bliźniego, tudzież zapomniawszy o rygorze Prawa, manifestanta na drodze był "
            "zbił y w niwecz obrócił, y na drodze zastąpił więc z tey racyi manifestant maiąc tak wielką krzywdę, "
            "iako naysolenniey qtem atq[ue] qtem manifestat[ur] et protestat[ur].\n"
            "Sub eodem actu.\n"
            "Obdukcya uczciwego Franciszka Olszewskiego PK ktory przyszedłszy do urzędu naszego prezentował..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 409,
        "pagina": "fol. 201r (przekr. 200)",
        "data_rok": "1760 (1 X)",
        "osoby_i_podmioty": (
            "Franciszek Olszewski (obdukowany); "
            "Jan Wójcik [Jan Woycik] (PK, obwiniony o pobicie); "
            "Grzegorz Jardzik (PK, manifestant); "
            "Antoni Tokarz (dawny rajca, pozwany); "
            "Wojciech Tokarz (pozwany); "
            "Bartłomiej Kilianek (PK, pozwany); "
            "Piotr Kilianek (PK, pozwany)"
        ),
        "kategoria": "Obdukcja i manifestacja",
        "opis_sprawy": (
            "Dokończenie obdukcji Franciszka Olszewskiego (zadrapania krwawe na nosie, skroni, jagodach, brodzie i piersiach; "
            "winą obarcza Jana Wójcika P.K.). 'Sub eodem actu': początek manifestacji Grzegorza Jardzika P.K. przeciwko "
            "dawnemu rajcy Antoniemu Tokarzowi, Wojciechowi Tokarzowi oraz Bartłomiejowi i Piotrowi Kiliankom P.K. "
            "(cd. na skanie #410)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...prezentował rany swoie, naprzód na prawey stronie zadrapań cztery krwawych długością na członku wielkim, "
            "na teyże stronie zadrapań dwa krwawych małych, na drugiey stronie na nosie na głowie y na skroni, "
            "tudzież na jagodach na niży brodzie zadrapań osmy, na brodzie zadrapań krwawych, naprzód jeden na piersi "
            "na członek tudzież dwa na tymże członku, parcianka krwią zbroczona, winę uczciwemu Janowi Woycikowi PK:\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanowszy personaliter uczciwy Grzegorz Jardzik PK: solennie y iak "
            "naysolenniey manifestował się y protestował y manifestował się przeciwko sław: Antoniego Tokarza Dawnego "
            "Raycy y uczciwych Woyciecha Tokarza, Bartłomieia y Piotra Kilianków PK: ktorzy manifestantowi..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 410,
        "pagina": "fol. 201v",
        "data_rok": "1760 (1 X)",
        "osoby_i_podmioty": (
            "Grzegorz Jardzik (manifestant i strona ugody); "
            "Marcin Madeyczyk [ś.p. Marcin Madeyczyk] (szwagier Jardzika, donator); "
            "Antoni Tokarz (dawny rajca, opiekun i rozjemca); "
            "Bartłomiej Kilianek (PK, strona ugody); "
            "Piotr Kilianek (PK, strona ugody); "
            "Bractwo Różańca Świętego Konwentu Kraśnickiego (obdarowane 10 złt)"
        ),
        "kategoria": "Manifestacja i ugoda",
        "opis_sprawy": (
            "Dokończenie manifestacji Grzegorza Jardzika o aresztowanie ćwierci pola pochodzącej z donacji od szwagra "
            "ś.p. Marcina Madeyczyka dla siostry manifestanta. 'Sub eodem actu': ugoda za pośrednictwem Antoniego "
            "Tokarza: Grzegorz Jardzik ma dać 10 złt na Mszę św. i 10 złt do Bractwa Różańcowego, a bracia Kiliankowie "
            "otrzymują po 4 złt (cd. na skanie #411)."
        ),
        "kwoty_i_podatki": "10 złt (na Mszę św.) + 10 złt (Bractwu Różańcowemu) + po 4 złt (Kiliankom)",
        "transkrypcja": (
            "...manifestantowi ćwierć pola aresztowali y w niwecz manifestanta prawnemi kosztami obrócili, ktory "
            "manifestant maiąc do racyą prawdziwą tylko jntromissyi do tey ćwierci nie wyprowadził a osobliwie "
            "nieboszczyka ś.p. Marcina Madeyczyka szwagra manifestanta jako siostrze swoiey własney na kwaterę pola "
            "uczynił donacyą, więc w tey racyi Manifestant maiąc tak wielką krzywdę jako naysolenniey qtem atq[ue] "
            "qtem Manifestat[ur] et protestat[ur].\n"
            "Sub eodem actu.\n"
            "Ponieważ sław: Antoni Tokarz jako opiekun prawdziwy y po śmierci siestrzenicy żadnego nie maiąc sukcesora "
            "jako Letimy sukcessor, a osobliwie uczciwi Bart: y Piotr Kiliankowie PK: maiąc do ćwierci pretensyą, "
            "Lecz żadney jnformacyi sądowi naszemu nie uczynili, w ktorey racyi wyżey wyrażony Antoni Tokarz zgodę "
            "między stronami uczynił, w ten sposób jako Grzegorz Jardzik na Mszę Świętą ma dać złot 10. do Bractwa "
            "Różańcowego złot 10. z połowy zaś łaki powinni..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 411,
        "pagina": "fol. 202r (przekr. 201)",
        "data_rok": "1760 (1 X)",
        "osoby_i_podmioty": (
            "Bartłomiej Kilianek (strona ugody, znak krzyża); "
            "Piotr Kilianek (strona ugody, znak krzyża); "
            "Grzegorz Jardzik (strona ugody, znak krzyża); "
            "Antoni Tokarz (rozjemca i zrzekający się praw, znak krzyża); "
            "Jan Szubertowski (sławetny wójt, świadek ugody); "
            "Antoni Panek (PK, świadek ugody)"
        ),
        "kategoria": "Ugoda i zrzeczenie",
        "opis_sprawy": (
            "Dokończenie ugody: Kiliankowie biorą po 4 złt i pół sznura na Mszę św., a cała ćwierć przypada Grzegorzowi "
            "Jardzikowi; podpisali krzyżykami Bartłomiej Kilianek (+), Piotr Kilianek (+) i Grzegorz Jardzik (+) przy "
            "wójcie Janie Szubertowskim i Antonim Panku P.K. Poniżej osobne zrzeczenie się pretensji do gruntu przez "
            "Antoniego Tokarza (+)."
        ),
        "kwoty_i_podatki": "4 złt + pół sznura (dla Kilianków)",
        "transkrypcja": (
            "...Kiliankowie dać obu braciom na Mszę Świętą złot 4. y pół sznurek: odebrać powinni, ponieważ połowa "
            "należy do Grzegorza Jardzika, grunt zaś cały ćwierć nazwany należeć powinna do Grzegorza Jardzika, "
            "ktorą to zgodę wieczną uczynił wyżey wyrażony Antoni Tokarz, przy sławet: Woycie Janie Szubertowskim, "
            "Antonim Panku PK: jako żadna strona doradney ani potomstwo żadney strony nie maią pretensyi, na co dla "
            "lepszey wiary nie umieiący pisać znakiem krzyża świętego utwierdzaią.\n"
            "Bartłomiey Kilianek (+), Piotr Kilianek (+), Grzegorz Jardzik (+).\n"
            "Sławetny Antoni Tokarz dla lepszey wiary jako sukcesyą ustąpił y zgodę wieczną uczynił że na potym "
            "sukcessorowie do tego gruntu mieć nie będą, dla lepszey wiary jako nie umieiący pisać znakiem krzyża "
            "świętego utwierdza. Antoni Tokarz (+)."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 412,
        "pagina": "fol. 202v",
        "data_rok": "1760 (1 X)",
        "osoby_i_podmioty": (
            "Adam Radło (ławnik kraśnicki, aresztujący i pozwany); "
            "Bartłomiej Kilianek (manifestant); "
            "Piotr Kilianek (manifestant); "
            "Antoni Tokarz (dawny rajca, manifestant); "
            "Mikołaj Nowak (wzmiankowany); "
            "Grzegorz Jardzik (szwagier Adama Radła); "
            "Marcin Madeyczyk [nieboszczyk Marcin Madeyczyk] (wzmiankowany)"
        ),
        "kategoria": "Areszt i manifestacja",
        "opis_sprawy": (
            "Areszt ławnika Adama Radła na grunt, goszczak i krowę według testamentu przeciwko Kiliankom P.K. "
            "'Sub eodem actu': manifestacja dawnego rajcy Antoniego Tokarza oraz braci Bartłomieja i Piotra Kilianków "
            "przeciwko Adamowi Radle Ł.K. o bezprawny areszt gruntu, krowy i rzeczy gospodarskich mimo wcześniejszej "
            "satysfakcji od szwagra jego Grzegorza Jardzika (cd. na skanie #413)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "Areszt przyięty od sław: Adama Radła Ł.K: ktory przyszedłszy do urzędu naszego aresztował grunt, "
            "goszczak y krowę według testamentu przeciwko Kilianków PK:\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter sław: Antoni Tokarz Dawny Rayca y uczciwemi "
            "Bart: y Piotrem Kiliankami solennie y iak naysolen: manifestowali się y protestowali przeciw sław: Adama "
            "Radła ŁK: ktory bez dania racyi areszt położył strony gruntu krowy y konwiku y gospodarskich rzeczy, a do "
            "tego iuż Dekret był z uczciwym Mikołaiem Nowakiem jako satysfakcya stanęła y odebrał od Grzegorza "
            "Jardzika szwagra swego, żony swoiey Marcina Madeyczyka, a żona tegoż nieboszczyka mieszkała w tychże "
            "lat kilka czasów, w lat kilka po śmierci..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 413,
        "pagina": "fol. 203r (przekr. 202)",
        "data_rok": "1760 (1 X)",
        "osoby_i_podmioty": (
            "Antoni Tokarz (dawny rajca, manifestant i pozwany); "
            "Bartłomiej Kilianek (manifestant); "
            "Piotr Kilianek (manifestant); "
            "Adam Radło [Adam Radeł] (ławnik, remanifestant); "
            "Kazimierz Młynarski (pierwszy magister cechu szewskiego, manifestant); "
            "Antoni Okoń (MK, pozwany)"
        ),
        "kategoria": "Manifestacja, remanifestacja i manifestacja cechowa",
        "opis_sprawy": (
            "Dokończenie manifestacji Antoniego Tokarza i Kilianków. 'Sub eodem actu': remanifestacja ławnika Adama "
            "Radła przeciwko Antoniemu Tokarzowi o napastowanie na mieście ('cemuż się o swoje nie upominacie'). "
            "'Sub eodem actu': manifestacja Kazimierza Młynarskiego, pierwszego magistra cechu kunsztu szewskiego, "
            "przeciwko Antoniemu Okoniowi M.K. (cd. na skanie #414)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...w ktorey materyi manifestanci jako naysolenniey qtem atq[ue] qtem manifestant[ur] et protest[antur].\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter sław: Adam Radeł ŁK: solennie y iak naysolen: "
            "remanifestował się y reprotestował przeciwko sław: Antoniego Tokarza Bur: Kras: o to jako manifestantowi "
            "nie posłuszny razy na mieście namawiał y napastował mówiąc te słowa cemuż się o swoie nie upominacie, "
            "więc w tey racyi jako naysolenniey qtem atq[ue] qtem manifestat[ur] et protestat[ur].\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanowszy personaliter uczciwy Kazimierz Młynarski Cechu kunsztu "
            "szewskiego pierwszy magister, solennie y iak naysolenniey manifestował się y protestował przeciwko "
            "Antoniego Okonia MK: ktory zapomniawszy Boiaźni Pana Boga tudzież..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 414,
        "pagina": "fol. 203v",
        "data_rok": "1760 (1 X)",
        "osoby_i_podmioty": (
            "Kazimierz Młynarski (magister cechu szewskiego, manifestant); "
            "Antoni Okoń (pozwany); "
            "Grzegorz Jardzik (PK, nabywca ćwierci); "
            "Wawrzyniec Starobrat (sąsiad miedzy); "
            "Jan Wiatrak (sąsiad miedzy); "
            "Antoni Tokarz (dawny rajca, dający donację); "
            "Bartłomiej Kilianek (PK, dający donację); "
            "Piotr Kilianek (PK, dający donację)"
        ),
        "kategoria": "Manifestacja i intromisja",
        "opis_sprawy": (
            "Dokończenie manifestacji Kazimierza Młynarskiego przeciwko Antoniemu Okoniowi (obelgi 'huncwot, pies, sobaka'). "
            "'Sub eodem actu': intromisja Grzegorza Jardzika P.K. do kupionej ćwierci Madeyczykowskiej (między miedzami "
            "Wawrzyńca Starobrata i Jana Wiatraka) za sumę 110 złt pol. z kosztami, w oparciu o donację Antoniego Tokarza "
            "oraz Bartłomieja i Piotra Kilianków (cd. na skanie #415)."
        ),
        "kwoty_i_podatki": "110 złt pol. (cena ćwierci z kosztami)",
        "transkrypcja": (
            "...tudzież o rygorze Prawa ktore wielkiemy jest zaostrzone karaniami, Manifestanta znieważał ten "
            "Huncwot, pies, sobaka na ktorey manifest: manifestant inkwizycyami dowodzić będzie, o co qtem atq[ue] "
            "qtem manifestat[ur] et protestat[ur].\n"
            "Sub eodem actu.\n"
            "Intromissya wyprowadzona przez uczciwego Grzegorza Jardzika PK: ktory kupił ćwierć nazwaną Madeyczykowską "
            "leżącą na przedmieściu Zarzyckiem między miedzami z jednej strony Wawrzyńca Starobrata miedzę, z drugiey "
            "strony między Jana Wiatraka, ktory ćwierć kupił wiecznemi czasy, tudzież dla małżonki swoiey czyniąc "
            "donacyą do trzeciey linijey, sumę złot Pol: 110. z kosztami, a na tę ćwierć wyżey wyrażonemu uczynili "
            "donacyą naprzód sław: Antoni Tokarz dawny rayca y uczciwi Bartłomiey y Piotr Kiliankowie..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 415,
        "pagina": "fol. 204r (przekr. 203)",
        "data_rok": "1760 (1 X)",
        "osoby_i_podmioty": (
            "Grzegorz Jardzik (nabywca); "
            "Michał Ignacy Krzywicki (wójt i pisarz); "
            "Łukasz Knieszowski (burmistrz kraśnicki); "
            "Jan Szubertowski (ławnik kraśnicki); "
            "Antoni Pilaszkiewicz (ławnik kraśnicki); "
            "Andrzej Rzatkowski (exaktor kraśnicki, manifestant); "
            "Antoni Tokarz (dawny rajca, pozwany); "
            "Matyasz Kawka (manifestant)"
        ),
        "kategoria": "Intromisja i manifestacje",
        "opis_sprawy": (
            "Dokończenie intromisji Grzegorza Jardzika pod wadium 14 grzywien w obecności wójta Michała Ignacego "
            "Krzywickiego, burmistrza Łukasza Knieszowskiego oraz ławników Jana Szubertowskiego i Antoniego Pilaszkiewicza. "
            "'Sub eodem actu': manifestacja exaktora Andrzeja Rzatkowskiego przeciwko dawnemu rajcy Antoniemu Tokarzowi "
            "o uderzenie pięścią za uchem i szturchaniec pod nos. Na dole początek manifestacji Matyasza Kawki (cd. na skanie #416)."
        ),
        "kwoty_i_podatki": "14 grzywien (wadium przy intromisji)",
        "transkrypcja": (
            "...kowie PK: ktory reces uczynili wiecznemi czasy, że żaden z krewnych odzywać się nie powinien pod "
            "wadium grzywien 14. Na tey intromissyi byli naprzód slachetnie urodzony Michał Ignacy Krzywicki Woyt y "
            "Pisarz na ten czas, Łukasz Knieszowski Bur: krasni: Jan Szubertowski, Antoni Pilaszkiewicz ŁK:\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter sław: Andrzey Rzatkowski Exactor: krasni: "
            "solennie y iak naysolenniey manifestował się y protestował przeciw sław: Antoniego Tokarza dawnego Raycy, "
            "ktory zapomniawszy Boiaźni Pana Boga y miłości Bliźniego, tudzież o prawie ktore jest zaostrzone wielkiemi "
            "karaniami, nie wiedzieć z iakiey racyi manifestanta przódy dał szturcha pod nos, a po tym pięścią uderzył "
            "za ucho, w ktorey racyi manifestant maiąc tak wielką krzywdę qtem atq[ue] qtem manifest[atur] et protest[atur].\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 416,
        "pagina": "fol. 204v",
        "data_rok": "1760 (1 X i 2 X)",
        "osoby_i_podmioty": (
            "Matyasz Kawka (manifestant); "
            "Żona Matyasza Kawki [żona Matyasza Kawki] (małżonka, współmanifestantka); "
            "Józef Łatka (pozwany); "
            "Józef Witecki [Józef Witecka] (PK, prowadzący wizję)"
        ),
        "kategoria": "Manifestacja i wizja",
        "opis_sprawy": (
            "Dokończenie manifestacji Matyasza Kawki z żoną przeciwko Józefowi Łatce o wyzwiska ('ty kurwo pijacka', "
            "'ty pijaczko') i wyłamanie płotu w ogrodzie. Nowa sesja: Feria 5ta ante Festum B.V. Mariae Rosarii "
            "(2 X 1760 r.) — początek wizji Józefa Witeckiego P.K. na własnym gruncie (cd. na skanie #417)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...stanowszy personaliter uczciwy Matyasz Kawka z żoną swoją małżonką swoją, solennie y iak naysolenniey "
            "manifestował się przeciwko Jozefa Łatki ktory zapomniawszy Boiaźni Pana Boga y Miłości Bliźniego z tey "
            "racyi naprzód manifestantowi mówił że ty kurwo pijacka tobie racyą, tudzież manifestanta żonie mówił "
            "te słowa ty pijaczko, y manifestanta w ogrodzie z rąbkiem płot wyłamał y w niwecz go obrócił y zawalał "
            "y o ziemię uderzył więc w tey racyi manifestant qtem atq[ue] qtem manifestat[ur] et protest[atur].\n"
            "Actum Coram Officyo Advocatiali et Scabinali et Consulari Jurato Crasni: Ferya 5ta ante Festum B. V. "
            "Mariae Rosarii 1760 anno.\n"
            "Wizya uczciwego Jozefa Witecka PK: ktory wyprowadził na grunt swoy..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 417,
        "pagina": "fol. 205r (przekr. 204)",
        "data_rok": "1760 (2 X)",
        "osoby_i_podmioty": (
            "Józef Witecki [Józef Witecka] (PK, prowadzący wizję); "
            "Grzegorz Pilaszkiewicz (prezydent kraśnicki); "
            "Adam Radło (ławnik kraśnicki); "
            "Jan Łopata (PK, obwiniony o szkodę w rzepie); "
            "Córka Jana Łopaty (wypuszczająca świnie na szkodę); "
            "Elżbieta Morelowa [Helena Morelowa] (wdowa, przysięgająca); "
            "Walenty Rachoń [Walenty Rachuń] (brat Heleny Morelowej, asystujący)"
        ),
        "kategoria": "Wizja i przysięga (abjuracja pijaństwa)",
        "opis_sprawy": (
            "Dokończenie wizji Józefa Witeckiego przy prezydencie Grzegorzu Pilaszkiewiczu i ławniku Adamie Radle: "
            "świnie Jana Łopaty (wypuszczone przez jego córkę) zjadły i wykopały rzepę na niwce. 'Sub eodem actu': "
            "uroczysta przysięga wdowy Heleny Morelowej w asyście brata Walentego Rachunia — po stracie męża trwoniła "
            "majątek przez pijaństwo, więc przysięga przed całym urzędem nie pić wódki ani miodu do śmierci pod karą "
            "200 rózg na rynku miasta (cd. na skanie #418)."
        ),
        "kwoty_i_podatki": "200 rózg na rynku (kara na wypadek złamania przysięgi)",
        "transkrypcja": (
            "...własny niwki, to jest do kawałka rzepy, y uprosiwszy sobie z Magistratu obopulnego mężów godnych sław: "
            "Grzegorza Pilaszkiewicza na ten czas Prezyd: y Adama Radła ŁK: ktorzy to mężowie uznali szkody na tym "
            "kawałku, że na niwecz świnie zjadły y wykopały, winę daie uczciwemu Janowi Łopacie PK: ktorego córka "
            "odłożywszy zagony umyślnie wpuściła, y nad temi świniami stała.\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanowszy personaliter Helena Morelowa wdowa w asystencyi Brata "
            "swego uczciwego Walentego Rachunia, jako po ś.p. pamięci mężu swoim zostawszy wdową, w niwecz substancyą "
            "obracała, y dzieci w mizerię obracała, a do tego pijaństwem się bawiła, dla ktorey racyi przed całym "
            "urzędem poprzysięgła, że do śmierci wódki ani miodu pić nie będzie, a jeżeliby powróciła do złego nałogu "
            "wadium zapisuie się pod rózgi na środku miasta 200. na co dla lepszey wiary..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 418,
        "pagina": "fol. 205v",
        "data_rok": "1760 (2 X i 4 X)",
        "osoby_i_podmioty": (
            "Elżbieta Morelowa [Helena Morelowa] (wdowa, znak krzyża); "
            "Józef Witecki [Józef Witecka] (PK, aktor); "
            "Jan Łypa (PK, pozwany); "
            "Jan Lochmański (urodzony, obdukowany)"
        ),
        "kategoria": "Przysięga, dylacja i obdukcja",
        "opis_sprawy": (
            "Dokończenie przysięgi Heleny Morelowej (+). Nowa sesja: Sabatho ante Festum B. Rosarii B.V.M. (4 X 1760 r.) — "
            "sprawa Józefa Witeckiego P.K. przeciwko Janowi Łypie P.K. o szkodę w rzepie (dylacja do środy na inkwizycję). "
            "'Sub eodem actu': początek obdukcji urodzonego Jana Lochmańskiego (cd. na skanie #419)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...jako nie umieiąca pisać znakiem krzyża utwierdza. Helena Morelowa (+).\n"
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Crasn: Ipso die Sabatho Ante Festum B. Rosary B.V.M. "
            "In crastinum 1760 anno.\n"
            "W sprawie przez uczciwego Jozefa Witecka PK: aktora sprawy osobiscie iedney, a pozwanego uczciwego Jana "
            "Łypy PK: osobiscie z drugiey, a to racyone szkody w rzepie aktorowey, sąd nasz obopulny daie Dylacyą do "
            "środy następuiącey, a to z tey racyi że aktor skarży się że pozwanego córka umyślnie za żniwa otworzyła "
            "y nad świniami stała, a pozwany odwiódł się ażeby aktor jnkwizycyą stawić powinien sądowi y bez pozwu "
            "obie strony stawać powinni na termin następuiący.\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter urodzony Jan..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 419,
        "pagina": "fol. 206r (przekr. 205)",
        "data_rok": "1760 (4 X)",
        "osoby_i_podmioty": (
            "Jan Lochmański (urodzony, obdukowany); "
            "Michał Chruściel (pracowity, obwiniony o pobicie); "
            "Marcinowa Kozina (PK, obdukowana)"
        ),
        "kategoria": "Obdukcje",
        "opis_sprawy": (
            "Dokończenie obdukcji urodzonego Jana Lochmańskiego (rana na skroni z guzem na 2 członki, opuchła twarz, "
            "rana od drąga na lewej łopatce do pacierza); winą obarcza pracowitego Michała Chruściela. 'Sub eodem actu': "
            "początek obdukcji Marcinowej Koziny P.K. (zbroczona twarz, rana pod prawą łopatką na 3 członki, rana na "
            "lewym ramieniu; cd. na skanie #420)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...per Lochmański nie daiąc żadney racyi do tey kłutni, prezentował w urzędzie naszym krwawe rany zbite "
            "sine y krwią zaszłe, naprzód na skroni samey raz do kości zbity tak dobrze że guz wyskoczył y zapuchły "
            "długością na członku jednym szerokością na dwa członki y cała twarz zapuchła do samey ust, na lewey "
            "stronie na samey łopatce od ramienia do pacierzy raz od drąga zbity zapuchły siny y krwią zaszły winę "
            "daie Pracowitemu Michałowi Chruścielowi.\n"
            "Sub eodem actu.\n"
            "Obdukcya uczciwey Marcinowy Koziny PK: ktora przyszedłszy do urzędu naszego prezentowała rany swoie "
            "naprzód: na twarzy lewey na jagodzie zbity do krwi zapuchły od samego oka po same wargi, y do tego "
            "twarz zbroczona, na drugiey stronie twarz krwią zbroczona, pod łopatką prawą raz siny krwią zaszły od "
            "pacierzy aż do samey pachy od kija zbity długością na członków 3 szerokością na dwa członki na lewą rękę "
            "od ramienia aż do łokcia siniak..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 420,
        "pagina": "fol. 206v",
        "data_rok": "1760 (4 X)",
        "osoby_i_podmioty": (
            "Marcinowa Kozina (obdukowana); "
            "Marcin Koza (zbojc / obwiniony o pobicie); "
            "Józef Koza (syn Marcina, obwiniony o pobicie); "
            "Hana Ićkowa [Hana Żydówka] (starozakonna, manifestantka); "
            "Dawidowa wdowa (córka Hany, współmanifestantka); "
            "Matyasz Pełka (PK, pozwany); "
            "Antoni Mańkowski [Antoni Mankowski] (szlachetnie urodzony, obdukowany)"
        ),
        "kategoria": "Obdukcje i manifestacja",
        "opis_sprawy": (
            "Dokończenie obdukcji Marcinowej Koziny (winą obarcza Marcina Kozę i syna jego Józefa). 'Sub eodem actu': "
            "manifestacja starozakonnej Hany Żydówki wraz z córką Dawidową wdową przeciwko Matyaszowi Pełce P.K. o "
            "pobicie obu kobiet bez powodu. 'Sub eodem actu': początek obdukcji szlachetnie urodzonego Antoniego "
            "Mańkowskiego (cd. na skanie #421)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...y zapuchła y krwią zaszła, na boki całe y na stygnięcie y na wszystkie członki winę daie zbójcom "
            "Marcinowi Kozie y synowi jego Jozefowi.\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter starozakonna Hana Żydówka solennie y iak "
            "naysolenniey manifestowała się y protestowała się oraz z córką swoią Dawidową wdową przeciw uczciwego "
            "Matyasza Pełki PK: ktory zapomniawszy Boiaźni Bożey y miłości Bliźniego niewinnie manifestantki pobił "
            "naprzód Hanę uderzył w gębę znak jest na wardze zapuchły, także y Dawidowę w plecy uderzył niewinnie "
            "o ktorą krzywdę swoią jako naysolen: qtem atq[ue] qtem manifest[atur] et protest[atur].\n"
            "Sub eodem actu.\n"
            "Obdukcya slachetnie urodzonego Jgomości Pana Antoniego Mankowskiego, ktory przyszedłszy do urzędu naszego "
            "prezentował rany swoie krwawe, y sine, zapuchłe, naprzód nad..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 421,
        "pagina": "fol. 207r (przekr. 206)",
        "data_rok": "1760 (4 X)",
        "osoby_i_podmioty": (
            "Antoni Mańkowski [Antoni Mankowski] (obdukowany); "
            "Wojciech Sobieszczański (Pan Sobieszczański, sprawca pobicia); "
            "Ignacy Piotr Czarny (sprawca pobicia)"
        ),
        "kategoria": "Obdukcja i rabunek na gościńcu",
        "opis_sprawy": (
            "Dokończenie obdukcji szlachetnie urodzonego Antoniego Mańkowskiego (rana na czole na pół cala, cała głowa "
            "i twarz spuchnięta i zasiniona, wielki palec i kark zbite); przy bójce zginęły mu m.in. garnitur cynowy ze "
            "srebrem, szabla ze srebrną kapką, karabela, munsztuk, kulbaka i pistolety; winą obarcza Panów Sobieszczańskich, "
            "przede wszystkim Wojciecha Sobieszczańskiego, oraz Ignacego Piotra Czarnego, którzy pobili go na gościńcu lubelskim."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...czołem raz do kości zbity na calu jednym, długością na pół cala, głowa cała spuchła cała pod okiem "
            "Lewym całe oko zapuchnięte sine y krwią zaszłe, źrenica krwią na boku zaszła, pod okiem tymże Lewym "
            "zbity raz krwią zaszły y zapuchły długością na członków dwa długością na pół członka, y twarz cała "
            "zapuchła była, u ręki lewey palec wielki do drugiego palca do pół ręki spuchła y zasiniała, kark cały "
            "takimi razy stłuczony y zakrwawiony, przy tey bitwie zginęły konfuzbanty, garnitur cynowy srebrem "
            "okowany, szabla z srebrną kapką z litym pasem, tudzież karabela y munsztuk y kulbaka z pistoletami, "
            "winę daie Panom Sobieszczańskim primo Woyciechowi, Ignacemu Piotrowi Czarnemu, ktorzy bili na "
            "gościńcu lubelskim z karczmy przyszedszy."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 422,
        "pagina": "fol. 207v",
        "data_rok": "1760 (4 X i 8 X)",
        "osoby_i_podmioty": (
            "Wojciech Tokarz (prowadzący wizję); "
            "Antoni Pilaszkiewicz (ławnik kraśnicki, przy wizji); "
            "Szymon Knieszowski (ławnik kraśnicki, przy wizji); "
            "Stanisław Wolak [Stanisław Wolak / Woytak?] (obwiniony o szkodę); "
            "Antoni Tkaczyk [Antoni Thaczyk] (obwiniony o szkodę); "
            "Szymon Knieszowski (ławnik, prowadzący wizję); "
            "Grzegorz Pilaszkiewicz (prezydent kraśnicki); "
            "Antoni Sulik (ławnik kraśnicki)"
        ),
        "kategoria": "Wizje szkód",
        "opis_sprawy": (
            "Wizja Wojciecha Tokarza przy ławnikach Antonim Pilaszkiewiczu i Szymonie Knieszowskim w sprawie szkody "
            "w łące i kopicy siana (winą obarcza Stanisława Wolaka [Woytaka?] i Antoniego Tkaczyka). Nowa sesja: "
            "Feria 4ta post Festum S. Rosarii B.V.M. (8 X 1760 r.) — początek wizji szkody ławnika Szymona Knieszowskiego "
            "przy prezydencie Grzegorzu Pilaszkiewiczu i ławniku Antonim Suliku (cd. na skanie #423)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "Wizya wyprowadzona przez uczciwego Woyciecha Tokarza ktory uprosiwszy sobie urzędników godnych sław: "
            "Antoniego Pilaszk: y Szymona Knieszowsk: ktorzy uważyli szkody naprzód w łące w potrawie wypasione od "
            "koni w potrawie, ktorzy to sami uważyli szkody w potrawie kopica siana, winę daie Stanis: Wolakowi "
            "[nadp. Woytakowi] Ant: Thaczykowi.\n"
            "Actum Coram Officyo Advocatiali Scabinali Consulari Jurato Crasn: Ferya 4ta post Festum S. Rosary "
            "B.V. Mariae proxima Anno Domini 1760.\n"
            "Wizya szkody sław: Szymona Knieszowskiego ŁK: ktory uprosił sobie sławet: Mężów godnych Grzegorza "
            "Pilaszkiewicza Prezyd: na ten czas y Antoniego Sulika..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 423,
        "pagina": "fol. 208r (przekr. 207)",
        "data_rok": "1760 (8 X)",
        "osoby_i_podmioty": (
            "Szymon Knieszowski (poszkodowany); "
            "Antoni Sulik (ławnik kraśnicki); "
            "Walenty Jorgiel [Walenty Jargiel] (obwiniony o szkodę); "
            "Jadwiga Łyczkowa [Jadwiga żona Grzegorza Łyczki] (PK, obdukowana); "
            "Grzegorz Łyczek [Grzegorz Łyczka] (mąż Jadwigi); "
            "Matka Jadwigi Łyczkowej (asystująca); "
            "Matyasz Rymarz (MK, obwiniony o pobicie); "
            "Andrzej Rzatkowski (exaktor miejski, aktor); "
            "Antoni Tokarz (pozwany); "
            "Adam Radło (ławnik kraśnicki, aktor)"
        ),
        "kategoria": "Wizja, obdukcja i dylacja",
        "opis_sprawy": (
            "Dokończenie wizji Szymona Knieszowskiego (szkoda w kapuście w sadzie na 2 złt wyrządzona przez konia "
            "Walentego Jorgiela; wina na Jorgiela i czwartego z kompanii). 'Sub eodem actu': obdukcja Jadwigi, żony "
            "Grzegorza Łyczka P.K., w asyście matki (rana na prawej ręce do łokcia); winą obarcza Matyasza Rymarza M.K. "
            "'Sub eodem actu': dylacja do piątku w sprawie exaktora Andrzeja Rzatkowskiego przeciwko Antoniemu Tokarzowi "
            "o pobicie. Na dole początek sprawy ławnika Adama Radła (cd. na skanie #424)."
        ),
        "kwoty_i_podatki": "2 złt (szkoda w kapuście)",
        "transkrypcja": (
            "Sulika ŁK: ktorzy to mężowie uznali szkody w kapuście w sadzie szkody złot 2. oprocz co konie były "
            "Walentego Jargiela y szkodę uczynili, winę Walentemu Jargielowi y czwartego z kompanii.\n"
            "Sub eodem actu.\n"
            "Obdukcya uczciwego Grzegorza Łyczki PK: żony Jadwigi ktora przyszedłszy do urzędu naszego w asystencyi "
            "Matki prezentowała rany swoie, sine krwią zaszłe y zapuchłe, naprzód na prawey ręce raz zbity siny "
            "krwią zaszły aż do samego łokcia w dłuż na członków 2. szerokością na trzy cale y cała ręka zapuchła, "
            "winę daie uczciwemu Matyaszowi Rymarzowi MK:\n"
            "Sub eodem actu.\n"
            "W sprawie przez sław: Andrzeia Rzatkowskiego Exaktora Mieys: aktora sprawy osobiscie iedney, a pozwanego "
            "sław: Antoniego Tokarza osobiscie z drugiey, a to racyone pobicia aktora, sąd nasz obopulny daie Dylacyą "
            "do piątku następuiącego ażeby obie strony z lepszymi stawali Dokumentami bez pozwu tak na dowód "
            "jako na odwód, a dopiero sądu naszego surowa nastąpi Egzekucya.\n"
            "Sub eodem actu.\n"
            "W sprawie akeyi przez sław: Adama Radła..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 424,
        "pagina": "fol. 208v",
        "data_rok": "1760 (8 X)",
        "osoby_i_podmioty": (
            "Adam Radło (ławnik kraśnicki, aktor); "
            "Grzegorz Jardzik (pozwany); "
            "Antoni Tokarz (dawny rajca, pozwany); "
            "Bartłomiej Kilianek (PK, pozwany); "
            "Antoni Petrykowski (świadek); "
            "Wawrzyniec Starobrat (świadek); "
            "Piotr Rodzonek (świadek); "
            "Stanisław Gola [Stanisław Goła] (pracowity ze wsi Stróży, obdukowany)"
        ),
        "kategoria": "Dylacja i obdukcja",
        "opis_sprawy": (
            "Dokończenie sprawy Adama Radła przeciwko Grzegorzowi Jardzikowi, Antoniemu Tokarzowi i Bartłomiejowi "
            "Kiliankowi P.K. o krowę z testamentu: dylacja do piątku; Jardzik ma przedstawić testament, a aktor "
            "świadków Antoniego Petrykowskiego, Wawrzyńca Starobrata i Piotra Rodzonka. 'Sub eodem actu': obdukcja "
            "pracowitego Stanisława Goli ze wsi Stróży (rana krwawa na łopatce i prawej ręce; cd. na skanie #425)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Radła ŁK: aktora sprawy osobiscie iedney a pozwanych Grzegorza Jardzika, Antoniego Tokarza Raycy dawnego "
            "uczci: Bartł: Kilianka PK: osobiscie z drugiey, a to racyone krowy jako Testament świadczy y jinnych "
            "rzeczy, sąd nasz obopulny uważywszy między stronami kontrowersyą daie Dylacyą do piątku następuiącego, "
            "ażeby bez pozwu stawali, a to z tey racyi że sąd dobrey ni ma jnformacyi, a do tego primo że uczciwy "
            "Grzegorz nie stawił Testamentu y jinnych dokumentów, a osobliwie że aktorowa strona powinna stawić "
            "świadków sław: Antoniego Petrykowskiego, uczciwych Wawrzyńca Starobrata, Piotra Rodzonka, którzy sądowi "
            "naszemu lepszą powinni dać jnformacyą, a dopiero po wysłuchaney jnkwizycyi sądu naszego nastąpi surowa Egzekucya.\n"
            "Sub eodem actu.\n"
            "Obdukcya Pracowitego Stanisława Goli ze wsi Strózy poddanego ktory przyszedłszy do urzędu naszego "
            "prezentował rany swoie sine krwią zaszłe y zapuchłe naprzód na łopatce raz krwawy na członku jednym w "
            "dłuż y wszerz, na ręce prawey raz krwawy y sini długością na członków dwa, szerokością na cali dwa..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 425,
        "pagina": "fol. 209r (przekr. 208)",
        "data_rok": "1760 (8 X)",
        "osoby_i_podmioty": (
            "Stanisław Gola [Stanisław Goła] (ze wsi Stróży, obdukowany); "
            "Andrzej Rzatkowski (MK, obwiniony o pobicie Goli, Biegajczyka i Iwańczyka); "
            "Stefan Biegajczyk (poddany ze wsi Stróży, obdukowany); "
            "Szymon Iwańczyk (poddany ze wsi Stróży, obdukowany)"
        ),
        "kategoria": "Obdukcje",
        "opis_sprawy": (
            "Dokończenie obdukcji Stanisława Goli (rany na lewej ręce i łydce; winą obarcza Andrzeja Rzatkowskiego M.K.). "
            "'Sub eodem actu': obdukcja pracowitego Stefana Biegajczyka poddanego ze wsi Stróży (rana pod łopatką "
            "na 2 cale długości; winą obarcza Andrzeja Rzatkowskiego M.K.). 'Sub eodem actu': początek obdukcji "
            "pracowitego Szymona Iwańczyka ze wsi Stróży (cd. na skanie #426)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...na teyże ręce rany zbite krwią zaszłe długością na łokieć a mały szerokością na cali 4 dużych, na lewey "
            "ręce na łokciu raz zbity do krwi zapuchły pod łydkiem raz zdarty do krwi w dłuż na dwa członki duże, na "
            "pół członka na stygnięcie winę daie sław: Andrzeyowi Rzatkowskiemu MK:\n"
            "Sub eodem actu.\n"
            "Obdukcya Pracowitego Stefana Biegaczyka poddanego ze wsi Strózy ktory przyszedłszy do urzędu naszego "
            "prezentował rany swoie sine y zapuchłe, naprzód na prawey stronie pod łopatką raz sini zapuchły, szerokością "
            "na cali 2 długością na członków półtora, na głowie na plecy y jinne członki stygnięcie winę daie sław: "
            "Andrzeyowi Rzatkowskiemu MK:\n"
            "Sub eodem actu.\n"
            "Obdukcya Pracowitego Szymona Iwańczyka poddanego ze wsi Strózy, ktory przyszedłszy do urzędu naszego "
            "prezentował rany, naprzód na lewey stronie na..."
        ),
        "link_swa": SWA_URL,
    },
]

out_path = "/home/ubuntu/workspace/Gen/main_data_j37_part17.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)
print(f"Zapisano {len(records)} rekordów do {out_path}")
