import json
import os

OUTPUT_PATH = "/home/ubuntu/workspace/Gen/main_data_j37_part13.json"
LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 301,
        "pagina": "fol. 147v",
        "data_rok": "1760 (25 VI?)",
        "osoby_i_podmioty": "Marianna Grudnicka (Poszkodowana); Antoni Pyzik (Uczciwy przedmieszczanin kraśnicki, obwiniony); Maciej Marek (Uczciwy przedmieszczanin kraśnicki, aktor); Andrzej Rymarczyk (Uczciwy pozwany)",
        "kategoria": "Obdukcja (koniec) / Dekret o pobicie",
        "opis_sprawy": "Dokończenie obdukcji Marianny Grudnickiej (pobicie dębowym kijem na drodze publicznej; wina na przedmieszczanina Antoniego Pyzika). Poniżej początek dekretu w sprawie Macieja Marka przeciw Andrzejowi Rymarczykowi o pobicie (pozwany ma zapłacić 4 grzywny sądowi per medium za pobicie i samowolę; ciąg dalszy na fol. 148r).",
        "kwoty_i_podatki": "4 grzywny (Sądowi per medium)",
        "transkrypcja": (
            "[fol. 147v]\n"
            "...ki do samego krzyża rany zbite prawie cała często zbita krwią zaszła zapuchła y zasiniała, na teyże stronie od ramienia do samego łokcia raz zbity krwią zaszły zasiniały y zapuchły, na samym krzyżu na lewey stronie raz wielki krwią zaszły zasiniały y zapuchły od biedry do samego żebra pobicie było na drodze publiczney kijczykiem dębowym plecionym winę daie uczciwemu Antoniemu Pyzykowi Przedmieszczaninowi Kraśnic[kiemu].\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Macieia Marka P[rzedmieszczanina] K[raśnickiego] aktora sprawy z iedney, a pozwanego uczciwego Andrzeia Rymarczyka z drugiey, a to racyione pobicia aktora jako obdukcyia wypisana świadczy lubo pozwanym nieszło że aktor wypasł żyto. Lecz aktor wyprowadził wizyą urzędną. Lecz urzędnicy uznali sprawiedliwie jako szkody mało ponieważ y dawna jest szkoda. Sąd nasz obopulny skłoniwszy się do sprawiedliwości nakazuie ażeby pozwany za pobicie aktora ma dać grzywien cztery, Sądowi per medium osobliwie że się sam przyznał pozwany żem bił, przed Sądem naszym y na potym upomina..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 302,
        "pagina": "fol. 148r",
        "data_rok": "1760 (25 VI?)",
        "osoby_i_podmioty": "Andrzej Rymarczyk (Pozwany); Maciej Marek (Aktor); Szymon Knieszowski [Szymon Pniewowski] (Sławetny ławnik kraśnicki, aktor); Walenty Jorgiel [Walenty Gargiel] (Uczciwy mieszczanin kraśnicki, pozwany); Żona Walentego Jorgiela (Uczestniczka zajścia)",
        "kategoria": "Dekret o pobicie / Sprawa o potraw",
        "opis_sprawy": "Dokończenie dekretu w sprawie Macieja Marka (aktor ma zapłacić pozwanemu 1 grzywnę za spasiony owies, pozwany ma iść na dobrowolne więzienie i przeprosić). Poniżej początek sprawy ławnika Szymona Knieszowskiego przeciw Walentemu Jorgielowi o spasienie potrawu (ciąg dalszy na fol. 148v).",
        "kwoty_i_podatki": "1 grzywna (aktor pozwanemu za owies)",
        "transkrypcja": (
            "[fol. 148r]\n"
            "...nego żeby sobie sprawiedliwości nie czynił, a aktora żeby w cudzie szkodzie nie pasł, więc aktor za urobione że sobie pozwolił sobie paść ma dać pozwanemu grzywnę iednę, po przeczytanym Dekrecie pozwany ma puść na dobrowolne więzienie y puty siedzieć będzie pokiey strony y Sąd nie uspokoi y potym obie strony przeprosić się powinni mocą zwierzchności przykazuiemy, aktor kontentował się Dekretem pozwany także.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Sław[etnego] Szymona Knieszowskiego Ł[awnika] K[raśnickiego] aktora sprawy z iedney, a pozwanego uczciwego Walen[tego] Gargiela Mieszcza[nina] Kraśni[ckiego] z drugiey, a to racyione spasienia potrawiu jako się aktor skarżył przed Sądem naszym, jakoby miał spaść pozwany. Lecz pozwany exkurował się żem ja nie pasł y ta szkoda była w jesieni przeszłego roku, y do tego lubo był posłaniec alias poseł do Walentego Gargiela żony, lecz żona tegoż odpowiedziała przez tegoż posłańca że ja cudzey pracy pilnować nie powinna. Sąd nasz obopulny skłoniwszy się do sprawiedliwości nakazuie ażeby pozwany dał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 303,
        "pagina": "fol. 148v",
        "data_rok": "1760 (25 VI?)",
        "osoby_i_podmioty": "Walenty Jorgiel [Walenty Gargiel] (Pozwany); Szymon Knieszowski [Szymon Pniewowski] (Ławnik, aktor); Andrzej Łypa (Sławetny/uczciwy, dawniejszy szkodnik); Chaim Moszkowicz [Haim Moszkowicz] (Starozakonny rzeźnik, poszkodowany); Walenty Myśliwiec (Obwiniony o pobicie kordelasem)",
        "kategoria": "Dekret o potraw / Obdukcja tumultu w mieście",
        "opis_sprawy": "Dokończenie dekretu w sprawie Szymona Knieszowskiego z Walentym Jorgielem (1 grzywna za potraw i pół grzywny za koszty prawne; odesłanie dawniejszej szkody do Andrzeja Łypy). Poniżej obdukcja starozakonnego rzeźnika Chaima Moszkowicza zranionego kordelasem przez Walentego Myśliwca na rynku, co wywołało wielki tumult w mieście (ciąg dalszy na fol. 149r).",
        "kwoty_i_podatki": "1 grzywna (za potraw) + 0,5 grzywny (koszty prawne)",
        "transkrypcja": (
            "[fol. 148v]\n"
            "...dał za potraw grzywnę jednę za prawne koszta puł grzywny ponieważ się z inkwizycyi wyprowadzoney pokazało że konie pozwanego trawę trochę ziadły, lubo by aktorowi Sąd zasądził więcey grzywien, ale sam o swoią pracę nie dbał ponieważ z inkwizycyi wyprowadzonych pokazało się że y sąsiada aktora na tym potrawiu bywało bydło. Salve zaś zostawiwszy aktorowi do uczciwego Andrzeia Łypy ażeby dawny szkody poszukiwał po przeczytanym Dekrecie pozwany instantaneo ma aktora uspokoić y do tego przeprosić się obie strony powinni obopulnie, obie strony kontentowali się Dekretem.\n"
            "Sub eodem actu.\n"
            "Obdukcyia Starozakonnego Haima Moszkowicza Rzeźnika ktory przyszedłszy do Urzędu naszego prezentował raz swoy krwawy zasiniały y zapuchły od uderzenia kordelasem, ktoren raz uderzony jest od Walentego Myśliwca ktory przyiechawszy do Kraśnika nie wiedzieć z jakiej racyi nie tylko tego Haima Moszkowicza bił na rynku opiwszy się gorzałko, ale y na innych żydow rzeźnikow porwał się do gołego kordelasa, tak że wielki Tumult w mieście..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 304,
        "pagina": "fol. 149r",
        "data_rok": "1760 (25 VI?)",
        "osoby_i_podmioty": "Walenty Myśliwiec (Sprawca tumultu); Chaim Moszkowicz (Poszkodowany); Łukasz Piec [Łukasz Pieca?] (Pracowity poddany ze wsi i klucza urzędowskiego, manifestant); Oruś (Niewierny rzeźnik, obywatel kraśnicki, dłużnik); Wojciech Tokarz (Uczciwy manifestant); Stanisław Wolak (Manifestant); Józef Jardzik (Manifestant); Andrzej Gos (Manifestant); Piotr Kilianek (Przedmieszczanin kraśnicki, manifestant); Antoni Pyzik (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Obdukcja (koniec) / Manifestacje",
        "opis_sprawy": "Dokończenie relacji o tumulcie Walentego Myśliwca. Poniżej manifestacja pracowitego Łukasza Pieca z klucza urzędowskiego przeciw niewiernemu rzeźnikowi Orusiowi o pół korca pszenicy długu. Poniżej początek manifestacji Wojciecha Tokarza, Stanisława Wolaka, Józefa Jardzika, Andrzeja Gosa i Piotra Kilianka przeciw Antoniemu Pyzikowi o pobicie pastucha na drodze (ciąg dalszy na fol. 149v).",
        "kwoty_i_podatki": "pół korca pszenicy (dług Orusia)",
        "transkrypcja": (
            "[fol. 149r]\n"
            "...w mieście stanął dla nie statku tegoż Walentego ktory przyiechał po ruszki do [Kraśnika].\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter Pracowity Łukasz Piec poddany ze wsi y klucza Urzędowskiego solenie y jak naysole[mniey] manifestował się przeciw niewiernego Orusia Rzeźnika obywatela Kraśn[ickiego] ktory winien dług wyży wyrażonemu Łukaszowi y przyznał się w Urzędzie naszym jako winien za puł korca pszenicy y tego się nie zaparł y mówił żem winien, w czym Manifestant oświadczywszy się Urzędem o swoią krzywdę upomina.\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwi Woyciech Tokarz, Stanisław Wolak, Jozef Jardzik, Andrzey Gos, Piotr Kilianek P[rzedmieszczanie] K[raśniccy] solenie y jak naysole[mniey] manifestowali się y protestowali przeciw uczciwego Antoniego Pyzyka P[rzedmieszczanina] K[raśnickiego] ktory nie wiedzieć z jakiej racyi Manifestantom pastucha..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 305,
        "pagina": "fol. 149v",
        "data_rok": "1760 (25 VI?)",
        "osoby_i_podmioty": "Antoni Pyzik (Pozwany); Andrzej Rymarczyk (Uczciwy przedmieszczanin kraśnicki, wnioskodawca kondescensji); Józef Jardzik (Uczciwy świadek); Antoni Panek (Uczciwy przedmieszczanin kraśnicki, świadek); Matyasz Skurznik [Matyasz Skorznik] (Uczciwy przedmieszczanin kraśnicki, manifestant)",
        "kategoria": "Manifestacja / Kondescensja szkody",
        "opis_sprawy": "Dokończenie manifestacji sąsiadów przeciw Antoniemu Pyzikowi o pobicie pastucha (bydło chodzi samopas). Poniżej kondescensja wyprowadzona przez Andrzeja Rymarczyka z udziałem Józefa Jardzika i Antoniego Panka (szkoda w drewie na 15 lasek). Poniżej początek manifestacji Matyasza Skurznika przeciw ławnikowi Janowi Szubertowskiemu (ciąg dalszy na fol. 150r).",
        "kwoty_i_podatki": "15 lasek drewna (szkoda)",
        "transkrypcja": (
            "[fol. 149v]\n"
            "...pastucha na drodze pobił, ktory to Manifestanci nie maią wygody w bydle ponieważ nie ma kto paść y przez to wielki Manifestanci maią detryment y turbacyią ponieważ bydło samopas chodzi, w ktorey materyi Manifestanci maiąc tak wielką krzywdę iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu.\n"
            "Kondescensyia wyprowadzona przez uczciwego Andrzeia Rymarczyka P[rzedmieszczanina] K[raśnickiego] ktory przyszedłszy do Urzędu naszego uprosił sobie sąsiadow bliskich to iest uczciwych Jozefa Jardzika y uczciwego Panka P[rzedmieszczan] K[raśnickich] ktory zeznali szkody naprzod w drewie na piętnaście lasek, wszerz w pierwszym mieyscu na cztery laski, na drugim na trzy, w trzecim mieyscu na cztery laski, na tey kondescensyi byli wyży y zeznali sprawiedliwie y na to gotowi sumieniem przysiąc.\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Matyasz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 306,
        "pagina": "fol. 150r",
        "data_rok": "1760 (25 VI?)",
        "osoby_i_podmioty": "Matyasz Skurznik [Matyasz Skorznik] (Uczciwy przedmieszczanin kraśnicki, manifestant); Jan Szubertowski (Sławetny ławnik kraśnicki, pozwany); Stanisław Łysak (Jmć Pan donator); Józef Gąska [Józef Gęska?] (Uczciwy nabywca)",
        "kategoria": "Manifestacja / Zrzeczenie się pretensji / Donacja pola",
        "opis_sprawy": "Dokończenie manifestacji Matyasza Skurznika przeciw ławnikowi Janowi Szubertowskiemu, po której manifestant sam przyznał przed urzędem, że kwatera pola nie jest jego własna. Poniżej zapis Jmci Pana Stanisława Łysaka, który zrzeka się pretensji do półtanka pola zwanego Łysakoski na rzecz Józefa Gąski za 200 zł (ciąg dalszy na fol. 150v).",
        "kwoty_i_podatki": "200 złt (odstępne za półtanek pola)",
        "transkrypcja": (
            "[fol. 150r]\n"
            "...Matyasz Skurznik P[rzedmieszczanin] K[raśnicki] solenie y jak naysolemniey manifestował się y protestował przeciwko Sław[etnego] Jana Szubertowskiego Ł[awnika] K[raśnickiego] ktory zadał Manifestantowi jakoby kwaterę pola nie słusznie trzymał w ktorey materyi Manifestant iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu.\n"
            "Tenże Manifestant przyznał się w Urzędzie naszym jako ta kwatera pola nie jest jego własna.\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi obopulnego Urzędu stanąwszy personaliter Jegomość Pan Stanisław Łysak, ktory maiąc pretensyią do pułtanka pola nazwanego Łysakoski ktory teraz w possessyi trzyma uczciwy Jozef Gąska y naturalnym wyży wyrażony Jegomość Pan Stanisław Łysak naturalnym czyni się sukcessorem y za ten pułtanek Jozef Gąska dał złot 200 oprocz kosztow, więc Pan Stanisław Łysak odebrał swoią satysfakcyą wiecznemi czasy uczynił Donacyią y rezygnacyą..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 307,
        "pagina": "fol. 150v",
        "data_rok": "1760 (25 VI?)",
        "osoby_i_podmioty": "Stanisław Łysak (Jmć Pan donator, podpis); Józef Gąska [Józef Gęska?] (Uczciwy przedmieszczanin kraśnicki, nabywca); Piotr Łysak (Pracowity dziad); Matyasz Łysak (Ojciec)",
        "kategoria": "Donacja pola (koniec) / Intromisja",
        "opis_sprawy": "Zakończenie donacji Stanisława Łysaka (z podpisem własnym) na rzecz Józefa Gąski i jego żony. Poniżej intromisja przedmieszczanina Józefa Gąski do gruntu kupionego od Stanisława Łysaka, który to grunt wyszedł niegdyś od dziada Piotra Łysaka (a ojcem był Matyasz Łysak) za sumę 220 zł (ciąg dalszy na fol. 151r).",
        "kwoty_i_podatki": "220 złt (cena gruntu)",
        "transkrypcja": (
            "[fol. 150v]\n"
            "...wiecznemi czasy jako do tego pułtanka żaden z sukcessorow swojich nie odzywać się będzie J[ego]m[ości] Stanisława Łysaka ani żaden z tegoż Jegomości krewnych y w tym obdarował uczciwego Jozefa Gąskę że teraz naturalnym uczynił sukcessorem z małżonką y sukcessorami tegoż y do wolney do tego pułtanka pozwolił Intromissyi y spokoyney possessyi, na co dla lepszey wiary y uwagi wyży wyrażony Jegomość P[an] Stanisław Łysak podpisuie się:\n"
            "S. Łysakowski [Stanisław Łysak mp.]\n"
            "[dopisek na marginesie:] N. N. giente pieccie myko wharwenziku apet rezygnacy\n"
            "Sub eodem actu\n"
            "Intromisiia wyprowadzona przez uczciwego Jozefa Gąski Przed[mieszczanina] Kraśni[ckiego] ktory wyprowadził na grunt swoy własny od Dziedzica pozwoloney Intromissyi od Stanisława Łysaka kupiony y wiecznego pozwolił temusz Dziedzictwa y wiecznej Donacyi y spokojney Possessyi, a ten grunt wyszedł od Pracowitego Piotra Łysaka Dziada tegoż wyży wyrażonego Stanisława Łysaka, Syn a Ociec był na imię Matyasz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 308,
        "pagina": "fol. 151r",
        "data_rok": "1760 (25 VI)",
        "osoby_i_podmioty": "Józef Gąska (Nabywca); Wojciechowa Ogrzycka? (Uczciwa wdowa, sąsiadka miedzy); Stanisław Bryszkiewicz (Sławetny sąsiad miedzy); Łukasz Knieszowski (Sławetny prezydent); Jan Szubertowski (Ławnik); Szymon Knieszowski (Ławnik); Adam Radła (Ławnik); Jan Zdybł (Sławetny pierwszy cechmistrz kuśnierski, aktor); Łukasz Macała (Sławetny mieszczanin kraśnicki, pozwany)",
        "kategoria": "Intromisja (koniec) / Sprawa małżeńska",
        "opis_sprawy": "Dokończenie intromisji Józefa Gąski do półtanka (między wdową Wojciechową Ogrzycką a sławetnym Stanisławem Bryszkiewiczem aż do granic podkowskich, przy prezydencie Łukaszu Knieszowskim oraz ławnikach Janie Szubertowskim, Szymonie Knieszowskim i Adamie Radle). Poniżej wpis ze środy po św. Janie Chrzcicielu (25 VI 1760 r.): sprawa pierwszego cechmistrza kuśnierskiego Jana Zdybła przeciw Łukaszowi Macale o przetrzymywanie żony aktora (ciąg dalszy na fol. 151v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 151r]\n"
            "...Matyasz Łysak Stanisława Łysaka, ktorą to possessyą przedał za sumę złot 220 z kosztami y wolną wyprowadził Intromissyią na ten pułtanek leżący między miedzami z iedney strony uczciwey Woyciechowy Ogrzycki wdowy z drugiey strony Sław[etnego] Stanisława Bryszkiewicza ćwierci rozciągniety primo od przedmiescia do konczycy do granic Podpowskich, na tey Intromissyi byli Sław[etni] Mężowie Łukasz Knieszowski Prezyd[ent], Jan Szubertowski, Szymon Knieszowski Ł[awnicy] K[raśniccy], Adam Radła.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 4ta post Festu[m] Sancti Joanis 1760 anno.\n"
            "W sprawie przez Sław[etnego] Jana Zdybła kunsztu kuśniers[kiego] Pierwszego Cechmistrza aktora sprawy z iedney, a pozwanego Sław[etnego] Łukasza Macała M[ieszczanina] K[raśnickiego] z drugiey, a to racyione przehowania żony Sław[etnego] aktora, jako się aktor skarżył przed Sądem naszym, y pozwany nie negował a osobliwie pozwany przysiągł przeciwko Przykazaniu Pana Boga y wiedząc dobrze że aktora była żona..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 309,
        "pagina": "fol. 151v",
        "data_rok": "1760 (25 VI)",
        "osoby_i_podmioty": "Jan Zdybł (Pierwszy cechmistrz kuśnierski, aktor); Łukasz Macała (Pozwany); Żona Jana Zdybła (Zbiega)",
        "kategoria": "Dekret o przetrzymywanie żony",
        "opis_sprawy": "Dokończenie dekretu w sprawie Jana Zdybła przeciw Łukaszowi Macale: pozwany za przetrzymywanie żony aktora i niepamięć o szacunku dla zmarłego ojca ma zapłacić 3 grzywny stronie i sądowi per medium oraz iść na 1 dzień do więzienia; oboje małżonkowie otrzymują upomnienie pod wadium 14 grzywien i 3 dni wieży (żona nie ma odchodzić od męża, a mąż nie ma jej wymawiać winy).",
        "kwoty_i_podatki": "3 grzywny (stronie i Sądowi per medium) + 1 dzień więzienia; 14 grzywien + 3 dni wieży (wadium)",
        "transkrypcja": (
            "[fol. 151v]\n"
            "...żona nie pozwanego y u siebie przehował w domu nie pamiętaiąc na dawny czas jako od zmarłego oyca cierpiał, y dla tego upominał pozwanego ażeby więcey żony aktorowey nie przehował sub vadio grzywien 14 stronie Sądowi per medium y wieży naznaczywszy dni trzy. Sąd nasz obopulny skłoniwszy się do sprawiedliwości nakazuie ażeby pozwany za przetrzymanie żony aktora y zapłacił wody aktorowi, y do tego że iusz po kilkakroć przehował y do kosztow prawnych przyprowadził ma dać grzywien stronie 3 Sądowi per medium y wieży siedzieć będzie dzień jeden. Żonę zaś aktora upomina ażeby od męża swego nie odchodziła pod karaniem wszelkim, aktora zaś Sąd nasz napomina ażeby żonie swoiey więcey nie wymawiał kurestwa sub vadio y wieży, a żona zaś jak się z rozkazu zwierzchności naszey powinna puść do męża pod tąż karą sądową, po przeczytanym Dekrecie pozwany ma puść na więzienie y puty siedzieć będzie pokiey stronę y Sąd nie uspokoi."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 310,
        "pagina": "fol. 152r",
        "data_rok": "1760 (25 VI)",
        "osoby_i_podmioty": "Antoni Tokarz (Sławetny ławnik dawny, podpis krzyżykiem); Joachim Karabasz [Joachim Karabac] (Uczciwy przedmieszczanin kraśnicki, podpis krzyżykiem)",
        "kategoria": "Ugoda wieczysta pod wadium",
        "opis_sprawy": "Wieczysta ugoda między dawnym ławnikiem Antonim Tokarzem (+) a przedmieszczaninem Joachimem Karabaszem (+) kończąca spór o kalumnie pod wadium 14 grzywien (po połowie stronie i sądowi) oraz pół miesiąca wieży dla strony łamiącej zgodę.",
        "kwoty_i_podatki": "14 grzywien + pół miesiąca wieży (wadium)",
        "transkrypcja": (
            "[fol. 152r]\n"
            "Sub eodem actu.\n"
            "Poniewasz sprawa Sław[etnego] Antoniego Tokarza Ław[nika] Dawnego M[iejskiego] ktory pozwał uczciwego Joachima Karabacza P[rzedmieszczanina] strony rożnych kalumnii y innych racyi, a osobliwie Joachim Karabac według Prawa Maydeburskiego za pozwami nie stawał y nie był posłuszny Prawu, a do tego strona dla miłości Pana Boga aktorowa darowała tudziesz y Magistrat cały wszelkie krzywdy swoje darował, dla tey racyi między obiema stronami wieczna zgoda jest zapisana y umorzona jako nigdy do siebie mieć nie powinni żadney nienawiści ale jako Prawo Boskie uczy żyć powinni w miłości, dla ktorey racyi Vadium się zapisuie między temiż stronami jeżeliby ktora strona stronę zaczęła pod grzywnami czworo czternaście stronie Sądowi przez połowę wieży miesiąc jeden, na co dla lepszey wiary jako nie umieiący pisać znaki krzyża kładą:\n"
            "Antoni Tokarz (+)\n"
            "Joachim Karabacz (+)"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 311,
        "pagina": "fol. 152v",
        "data_rok": "1760 (27 VI)",
        "osoby_i_podmioty": "Matyasz Łapa (Uczciwy świadek ugody); Łukasz Pałka (Uczciwy świadek ugody); Andrzej Plinder (Proszący o prolongację); Jan Łagania (Uczciwy przedmieszczanin kraśnicki, uzyskujący libertację)",
        "kategoria": "Świadkowie ugody / Prolongacja / Libertacja",
        "opis_sprawy": "Zapis świadków ugody Tokarza z Karabaszem (Matyasz Łapa i Łukasz Pałka). Poniżej wpis z piątku po św. Janie Chrzcicielu (27 VI 1760 r.): Andrzej Plinder wyprasza prolongację do dalszej dyspozycji sądowej. Następnie libertacja na rok cały dla przedmieszczanina Jana Łagani na naprawę i odbudowę zniszczonego domostwa (ciąg dalszy na fol. 153r).",
        "kwoty_i_podatki": "libertacja na 1 rok",
        "transkrypcja": (
            "[fol. 152v]\n"
            "Przy tey zgodzie byli uczciwi Matyasz Łapa M[ieszczanin] K[raśnicki], Łukasz Pałka P[rzedmieszczanin] K[raśnicki].\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 6ta post Festu[m] Sacti Joanis proxima anno Domi[ni] 1760.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter Andrzey Plinder uprosił sobie o prolongacyią do dalszey dyspozycyi Sądowey.\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi obopulnemi stanąwszy personaliter uczciwy Jan Łagania P[rzedmieszczanin] K[raśnicki] maiąc złe Domostwo y chcąc się reperować jako sąsiady dawny zeznali jako zły porządek u wyży wyrażonego Jana Łagani, y Urząd nasz ktory sam widział. Więc Urząd nasz obopulny zważywszy tegoż pretensyą sprawiedliwą dał Libertacyą do roku..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 312,
        "pagina": "fol. 153r",
        "data_rok": "1760 (27 VI)",
        "osoby_i_podmioty": "Jan Łagania (Uzyskujący libertację); Szymon Frankiewicz (Zacnie sławetny burmistrz); Łukasz Knieszowski (Prezydent); Szymon Knieszowski (Ławnik); Antoni Pilaszkiewicz (Ławnik); Józef Nowaczek (Uczciwy przedmieszczanin kraśnicki, uzyskujący libertację); Jan Lonart (Uczciwy świadek); Bartłomiej Zdybł [Bartłomiej Zdyb] (Uczciwy przedmieszczanin kraśnicki, świadek)",
        "kategoria": "Libertacje budowlane",
        "opis_sprawy": "Dokończenie rocznej libertacji Jana Łagani (od składek, narzutów dworskich i innych ciężarów przy burmistrzu Szymonie Frankiewiczu, prezydencie Łukaszu Knieszowskim oraz ławnikach Szymonie Knieszowskim i Antonim Pilaszkiewiczu). Poniżej libertacja na rok i 6 niedziel dla przedmieszczanina Józefa Nowaczka na budowę domu (przy Janie Lonarcie i Bartłomieju Zdyble).",
        "kwoty_i_podatki": "libertacja na 1 rok i 6 niedziel (Nowaczek)",
        "transkrypcja": (
            "[fol. 153r]\n"
            "...roku całego ażeby się budował, a jakoby nie by się nie reperował, w tych czasach więc Libertacyia tegoż za nic jest, y tegoż samego Libertuie od składek narzutow dworskich y innych ciężarow tak mieyskich także y dworskich, przy tey Libertacyi byli Zacnie Sław[etni] Szymon Frankiewicz Burm[istrz], Łukasz Knieszowski Prezydent, Szymon Knieszowski, Antoni Pilaszkiewicz Ł[awnicy] K[raśniccy].\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi Woyt[owsko] Radzieckiemi stanąwszy personaliter uczciwy Jozef Nowaczek P[rzedmieszczanin] K[raśnicki], ktory zacząwszy się budować nie maiąc gdzie mieszkać uprosił sobie Libertacyią do roku y niedziel sześć ktorego to wyży wyrażonego Jozefa Nowaczka uwalniamy od składek narzutow dworskich y innych ciężarow, oprócz czynszu y królewskiego podatku y warby, przy tey Libertacyi byli uczciwi Jan Lonart, Bartłomiey Zdyb P[rzedmieszczanie] K[raśniccy]."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 313,
        "pagina": "fol. 153v",
        "data_rok": "1760 (9 VII)",
        "osoby_i_podmioty": "Marcin Piekarski (Urodzony żołnierz przedzrany, aktor); Józef Cieszkowicz (Sławetny mieszczanin i kupiec widawski, pozwany); Antoni Potokowicz (Sławetny pozwany)",
        "kategoria": "Dekret za bezprawne zatrzymanie i obelgę",
        "opis_sprawy": "Wpis ze środy przed św. Małgorzatą (9 VII 1760 r.): sprawa urodzonego żołnierza Marcina Piekarskiego przeciw sławetnym mieszczanom i kupcom z Widawy (Józefowi Cieszkowiczowi i innym) o niesłuszne posądzenie o kradzież kilku tysięcy złotych oraz bezprawne aresztowanie go bez wyroku urzędowego; sąd skazuje pozwanych na 2 grzywny za bezprawny areszt i przeprosiny, a także nakłada 2 grzywny na Antoniego Potokowicza (ciąg dalszy na fol. 154r).",
        "kwoty_i_podatki": "2 grzywny (za areszt); 2 grzywny (Potokowicz)",
        "transkrypcja": (
            "[fol. 153v]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni[cense] Feria 4ta ante Festu[m] Sactae Margarit[ae] Virginis et Martiris proxima 1760 anno.\n"
            "W sprawie przez urodzonego Marcina Piekarskiego Żołnierza przedzranego aktora sprawy z iedney, a pozwanych Sławet[nych] Mężow glinkiego horackiego, Jozefa Cieszkowicza Mieszczaninow Widawskich kupcow osobiście, a to racyione zadania nie godziwego urodzonemu aktorowi strony pieniędzy, aktor skarżył się przed Sądem naszym żem ja nie skradł a pozwani skarżyli się że nam kilka tysięcy zginęło. Sąd nasz obopulny uważywszy między stronami kontrowersyą, ale z inkwizycyi wyprowadzoney nic się nie pokazało na aktora, na uniknienie obrazy Pana Boga nakazuie ażeby pozwani za niestuszny weks y areszt położony bez urzędu ponieważ Prawa Maydeburskie nie każe maią dać grzywien aktorowi dwie za areszt zaś sądowi per medium y solenną urodzonemu pozwani uczynić powinni deprekacyą. Uczciwy zaś..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 314,
        "pagina": "fol. 154r",
        "data_rok": "1760 (9 VII)",
        "osoby_i_podmioty": "Antoni Potokowicz (Uczciwy pozwany); Marcin Piekarski (Urodzony aktor); Józef Strzygocki (Urodzony kramarz, ojciec poszkodowanego); Jan Strzygocki (Syn Józefa, poszkodowany)",
        "kategoria": "Dekret / Ostrzeżenie o fałszywej monecie / Obdukcja",
        "opis_sprawy": "Dokończenie dekretu (Antoni Potokowicz ma zapłacić 2 grzywny za przyjmowanie nieznajomych ludzi, pod wadium 14 grzywien i 4 tygodni wieży). Poniżej publiczne ostrzeżenie sądu o pojawieniu się w mieście fałszywej monety szelągów rozsypywanej przez przechodzących. Poniżej początek obdukcji Jana Strzygockiego (syna urodzonego kramarza Józefa Strzygockiego) z raną pod prawym okiem i opuchniętą twarzą (ciąg dalszy na fol. 154v).",
        "kwoty_i_podatki": "14 grzywien + 4 niedziele wieży (wadium na Potokowicza)",
        "transkrypcja": (
            "[fol. 154r]\n"
            "...zaś Antoni Potokowicz ma dać grzywien dwie za to że rożnych ludzi przyimuie y do kłutni ludzi roznych przyprowadza, na potym zaś Sąd nasz vadium zapisuie na Antoniego Potokowicza pod grzywnami czworo 14, wieży siedzieć cztery, jeżeli kiedy ludzi u siebie nieznaiomych przymować będzie, te same strony darowały sobie.\n"
            "Sub eodem actu.\n"
            "Poniewasz w mieście naszym pokazała się moneta fałszywa ktora wyszła w szelągi nie wszystkie miedziane szelągi od rożnych ludzi przechodzących, dla tey racyi zauważą Sąd nasz ostrożności uczynił, ażeby na potym fałszu nie było.\n"
            "Sub eodem actu.\n"
            "Obdukcyia urodzonego Jozefa Strzygockiego kramarza syna Jana na imię, ktory przyszedłszy do Urzędu naszego wyży wyrażony Jozef Strzygocki prezentował tegoż syna swego rany zbite krwawe sinie y zapuchłe, naprzod na prawym oku raz zdarty do krwi mały y całe oko zapuchłe zasiniałe y krwią zaszłe to uderzenie od krwi długością na dwa członki szerokością na puł trzecia członka, y tenże na tey stronie do samego ucha zapuchły y zasiniały, pod okiem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 315,
        "pagina": "fol. 154v",
        "data_rok": "1760 (9 VII)",
        "osoby_i_podmioty": "Jan Strzygocki (Syn Józefa, poszkodowany); Franciszek Droś (Syn Wojciecha Drosia, obwiniony); Wojciech Droś [Wojciech Drąś] (Ojciec Franciszka); Wojciech Trujczak [Wojciech Truyczak] (Uczciwy przedmieszczanin kraśnicki, aktor); Jakub Pyzik [Jakub Pizik] (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Obdukcja (koniec) / Obdukcja konia / Sprawa o szkodę",
        "opis_sprawy": "Dokończenie obdukcji Jana Strzygockiego (uderzenie kijem; wina na Franciszka, syna Wojciecha Drosia). Poniżej obdukcja szkapy Wojciecha Trujczaka pobitej kijem w siedzeniu i łopatce przez Jakuba Pyzika. Poniżej początek sprawy Wojciecha Trujczaka przeciw Jakubowi Pyzikowi o pobicie konia przy pańskiej robocie i płacy (ciąg dalszy na fol. 155r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 154v]\n"
            "...okiem cała jagoda do samey wargi zapuchła ten raz uderzony jest kijem, winę daie uczciwego Woyciecha Drosia M[ieszczanina] K[raśnickiego] syna na imię Franciszka.\n"
            "Sub eodem actu\n"
            "Uczciwy Woyciech Truyczak Przed[mieszczanin] Kraśn[icki] przyprowadził szkapę do Urzędu naszego zbitą y skaleczoną jako rewizya uważyła że łopatka cała zbita y skaleczona, poniżej plomba w siedzeniu zbita y skaleczona y prawie cała szkapa wniwecz obrócona, winę daie uczciwemu Jakubowi Pizikowi Przed[mieszczaninowi] Kraśn[ickiemu].\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Woyciecha Truyczaka P[rzedmieszczanina] K[raśnickiego] aktora sprawy z iedney, a pozwanego uczciwego Jakuba Pizika P[rzedmieszczanina] K[raśnickiego] osobiście z drugiey, a to racyione płacy aktorowey jako się aktor skarżył przed Sądem naszym że płaca jest zmirowana, pozwany stawaiąc w obronie swoiey exkurował się żem ja nie na swoią potrzebę wziąłem ale na Pańską y do tego chodziłem do Woyciecha Truyczaka ażeby obaczył sobie wielki ciężar, ale aktor odpowiedział że ja ciężki nie poyde, a do tego że..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 316,
        "pagina": "fol. 155r",
        "data_rok": "1760 (9 VII)",
        "osoby_i_podmioty": "Wojciech Trujczak [Wojciech Truyczak] (Aktor skazany); Jakub Pyzik [Jakub Pizik] (Pozwany); Józef Wiatrek (Uczciwy przedmieszczanin kraśnicki, manifestant); Mikołaj Kawka (Uczciwy przedmieszczanin kraśnicki, pozwany); Żona Mikołaja Kawki (Sprawczyni)",
        "kategoria": "Dekret / Manifestacja o zerwanie komplanacji",
        "opis_sprawy": "Dokończenie dekretu w sprawie Wojciecha Trujczaka przeciw Jakubowi Pyzikowi (sąd skazuje aktora na 2 grzywny sądowi per medium i więzienie za niesłuszne pozywanie i odebranie bydła). Poniżej początek manifestacji Józefa Wiatrka przeciw Mikołajowi Kawce, którego żona zerwała i skasowała wcześniejszą komplanację (ciąg dalszy na fol. 155v).",
        "kwoty_i_podatki": "2 grzywny (aktor Sądowi per medium)",
        "transkrypcja": (
            "[fol. 155r]\n"
            "...że płaca przywłaszczona została dlatego słaba do roboty, Sąd nasz uważywszy między stronami kontrowersyą nakazuie ażeby aktor za niewinną winę y niesłuszne pozywanie ma dać pozwanemu grzywien dwie Sądowi per medium, y bydło swoie powinien odebrać z aresztu ponieważ aktor żadney pretensyi nie ma do pozwanego, po przeczytanym Dekrecie aktor ma puść na dobrowolne więzienie y putey siedzieć będzie pokiey strony y Sąd nie uspokoi mocą zwierzchności naszey przykazuiemy.\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Jozef Wiatrek P[rzedmieszczanin] K[raśnicki] solenie y jak naysole[mniey] manifestował się y protestował przeciw uczciwemu Mikołaiowi Kawce P[rzedmieszczaninowi] K[raśnickiemu] oto jako Manifestant chciał się zgodnym sposobem zgodzić y do komplanacyi przystąpił. Więc według Prawa Maydeb[urskiego] jako prawdziwy prawu podległy y do expensy nie chcąc przyprowadzić, żona Mikołaia Kawki komplanacyią zerwała y skasowała w ktorey materyi według dawnego prawa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 317,
        "pagina": "fol. 155v",
        "data_rok": "1760 (9 VII)",
        "osoby_i_podmioty": "Józef Wiatrek (Manifestant); Mikołaj Kawka (Pozwany); Jan Szubertowski (Sławetny ławnik kraśnicki, strona); Jan Zdybł [Jan Zdyb] (Sławetny pierwszy cechmistrz kuśnierski, podpis krzyżykiem); Łukasz Knieszowski (Sławetny prezydent); Mikołaj Biegaj (Dawny rajca); Antoni Pilaszkiewicz (Ławnik kraśnicki)",
        "kategoria": "Manifestacja (koniec) / Komplanacja cechmistrza",
        "opis_sprawy": "Dokończenie manifestacji Józefa Wiatrka przeciw Mikołajowi Kawce (kara 10 grzywien i 3 dni wieży wg dawnego zwyczaju). Poniżej komplanacja zawarta między ławnikiem Janem Szubertowskim a pierwszym cechmistrzem kuśnierskim Janem Zdybłem (+) o kożuch, za pośrednictwem komplanatorów: prezydenta Łukasza Knieszowskiego, dawnego rajcy Mikołaja Biegaja i ławnika Antoniego Pilaszkiewicza, pod wadium 100 grzywien i ćwierć roku wieży.",
        "kwoty_i_podatki": "10 grzywien + 3 dni wieży (Kawka); 100 grzywien + ćwierć roku wieży (wadium)",
        "transkrypcja": (
            "[fol. 155v]\n"
            "...jako dawny zwyczay Prawo uczy na zniewagę Manifestantowi grzywien 10 Sądowi per medium y wieży dni trzy, w ktorey materyi Manifestant maiąc tak wielką krzywdę iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu.\n"
            "Poniewasz Sław[etny] Jan Szubertowski Ł[awnik] K[raśnicki] maiąc prawo z Sław[etnym] Janem Zdybłem kunsztu kuśniers[kiego] pierwszego Cechmistrza, racyione ruszenia kożucha zadaney, ale wyży wyrażony Jan Zdybł upokorzony uprosił sobie ludzi godnych na komplanacyią Sławet[nych] Mężow Łukasza Knieszowskiego Prezyd[enta] na ten czas, Mikołaia Biegaja Raycy dawnego, Antoniego Pilaszkiewicza Ł[awnika] K[raśnickiego] ktorzy to komplanatorowie założyli Vadium pod sto grzywnami y wieży ćwierć roku jeżeli by strona ponowiła kiedykolwiek lub wyży wyrażonego sukcessorowie na potym będący Sław[etnemu] Janowi Szubertowskiemu, na co dla lepszey wiary y uwagi jako nie umieiący pisać Jan Zdyb znakiem krzyża świętego utwierdza:\n"
            "Jan Zdyb (+)"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 318,
        "pagina": "fol. 156r",
        "data_rok": "1760 (14 VII)",
        "osoby_i_podmioty": "Tomasz Woźnicki [Tomasz Woznicka] (Pracowity aktor); Józef Maciuszyński (Sławetny z Radomyśla, aktor); Marianna Frankiewiczowa (Córka urodzonego organisty Dominika, obwiniona); Dominik Frankiewicz (Urodzony organista); Franciszka Młynarczykówna (Panna, obwiniona)",
        "kategoria": "Sprawa o kradzież 6 talarów",
        "opis_sprawy": "Wpis z poniedziałku po św. Małgorzacie (14 VII 1760 r.): sprawa pracowitego Tomasza Woźnickiego i sławetnego Józefa Maciuszyńskiego z Radomyśla przeciw córce urodzonego organisty Dominika — Mariannie — oraz pannie Franciszce Młynarczykównie o wyjęcie 6 talarów z białego żupana w gatkach (ciąg dalszy na fol. 156v).",
        "kwoty_i_podatki": "6 talarów (przedmiot sporu)",
        "transkrypcja": (
            "[fol. 156r]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria Secunda post Festum Sactae Margarit[ae] 1760 anno.\n"
            "W sprawie przez Pracowitego Tomasza Woznickiego y Sław[etnego] Jozefa Maciuszyńskiego z Radomyśla aktorow sprawy z iedney, a pozwanych y obwinionych urodzonego Dominika organisty corki na imię Marianny y Franciszki Młynarczykowny Panny z drugiey osobiście, a to racyione aktorow wyjętych pieniędzy Talerow no 6 jako się aktorowie skarżyli. Lubo obwinione, osobliwie Franc[iszka] Młynarczykowna przyznała się że przy mnie Pracowity Tomasz Woznicka w gatkach zawinął pieniądze jako się sam aktor przyznał, y Franciszka Młynarczykowna przyznała że tenże samo biały żupan a nie inny, a do tego Panienki nie powinny chodzić po nocy y nikogo nie słuchać y nie dać się uwodzić, a osobliwie Pracowity Tomasz Woznicka przyznał się przed Sądem naszym jako Sław[etny] Jozef Maciuszyński przez wszystek czas miał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 319,
        "pagina": "fol. 156v",
        "data_rok": "1760 (14 VII)",
        "osoby_i_podmioty": "Franciszka Młynarczykówna (Panna, obwiniona); Marianna Frankiewiczowa (Organistanka, obwiniona); Tomasz Woźnicki [Tomasz Woznicka] (Pracowity aktor); Józef Maciuszyński (Sławetny z Radomyśla)",
        "kategoria": "Dekret o przysięgę / Odesłanie do Radomyśla",
        "opis_sprawy": "Dokończenie dekretu w sprawie 6 talarów: obwinione Marianna Frankiewiczowa organistanka i Franciszka Młynarczykówna mają złożyć przysięgę oczyszczającą, że nie wzięły pieniędzy; sprawę sławetnego Józefa Maciuszyńskiego sąd odsyła do miasta Radomyśla, natomiast pracowity Tomasz Woźnicki za odmowę przysięgi na Panny ma zapłacić 4 grzywny sądowi per medium.",
        "kwoty_i_podatki": "4 grzywny (Woźnicki Sądowi per medium)",
        "transkrypcja": (
            "[fol. 156v]\n"
            "...pieniądze y trzymał, a do tego Franciszka Młynarczykowna obwiniona przyznała się że dwa razy miała w ręku pieniądze tak beaty jako y chapsianki. Sąd nasz skłoniwszy się do sprawiedliwości nakazaniem ażeby obwinione Marianna Frankiewiczowa organistanka, y Franciszka Młynarczykowna powinny przysiąc w tę rotę: jako my będąc z aktorem pracowitym Tomaszem Woznicką Talerow bitych temuż nie skradliśmy ani o nich wiemy ktoby ich skradł, y do żadney złey rzeczy pracowity Tomasz Woznicka nie namawiał nas, y przeciwko Przykazaniu Boskiemu nie zgrzeszyliśmy y gotowismy przysiąc rzetelnie ażeby nas Pan Bog na strasznym sądzie nie karał. Strony zaś Sław[etnego] Jozefa Maciuszyńskiego remissę Sąd nasz oddaie do Miasta Radomysla a to racyione jako na sobie krobialkę nosił kiedy Pracowity Tomasz tańcował z obwinionemi. Aktor pracowity za nie słuszne weks tychże Panienek, poniewasz w sądzie naszym przyznał się że ja nie chcę przysięgać na tę Panny żeby skradły ma dać stronie grzywien 4 Sądowi per medium instantaneo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 320,
        "pagina": "fol. 157r",
        "data_rok": "1760 (15 VII)",
        "osoby_i_podmioty": "Franciszek Barankiewicz (Sławetny ławnik kraśnicki, aktor); Andrzej Rzatkowski (Sławetny exaktor kraśnicki, pozwany); Sebastian Zdybł [Sobestyan Zdybł] (Uczciwy mieszczanin kraśnicki, pozwany)",
        "kategoria": "Sprawa o podkupienie wieprzów",
        "opis_sprawy": "Wpis z wtorku po św. Małgorzacie (15 VII 1760 r.): sprawa ławnika Franciszka Barankiewicza przeciw exaktorowi Andrzejowi Rzatkowskiemu i mieszczaninowi Sebastianowi Zdybłowi o ciche podkupienie wieprzów z naruszeniem prawa magdeburskiego (exaktor zostaje skazany na 4 grzywny sądowi per medium; ciąg dalszy na fol. 157v).",
        "kwoty_i_podatki": "4 grzywny (Rzatkowski Sądowi per medium)",
        "transkrypcja": (
            "[fol. 157r]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 3tia post Festu[m] Sanctae Margarit[ae] Virg[inis] et Martiris 1760 anno.\n"
            "W sprawie przez Sław[etnego] Fran[ciszka] Barankiewicza Ł[awnika] K[raśnickiego] aktora sprawy z iedney, a pozwanych Sław[etnego] Andrzeia Rzatkowskiego Exaktora Kraśn[ickiego] y uczciwego Sobestyana Zdybła M[ieszczanina] K[raśnickiego] z drugiey osobiście, a to racyione wieprzow podkupienia jako się aktor skarżył przed Sądem naszym, a pozwany Sobestyan exkurował się lubo targował ale targu nie dobił, a pozwany targowawszy Andrzey Rzatkowski kupił y wziął do domu swego. Sąd nasz ninieyszy skłoniwszy się do sprawiedliwości nakazuie ażeby pozwani naprzod Sław[etny] Andrzey Rzatkowski wiedząc dobrze o tym że aktor targował wieprzki y do tego aktor obligował pozwanego Andrzeia Rzatkowskiego ażeby stronie aktorowi oznaymił, a pozwany prawie cichym sposobem kupił y stargował co przeciwko Prawu Maydeb[urskiemu] uczynił powinien dać za to grzywien 4 Sądowi per medium."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 321,
        "pagina": "fol. 157v",
        "data_rok": "1760 (15 VII)",
        "osoby_i_podmioty": "Sebastian Zdybł [Sobestyan Zdyb] (Pozwany); Andrzej Rzatkowski (Pozwany); Franciszek Barankiewicz (Aktor); Łukasz Knieszowski (Sławetny pisarz kraśnicki, aktor); Tomasz Młynarczyk (Uczciwy dziesiętnik, pozwany); Matyasz Kawka (Uczciwy przedmieszczanin kraśnicki, pozwany); Pawlicki [Sebastian Pawlicki] (Wzmiankowany)",
        "kategoria": "Dekret o podkupienie / Sprawa o zniesławienie urzędnika",
        "opis_sprawy": "Dokończenie dekretu (Sebastian Zdybł za złamanie aresztu ma dać 3 grzywny sądowi per medium, obaj pozwani mają przeprosić i iść na dobrowolne więzienie pod wadium 14 grzywien i 4 tygodni wieży). Poniżej początek sprawy pisarza Łukasza Knieszowskiego przeciw dziesiętnikowi Tomaszowi Młynarczykowi i przedmieszczaninowi Matyaszowi Kawce o pomówienie, że wziął 3 tynfy od Pawlickiego (ciąg dalszy na fol. 158r).",
        "kwoty_i_podatki": "3 grzywny (Zdybł); 14 grzywien + 4 niedziele wieży (wadium); 3 tynfy (przedmiot pomówienia)",
        "transkrypcja": (
            "[fol. 157v]\n"
            "...Pozwany zaś Sobestyan Zdyb że aresztu nie słuchał y wieprze wydał z domu co uczynił przeciwko Prawu ma dać grzywien 3 Sądowi per medium ponieważ powinien dotrzymać pierwszego kupca a innemu nie przedawać y do tego pozwani aktorowi solenną uczynić powinni Deprekacyią, po przeczytanym Dekrecie pozwani powinni puść na dobrowolne więzienie y puty siedzieć będą pokiey stronę y Sąd nie uspokoią, na potym zaś Sąd nasz naznacza Vadium pod grzywnami czworo czternaście grzywien y wieży niedziel 4 jeżeli kiedy taka się zdarzy okazya podkupienia, aktor kontentował się Dekretem pozwani kontentowali się Dekretem tymże.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Sławet[nego] Łukasza Knieszowskiego Pisar[za] Kraśni[ckiego] aktora sprawy z iedney, a pozwanych uczciwych Tomasza Młynarczyka dziesiętnika y Matyasza Kawki Przed[mieszczanina] Kraśni[ckiego] a to racyione zadania aktorowi jakoby miał wziąć od Pawlickiego tynfow 3. Sąd nasz uważywszy między stronami kontrowersyą nakazuie ażeby za dyfamacyą aktora Tomasz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 322,
        "pagina": "fol. 158r",
        "data_rok": "1760 (15 VII)",
        "osoby_i_podmioty": "Tomasz Młynarczyk (Dziesiętnik, pozwany); Matyasz Kawka (Pozwany); Łukasz Knieszowski (Pisarz, aktor); Jan Szubertowski (Sławetny ławnik kraśnicki, aktor); Bartłomiej Łasiński [Bartłomiej Łatka?] (Mieszczanin kraśnicki, pozwany)",
        "kategoria": "Dekret o zniesławienie urzędnika / Dylacja",
        "opis_sprawy": "Dokończenie dekretu w sprawie pisarza Łukasza Knieszowskiego (Tomasz Młynarczyk ma zapłacić 5 grzywien za oszczerstwo wobec urzędnika, a Matyasz Kawka 4 grzywny i 1 dzień więzienia, z ostrzeżeniem pod wadium 14 grzywien i 4 tygodni wieży dla pospólstwa). Poniżej początek sprawy ławnika Jana Szubertowskiego przeciw Bartłomiejowi Łasińskiemu o dyfamację (ciąg dalszy na fol. 158v).",
        "kwoty_i_podatki": "5 grzywien (Młynarczyk); 4 grzywny + 1 dzień więzienia (Kawka); 14 grzywien + 4 niedziele wieży (wadium)",
        "transkrypcja": (
            "[fol. 158r]\n"
            "...Tomasz Młynarczyk dziesiętnik ma dać grzywien 5 Sądowi per medium za to że o urzędnikach gadał nie słusznie, także Matyasz Kawka ma dać grzywien 4 Sądowi per medium y więży siedzieć będzie dzień jeden, ażeby na potym według przysięgi swoiey mieyskiey o Magistracie nie szemrali, na potym zaś Vadium zapisuie się jeżeli kiedy kolwiek ktoren z pospulstwa o tym szemrać będzie Vadium zapisuie się pod grzywnami czworo czternaście y wieży niedziel cztery, aktor kontentował się Dekretem także y pozwani.\n"
            "Sub eodem actu\n"
            "W sprawie przez Sław[etnego] Jana Szubertowskiego Ław[nika] Kraśni[ckiego] aktora sprawy z iedney, a pozwanego Bartłomieia Łasińskiego [Łatki?] M[ieszczanina] K[raśnickiego] a to racyione Dyffamacyi aktora jako by miał mówić że ja za Szubertowskiego dam złotych sto, jako się aktor skarżył przed Sądem naszym y do tego aktor pozywał razy trzy lecz za trzecim razem stanął, Sąd nasz obopulny daie Dylacyą do poniedziałku następuiącego ażeby obie strony z lepszemi stawali dokumentami na inkwizycyią y stawać obie strony bez pozwu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 323,
        "pagina": "fol. 158v",
        "data_rok": "1760 (21 VII)",
        "osoby_i_podmioty": "Bartłomiej Łasiński [Bartłomiej Łatka?] (Contumax); Franciszek Barankiewicz (Sławetny ławnik kraśnicki, manifestant); Kazimierz Młynarski (Sławetny cechmistrz, pozwany)",
        "kategoria": "Dekret zaoczny / Manifestacja o naruszenie komplanacji",
        "opis_sprawy": "Dokończenie dekretu zaocznego przeciw Bartłomiejowi Łasińskiemu (4 grzywny i więzienie za kłódką). Poniżej wpis z poniedziałku przed św. Marią Magdaleną (21 VII 1760 r.): manifestacja ławnika Franciszka Barankiewicza przeciw cechmistrzowi Kazimierzowi Młynarskiemu o lekceważenie i naruszenie komplanacji zawartej w Trybunale Zamoyskim (ciąg dalszy na fol. 159r).",
        "kwoty_i_podatki": "4 grzywny (zaoczny)",
        "transkrypcja": (
            "[fol. 158v]\n"
            "...Lecz zaś za nieposłuszeństwo prawa pozwany Contumax zostaie y powinien dać grzywien 4 y puść na więzienie za kłudkę y poty siedzieć będzie pokiey Sąd nie uspokoi.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cra[snicense] Feria Secunda ante Festu[m] Sact[ae] Mariae Magdalen[ae] 1760 anno.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter Sław[etny] Fran[ciszek] Barankiewicz Ł[awnik] K[raśnicki] solenie y jak naysolemniey manifestował się y protestował przeciw Sław[etnego] Kazimierza Młynarskiego oto jako maiąc Manifestant komplanacyią z Kazimierzem Młynarskim strony gruntu alias łąki y ćwierci a ta komplanacyia była nie tu w Kraśniku ale w Trybunale Zamoyskim, y tę komplanacyią obie strony kontentowały się z podpisem rąk swoich jako żaden do żadnego na potym nie będzie miał pretensyi sub vadio grzywien y więzienia jako..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 324,
        "pagina": "fol. 159r",
        "data_rok": "1760 (21 VII)",
        "osoby_i_podmioty": "Kazimierz Młynarski (Cechmistrz, pozwany); Franciszek Barankiewicz (Ławnik, manifestant)",
        "kategoria": "Manifestacja o naruszenie komplanacji i obelgi",
        "opis_sprawy": "Dokończenie manifestacji Franciszka Barankiewicza przeciw Kazimierzowi Młynarskiemu: pozwany lekceważył komplanację, nosił ją po mieście i gospodach, dając do czytania osobom niepiśmiennym, a w rezydencji burmistrza przy urzędnikach oraz po gospodach lżył manifestanta słowami „bestyo, kanalio, huncwot, ty złodzieju” (ciąg dalszy na fol. 159v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 159r]\n"
            "...jako komplanacya świadczy będzie y nie dosyć na tym Kazimierz Młynarski komplanacyą zgwałcił gdyż po mieście nosił y dawał czytać tym ktorzy nie umieią czytać y na tysie też komplanacyą nosił y prezentował nie w urzędzie y tych ktorym dawał czytać komplanacyią publikował y gonił za niemi na co inkwizycye będą y nie kontentuie się tym Sław[etny] Manifestant lżył mówiąc ty złodzieju ja tobie stołek bym aresztował w urzędzie, więc te słowa nie godziwe Manifestant inkwizycyami dowodzić będzie, także w rezydencyi Burm[istrza] Manifestanta beształ mówiąc te słowa Bestyo ty psie niegodzien wiary w czym Manifestant oświadczył się urzędnikami na ten czas będącemi jako y po gospodach Manifestanta Kazimierz Młynarski beształ y łajał mówiąc kanalio Huncwot Bestyo y cokolwiek do ust przyszło łajał Manifestanta także y na publikę Manifestant inkwizycyami dowodzić będzie w ktorey materyi Manifestant..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 325,
        "pagina": "fol. 159v",
        "data_rok": "1760 (21 VII)",
        "osoby_i_podmioty": "Franciszek Barankiewicz (Ławnik, manifestant); Wojciech Drąś [Wojciech Droś] (Uczciwy przedmieszczanin kraśnicki, wnioskodawca kondescensji); Antoni Pilaszkiewicz (Sławetny ławnik kraśnicki); Adam Radła (Sławetny ławnik kraśnicki); Łukasz Pałka (Uczciwy sąsiad miedzy); Wojciech Pałka (Sąsiad miedzy); Mikołaj Nowak (Sąsiad); Antoni Tokarczyk [Antoni Tokarz] (Sąsiad); Wojciech Wiatrek (Sąsiad)",
        "kategoria": "Manifestacja (koniec) / Kondescensja gruntu",
        "opis_sprawy": "Zakończenie manifestacji Franciszka Barankiewicza przeciw Kazimierzowi Młynarskiemu. Poniżej kondescensja wyprowadzona przez przedmieszczanina Wojciecha Drąsia z udziałem ławników Antoniego Pilaszkiewicza i Adama Radły na grunt między Łukaszem Pałką a Wojciechem Pałką, w obecności sąsiadów Mikołaja Nowaka, Antoniego Tokarczyka i Wojciecha Wiatrka (ciąg dalszy na fol. 160r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 159v]\n"
            "...Manifestant maiąc tak wielką krzywdę y kalumnią jako naysolemniey iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu.\n"
            "Kondescensyia wyprowadzona przez uczciwego Woyciecha Drosia P[rzedmieszczanina] K[raśnickiego] ktory przyszedłszy do Urzędu naszego uprosił sobie Sław[etnych] Mężow Antoniego Pilaszkiewicza y Adama Radła Ław[nikow] Kraśni[ckich] ktorzy to Mężowie wyszedłszy na grunt położenie jego jako od rzeki do puł sznura na łokci dwa, od puł sznura do przyponkow na łokiec jeden uczciwy Łukasz Pałka przesiekł z drugą stronę Woyciech Pałka środka taki przesiekł na łokiec jeden wszerz, wzdłuż na sążni 4, y ciż sami wyży wyrażeni Mężowie uznali krzywdę Woyciechowi Drosiowi, y sąsiedzi przyznali jako Mikołay Nowak, Antoni Tokarczyk, Woyciech Wiatrek że uczciwy Łukasz Pałka..."
        ),
        "link_swa": LINK_SWA,
    },
]

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordów Partii 13 do {OUTPUT_PATH}")
