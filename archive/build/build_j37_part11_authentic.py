import json
import os

OUTPUT_PATH = "/home/ubuntu/workspace/Gen/main_data_j37_part11.json"
LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 251,
        "pagina": "fol. 123r",
        "data_rok": "1760 (31 III)",
        "osoby_i_podmioty": "Sebastian Piaskowski [Sobestyan Piaskowski] (Uczciwy przedmieszczanin kraśnicki, posiadacz); Józef Putko [Józef Puth] (Uczciwy sąsiad miedzy); Matyasz Fruga (Uczciwy mieszczanin kraśnicki, sąsiad miedzy); Józef Pora (Uczciwy, bez pretensji)",
        "kategoria": "Oświadczenie o posiadaniu gruntu",
        "opis_sprawy": "Oświadczenie przedmieszczanina Sebastiana Piaskowskiego o posiadaniu od 16 lat całego sznura roli na Stawisku (między Józefem Putkiem a Matyaszem Frugą), który własnym sumptem uprawiał i nawoził, a na którym wystawił chałupę, przy zrzeczeniu się pretensji przez Józefa Porę (ciąg dalszy na fol. 123v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 123r]\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Sobestyan Piaskowski Przed[mieszczanin] Kraśn[icki] zeznał do naszego Urzędu jako trzymaiący sznur cały na Stawisku leżący między miedzami z iedney strony uczciwego Jozefa Putka, z drugiey strony uczciwego Matyasza Frugi Mieszcza[nina] Kraśn[ickiego], y trzymaiąc tyle lat to iest lat 16 pod swoią dyspozycyą, ktoren to grunt nie iest zaprzedany, ale od tegoż wyrażonego Sobestyana zawzdy uprawiany y gnoiony, y do tego sznuru uczciwy Jozef Pora czyni się sukcessorem nie maiąc do niego żadney pretensyi, ani żadnego zapisu. Z tey racyi uczciwemu Sobestyanowi Piaskowskiemu Urząd nasz wiecznemi czasy nadaie y jego czyni sukcessorem y do tego grunt sobie kupił y chałupę swoim sumptem wystawił..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 252,
        "pagina": "fol. 123v",
        "data_rok": "1760 (17 IV)",
        "osoby_i_podmioty": "Sebastian Piaskowski (Posiadacz); Antoni Pilaszkiewicz (Sławetny ławnik kraśnicki); Michał Krzywicki [Michał Ignacy Krzywicki] (Zacnie sławetny wójt kraśnicki); Herszko Lewkowicz (Starozakonny obywatel kraśnicki, nabywca); Chaim Aktewicz [Chaim Ickowicz?] (Starozakonny zbywca); Frejda (Starozakonna małżonka Chaima); Zatarka (Starozakonny sąsiad miedzy); Grzegorz Pilaszkiewicz (Sławetny burmistrz); Adam Radła (Sławetny ławnik kraśnicki)",
        "kategoria": "Zapis własności / Intromisja domu",
        "opis_sprawy": "Dokończenie wpisu Sebastiana Piaskowskiego (przy ławniku Antonim Pilaszkiewiczu i wójcie Michale Ignacym Krzywickim). Poniżej sesja z czwartku przed Niedzielą Miłosierdzia (17 IV 1760 r.): intromisja starozakonnego Herszka Lewkowicza do połowy domostwa kupionego od małżonków Chaima Aktewicza i Frejdy za 230 zł (między Zatarką a kupcem), przy burmistrzu Grzegorzu Pilaszkiewiczu oraz ławnikach Antonim Pilaszkiewiczu i Adamie Radle.",
        "kwoty_i_podatki": "230 złt (cena połowy domostwa)",
        "transkrypcja": (
            "[fol. 123v]\n"
            "...kupił, y dotychczas jak może czynsze z skarbu y miasta odprawuiący przy tym zapisie był Sław[etny] Antoni Pilaszkiewicz Ławnik Kraśn[icki], Zacnie Sław[etny] Michał Ignacy Krzywicki Woyt Kraśnicki.\n"
            "Actum Coram Officio Advocatiali Scabinali et Consulari Jurato Crasn[icense] Feria 5ta ante Dominicam Misericordiae proxima Anno Domini 1760.\n"
            "Intromissyia wyprowadzona przez Starozakonnego Herszka Lewkowicza obywat[ela] Kraśni[ckiego], ktory kupił puł Domostwa od Starozakonnego Chaima Aktewicza y Freydy małżonkow za sumę złot 230 między miedzami z iedney strony Starozakonnego Zatarki, z drugiey strony kupca a puł sieni, na tey Intromisyi byli Sław[etni] Mężowie Grzegorz Pilaszkiewicz Bur[mistrz], Antoni Pilaszkiewicz, Adam Radła Ławn[icy] Kraśni[ccy]."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 253,
        "pagina": "fol. 124r",
        "data_rok": "1760 (17 IV)",
        "osoby_i_podmioty": "Aaron Cudykiewicz (Starozakonny arendarz kraśnicki, manifestant); Wechna (Żona Aarona, arendarka); Szymon Marszałkowski (Śp. zacnie sławetny wójt kraśnicki, dłużnik); Marcin Morel (Sławetny)",
        "kategoria": "Manifestacja wierzytelności po zmarłym",
        "opis_sprawy": "Manifestacja arendarzy kraśnickich Aarona Cudykiewicza i jego żony Wechny dochodzących długów pozostałych po śp. wójcie Szymonie Marszałkowskim (m.in. 30 tynfów = 38 zł na bekieszę z futrem i sukno, 5 tynfów = 6 zł 10 gr pożyczki w Zamościu przy Marcinie Morelu, 6 zł za półkorca pszenicy, 22 zł 15 gr na wymiar oraz 32 zł za owies; ciąg dalszy na fol. 124v).",
        "kwoty_i_podatki": "38 złt (bekiesza); 6 złt 10 gr (Zamość); 6 złt (pszenica); 22 złt 15 gr (wymiar); 32 złt (owies)",
        "transkrypcja": (
            "[fol. 124r]\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter Starozakonny Aaron Cudykiewicz y Wechna żona jego Arendarz Kraśnicki, ktory ma racyą do Świętey Pamięci Zacnie Sławet[nego] Szymona Marszałkowskiego Woyta Miasta Kraśnika y sukcessyi jego na ktorey maią dług. Naprzod pożyczanym sposobem pożyczył Nieboszczyk na Bekieszę Tynf[ów] 30 to iest na sukno y futro, to czyni złot 38. Item tenże Nieboszczyk pożyczył u arendarza wyży wyrażonego w Zamościu prawiąc z Sław[etnym] Marcinem Morelem Tynf[ów] 5, to czyni złot 6 gro 10. Item tenże Nieboszczyk wziął na Boże Narodzenie y Święto Wielkanocne u arendarza pszenicy półkorca za ktore pszenicy należy złot 6. Item tenże Nieboszczyk wziął w wymiaru u arendarza pszenicy na ktoren wymiar należy złot 22 y g[r] 15. Item na Pański y skarbowy owies wziął Nieboszczyk u arendarza złot 32..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 254,
        "pagina": "fol. 124v",
        "data_rok": "1760 (17 IV)",
        "osoby_i_podmioty": "Aaron Cudykiewicz (Arendarz, manifestant); Wechna (Żona Aarona, manifestantka); Majer Markowicz [Mayez Markowicz] (Starozakonny obywatel kraśnicki, nabywca); Gitla Dawidowiczowa (Żona Majera, nabywczyni); Lewek Dawidowicz (Starozakonny zbywca); Matrofla Gałdowa [Małżonka Gatdy?] (Starozakonna zbywczyni); Jankiel Abramowicz (Starozakonny sąsiad miedzy)",
        "kategoria": "Manifestacja wierzytelności / Intromisja domu",
        "opis_sprawy": "Dokończenie manifestacji Aarona Cudykiewicza i Wechny (rozliczenie 22 zł i 10 zł za owies oraz 2 tynfów na dom). Poniżej intromisja starozakonnych Majera Markowicza i Gitli Dawidowiczowej do domostwa z placem na targowisku kupionego za 330 zł od Lewka Dawidowicza i Matrofli [Gałdowej?] między Janklem Abramowiczem a drugim sąsiadem (ciąg dalszy na fol. 125r).",
        "kwoty_i_podatki": "22 złt + 10 złt (owies); 2 tynfy (dom); 330 złt (cena domostwa)",
        "transkrypcja": (
            "[fol. 124v]\n"
            "...na ten owies dał arendarzowi złotych dwadzieścia y dwa dico 22, reszty zostaie u Nieboszczyka arendarzowi złot 10. Item tenże Nieboszczyk wziął u arendarza na potrzebę do Domu Tynf[ów] 2. W ktorey Materyi Starozakonny wyży wyrażony Aaron Cudykiewicz z żoną swoią Wechną oświadczyli się y do skutku ażeby ich sprawa była przyprowadzona iterum atque iterum manifestat et protestat. Co iest do akt ninieyszych przyięto y zapisano.\n"
            "Sub eodem actu\n"
            "Intromissyia wyprowadzona przez Starozakonnego Mayeza Markowicza y żony jego Gitli Dawidowiczowey obywat[elów] Kraśni[ckich], którzy przez Urząd nasz Woytowski y Ławniczy kupili Domostwo y z placem na targerym za sumę złotych Pols[kich] 330 od Starozakonnego Lewka Dawidowicza y Matrofli Gałdy, ktore to domostwo leży między miedzami z iedney strony Starozakonnego Jankla Abramowicza..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 255,
        "pagina": "fol. 125r",
        "data_rok": "1760 (17 IV)",
        "osoby_i_podmioty": "Jubin (Starozakonny krawiec, sąsiad miedzy); Majer Markowicz (Nabywca); Grzegorz Pilaszkiewicz (Sławetny burmistrz kraśnicki); Antoni Pilaszkiewicz (Sławetny ławnik kraśnicki); Adam Radła (Sławetny ławnik kraśnicki); Walenty Rachoń [Walenty Rachun] (Uczciwy manifestant); Kazimierz Rachoń [Kazimierz Rachun] (Brat Walentego, manifestant); Marcinowa Morelowa [Elżbieta Morelowa] (Sławetna wdowa, pozwana)",
        "kategoria": "Intromisja domu / Manifestacja o zniesławienie",
        "opis_sprawy": "Dokończenie intromisji Majera Markowicza (od strony krawca Jubina, przy burmistrzu Grzegorzu Pilaszkiewiczu oraz ławnikach Antonim Pilaszkiewiczu i Adamie Radle). Poniżej początek manifestacji braci Walentego i Kazimierza Rachoniów przeciw sławetnej wdowie Marcinowej Morelowej o pomówienie ich o nocną kradzież siana ze stodoły (ciąg dalszy na fol. 125v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 125r]\n"
            "...z drugiey strony Starozakonnego Jubina krawca, y to Domostwo z placem jak dawno iest ograniczone za Antecessorow Mayeza Markowicza obywat[ela] Kraśni[ckiego], na tey Intromisyi byli Sław[etni] Grzegorz Pilaszkiewicz Burm[istrz] Kraśni[cki], Antoni Pilaszkiewicz, Adam Radła Ław[nicy] Kraśni[ccy].\n"
            "Sub eodem actu\n"
            "Przed Urzędem y aktami ninieyszemi W[oytowsko] Ł[awniczemi] stanąwszy personaliter uczciwy Walenty Rachoń y z Bratem swoim Kazimierzem tegoż imienia solenie y jak naysolemniey manifestowali y protestowali przeciw Sław[etney] Marcinowi Morelowi wdowy, ktora zapomniawszy Boiaźni Pana Boga y miłości bliźniego zadała Manifestantom jakoby mieli nocnym sposobem siano..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 256,
        "pagina": "fol. 125v",
        "data_rok": "1760 (19 IV)",
        "osoby_i_podmioty": "Walenty Rachoń (Uczciwy brat rodzony, aktor); Kazimierz Rachoń (Urodzony brat rodzony, aktor); Marcinowa Morelowa [Elżbieta Morelowa] (Sławetna wdowa, pozwana)",
        "kategoria": "Manifestacja / Sprawa o zniesławienie",
        "opis_sprawy": "Dokończenie manifestacji braci Rachoniów przeciw Marcinowej Morelowej (żądają przeprowadzenia inkwizycji). Poniżej wpis z soboty przed Niedzielą Miłosierdzia (19 IV 1760 r.): sprawa braci Walentego i Kazimierza Rachoniów przeciw Marcinowej Morelowej wdowie o niesłuszne posądzenie o kradzież siana z parobkiem ze stodoły pozwanej (ciąg dalszy na fol. 126r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 125v]\n"
            "...ukraść z stodoły własny iey z parobkiem, iusz sami Manifestanci nie czuiąc się do tego, u tey materyi nie chcą Sław[etney] Marcinowey Morelowey dokazać inkwizycyami w czym Manifestanci oto obliguią ażeby dokazała jako z stodoły siano skradli, iterum atque iterum manifestat et protestat.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras[nicense] Die Sabatho ante Dominicam Misericordiae Anno Domini 1760.\n"
            "W sprawie przez uczciwego Walentego Rachonia y urodzonego Kazimierza Braci Rodzonych aktorow sprawy z iedney, a pozwaney Sław[etney] Marcinowey Wdowy o to racyione zadania aktorom złodzieystwa jakoby mieli nocnym sposobem brać z stodoły pozwaney siano z parobkiem, do ktorey się winy aktorowie nie czuiąc, Sąd nasz uważywszy między stronami..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 257,
        "pagina": "fol. 126r",
        "data_rok": "1760 (19 IV)",
        "osoby_i_podmioty": "Kazimierz Rachoń [Kazimierz Rachun] (Urodzony, z parobkiem); Walenty Rachoń [Walenty Rachun] (Uczciwy); Marcinowa Morelowa [Elżbieta Morelowa] (Sławetna mieszczka kraśnicka); Antoni Pilaszkiewicz (Sławetny ławnik); Grzegorz Jardzik (Świadek)",
        "kategoria": "Dylacja / Dekret / Przeprosiny (Deprekacja)",
        "opis_sprawy": "Dokończenie dylacji w sprawie Rachoniów z Marcinową Morelową (nakazanie przysięgi Kazimierzowi Rachoniowi i parobkowi w poniedziałek oraz stawienia Antoniego Pilaszkiewicza i Grzegorza Jardzika). Poniżej ugoda i publiczne przeprosiny (deprekacja z upadnięciem do nóg!) ze strony Marcinowej Morelowej wobec braci Rachoniów (ciąg dalszy na fol. 126v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 126r]\n"
            "...kontrowersyą nakazuie ażeby osobliwie Kazimierz Rachun z parobkiem był gotowy do juramentu na poniedziałek następuiący, z tey racyi daie Dylacyą, także y raz zostawuie pozwaney do Sław[etnego] Antoniego Pilaszkiewicza z tey racyi że od Grzegorza Jardzika słyszał, ażeby go dla lepszey informacyi Sądowi naszemu stawił dla dalszey obrazy Pana Boga y kłótni sąsiedzkiey y wszystkie strony ażeby na termin następuiący bez pozwu stawali.\n"
            "Sub eodem actu.\n"
            "Poniewasz między uczciwym Walentym y urodzonym Kazimierzem Rachuniami Braci Rodzonemi y Sławet[ną] Marcinową Morelową Mieszczanką Kraśnicką lubo zadano iest wyży wyrażonym nie godziwą akcyą y iusz stanął Dekret Dylacionis ażeby urodzony Kazimierz sumieniem poprawił na ktorego nic się z tego nie pokazało, y sama Marcinowa Morelowa przed Sądem naszym zeznała y wróciła Honor publi-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 258,
        "pagina": "fol. 126v",
        "data_rok": "1760 (28 IV)",
        "osoby_i_podmioty": "Kazimierz Rachoń [Kazimierz Rachun] (Podpis krzyżykiem); Walenty Rachoń [Walenty Rachun] (Podpis krzyżykiem); Elżbieta Morelowa [Marcinowa Morelowa] (Podpis krzyżykiem); Chaskiel Zelikowicz [Haskiel Zelikowicz] (Starozakonny kupiec i obywatel kraśnicki, aktor); Grzegorz Jardzik (Młodzian posiadający posesję w mieście, obwiniony)",
        "kategoria": "Ugoda pod wadium / Sprawa o kradzież pasów",
        "opis_sprawy": "Dokończenie ugody między braćmi Rachoniami (+) a Elżbietą Morelową (+) po uroczystym przeproszeniu pod wadium 14 grzywien i 2 niedziel wieży. Poniżej wpis z poniedziałku przed św. Filipem i Jakubem (28 IV 1760 r.): początek sprawy starozakonnego kupca Chaskiela Zelikowicza przeciw młodzianowi Grzegorzowi Jardzikowi (ciąg dalszy na fol. 127r).",
        "kwoty_i_podatki": "14 grzywien + 2 niedziele wieży (wadium)",
        "transkrypcja": (
            "[fol. 126v]\n"
            "...cznie y solennie uczyniła Braci swey deprekacyą po trzy kroć upadłszy do nog y dla miłości P[ana] Boga Darowała, także y urodzony Kazimierz y Walenty Rachuniowie darowali wiecznemi czasy, a gwarant by kiedykolwiek wdowa Marcinowa ponowiła lub kto inny z sąsiadow zapisuie się vadium grzywien dwie czternaście, wieży niedziel dwie, na co dla lepszey wiary uwagi jako nie umieiący pisać znakiem krzyża ś[więtego] tego utwierdzaią:\n"
            "Kazimierz Rachun (+)\n"
            "Walenty Rachun (+)\n"
            "Elżbieta Morelowa (+)\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria Secunda ante Festum SS. Filipi Jakobi Apost[olorum] proxima Anno Domini 1760.\n"
            "W sprawie przez Starozakonnego Haskla Zelikowicza kupca y obywatela Kraśni[ckiego] aktora sprawy z iedney, a obwinionego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 259,
        "pagina": "fol. 127r",
        "data_rok": "1760 (28 IV)",
        "osoby_i_podmioty": "Grzegorz Jardzik (Młodzian posiadający posesję w mieście, obwiniony); Chaskiel Zelikowicz [Haskiel Zelikowicz] (Kupiec, aktor)",
        "kategoria": "Dekret za kradzież pasów",
        "opis_sprawy": "Dokończenie sprawy kupca Chaskiela Zelikowicza przeciw młodzianowi Grzegorzowi Jardzikowi o zginione przed rokiem pasy czerwone i czarne (8 pasów, z których 2 aktor rozpoznał i złożył w urzędzie; obwiniony ma siedzieć w więzieniu za kłódką, póki nie stawi rękojmi).",
        "kwoty_i_podatki": "8 pasów czerwonych i czarnych (skradzione)",
        "transkrypcja": (
            "[fol. 127r]\n"
            "...Grzegorza Jardzyka młodziana ktory ma swoią w mieście swoią Possessyą z drugiey, a to racyione zginionych Pasow czerwonych czarnego koloru ktorych Pasow zginęło 8 y temu iest rok cały lub więcey. Więc aktor poznawszy swoią pracę to iest pasow dwa ktory to pasy prezentowane są w Sądzie y dla dokumentu zostawione w Urzędzie dla dalszey informacyi sądowey, a osobliwie że obwiniony exkurował się żem znalazł pod odświecinem y tak powiedział, ale widząc aktorowi krzywdę gdzie poznawszy swoią pracę nakazuie ażeby obwiniony że go wszystkiego wypradł się gdzie iest racyia słuszna dla wywodu swego ażeby na potym prawdziwym nie został złodzieiem, w czym Sąd nasz obwinionego rozkazał wsadzić do więzienia za kłudką y poty siedzieć będzie pokiey rękomia za obwinionym nie będzie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 260,
        "pagina": "fol. 127v",
        "data_rok": "1760 (28 IV)",
        "osoby_i_podmioty": "Antoni Zdybł [Antoni Zdyb] (Uczciwy mieszczanin kraśnicki, manifestant); Szymon Pniewowski [Szymon Knieszowski?] (Sławetny ławnik kraśnicki, pozwany); Jan Szubertowski (Sławetny ławnik kraśnicki, świadek)",
        "kategoria": "Manifestacja o zabicie prosiaka",
        "opis_sprawy": "Manifestacja mieszczanina Antoniego Zdybła przeciw ławnikowi Szymonowi Knieszowskiemu [Pniewowskiemu?] i jego synom o zabicie mu prosiaka roczniaka na polu (ławnik zażądał dowodu i przysięgi, przy obecności ławnika Jana Szubertowskiego).",
        "kwoty_i_podatki": "prosiak roczniak (szkoda)",
        "transkrypcja": (
            "[fol. 127v]\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Antoni Zdyb Mieszcz[anin] Kraśni[cki] solenie y jak naysole[mniey] manifestował się y protestował przeciw Sławet[nego] Szymona Knieszowskiego [Pniewowskiego?] Ław[nika] y synow jego oto jako Manifestantowi nie wiedzieć z iakiey racyi prosiaka roczniaka synowie Szymona Knieszowskiego na polu zabili, w ktorey materyi Manifestant nie chce się kłócić ani prawować obtestat Sławet[nego] Jana Szubertowskiego Ław[nika]. Lecz Szymon Knieszowski odpowiedział na to obtestancowi mówiąc niech mi tego dokaże jako moi synowie zabili y na to przysięże, w czym Manifestant maiąc tak wielką krzywdę jako naysole[mniey] iterum atque iterum manifestat et protestat."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 261,
        "pagina": "fol. 128r",
        "data_rok": "1760 (28 IV)",
        "osoby_i_podmioty": "Grzegorz Jardzik (Młodzian, obwiniony); Chaskiel Zelikowicz [Haskiel Zelikowicz] (Starozakonny kupiec); Antoni Pilaszkiewicz (Sławetny ławnik kraśnicki, ręczyciel, podpis krzyżykiem); Walenty Jordel (Uczciwy ręczyciel, podpis krzyżykiem)",
        "kategoria": "Poręka sądowa",
        "opis_sprawy": "Rękojmia ławnika Antoniego Pilaszkiewicza (+) i Walentego Jordela (+) za młodziana Grzegorza Jardzika obwinionego o kradzież 8 pasów od Chaskiela Zelikowicza (z których 2 nieprzecięte odniósł już do sądu), gwarantujących stawienie go przed sądem lub zapłatę grzywny i zwrot 8 pasów.",
        "kwoty_i_podatki": "8 pasów (przedmiot rękojmi)",
        "transkrypcja": (
            "[fol. 128r]\n"
            "Sub eodem actu.\n"
            "Poniewasz obwiniony będąc młodzian Grzegorz Jardzik strony kradzieży Pasow no 8 jako Starozakonny Haskiel Zelikowicz skargę zaniusł do Sądu naszego y pokazał dwa pasow odebranych y nie przeciętych. Więc Sław[etny] Antoni Pilaszkiewicz Ław[nik] y uczciwy Walenty Jordel taki wyży wyrażonego Grzegorza Jardzika obwinionego przyręczaią w tey materyi jako do Sądu naszego stawić powinni, a gdyby nie stawił powinni wyży wyrażonego Żyda zapłacić krzywdy y pasow no 8 oddać, na co dla lepszey wiary podpisuią się:\n"
            "Antoni Pilaszkiewicz (+)\n"
            "Walenty Jordel (+)"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 262,
        "pagina": "fol. 128v",
        "data_rok": "1760 (2 V)",
        "osoby_i_podmioty": "Franciszek Barankiewicz (Sławetny ławnik kraśnicki, nabywca); Marianna Barankiewiczowa [Maryanna Barankiewiczowa] (Żona Franciszka, nabywczyni); Wojciech Potokowicz (Sławetny zbywca, podpis krzyżykiem); Franciszka Potokowiczowa (Żona Wojciecha, podpis krzyżykiem); Antoni Suliczyński (Sławetny ławnik); Adam Radła (Sławetny ławnik); Szymon Frankiewicz (Przedmieszczanin kraśnicki, świadek)",
        "kategoria": "Intromisja młyniska i ogrodu",
        "opis_sprawy": "Wpis z piątku przed Znalezieniem Krzyża Świętego (2 V 1760 r.): intromisja sławetnego ławnika Franciszka Barankiewicza i jego żony Marianny do młyniska Miastko Sikowskiego z ogrodem kupionego od sławetnego Wojciecha Potokowicza (+) i Franciszki Potokowiczowej (+) za 70 zł, w obecności ławników Antoniego Suliczyńskiego i Adama Radły oraz Szymona Frankiewicza.",
        "kwoty_i_podatki": "70 złt (cena młyniska z ogrodem)",
        "transkrypcja": (
            "[fol. 128v]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 6ta ante Festum Inventionis Sac[tae] Crucis proxima Anno Domini 1760.\n"
            "Intromissyia wyprowadzona przez Sław[etnego] Franciszka y Maryanny Barankiewicza Ł[awnika] K[raśnickiego], ktory kupił u Sław[etnego] Woyciecha Potokowicza mł[ynisko] Miastko Sikowsko y z ogrodem za sumę złot Pol[skich] 70 z kosztami, na ktorey Intromisyi byli Sław[etni] Mężowie Antoni Suliczyński, Adam Radła, Szymon Frankiewicz Przed[mieszczanin] Kraśn[icki], na co dla lepszey wiary jako wieczną Donacyą uczynił z żoną swoią nie umieiąci pisać znakiem krzyża ś[więtego] utwierdzaią:\n"
            "Woyciech Potokowicz (+)\n"
            "Franciszka Potokowiczowa (+)"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 263,
        "pagina": "fol. 129r",
        "data_rok": "1760 (7 V)",
        "osoby_i_podmioty": "Wojciech Bzuś (Uczciwy młodzian, aktor); Józef Putko [Józef Puth] (Uczciwy pozwany); Katarzyna Janiewska (Uczciwa pozwana)",
        "kategoria": "Sprawa o grunt Kłopotowski",
        "opis_sprawy": "Wpis ze środy przed św. Stanisławem Biskupem (7 V 1760 r.): sprawa młodziana Wojciecha Bzusia przeciw Józefowi Putkowi i Katarzynie Janiewskiej o ćwierć gruntu zwaną Kłopotowską (po Groszkiewiczach), którą trzyma teraz aktor; sąd wyznacza dylację do piątku na przedstawienie świadków i dokumentów sukcesji (ciąg dalszy na fol. 129v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 129r]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnices[i] Feria 4ta ante Festum Sancti Stanislai Pontificis et Martiris An[no] 1760.\n"
            "W sprawie przez uczciwego Woyciecha Bzusia Mł[odziana] aktora sprawy z iedney, a pozwanych uczciwych Jozefa Putka y Katarzyny Janiewskiey, a to racyione gruntu ćwierci nazwaney Kłopotowskiey, ktora to Possessyia należy do Groszkiewiczow antiquitus, ktorą teraz w possessyi trzyma gratiwa aktor y bliskością czyni się sukcessorem do tey possessyi. Więc Sąd nasz W[oytowski] Ł[awniczy] uważywszy między stronami kontrowersyą daie Dylacyą do piątku następuiącego, a osobliwie że aktor pierwszy czyni się sukcessorem y zapisy maiąc na tym gruncie powinien się wywieść świadkami y koniecznie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 264,
        "pagina": "fol. 129v",
        "data_rok": "1760 (7 V)",
        "osoby_i_podmioty": "Wojciech Bzuś (Aktor); Józef Putko (Pozwany); Katarzyna Janiewska (Pozwana); Wojciech Wilk (Uczciwy młodzian, contumax); Walenty Rachoń (Uczciwy młodzian, aktor)",
        "kategoria": "Dylacja / Dekret zaoczny",
        "opis_sprawy": "Dokończenie dylacji w sprawie Wojciecha Bzusia (próba ugody przez przyjaciół). Poniżej dekret zaoczny (contumax) przeciw młodzianowi Wojciechowi Wilkowi za dwukrotne niestawiennictwo na pozew Walentego Rachonia (2 grzywny sądowi per medium i 1 dzień wieży).",
        "kwoty_i_podatki": "2 grzywny (Sądowi per medium) + 1 dzień wieży",
        "transkrypcja": (
            "[fol. 129v]\n"
            "...koniecznie stawić powinien Sądowi naszemu, po wywodzie świadectwa aktora Sąd nasz dopiero do surowey przystąpi y obie strony bez pozwu stawać powinni. Pod ktorą Dylacyą z Sądu naszego naznacza na przyiacioł ażeby obie strony wziąwszy sobie po przyiacielu między niemi uczynili wieczną zgodę, a gdyby ich Przyiaciele nie zgodzili dopiero Sądu naszego nastąpi exekucyia.\n"
            "Sub eodem actu\n"
            "Poniewasz uczciwy Woyciech Wilk Mł[odzian] będąc pod jurysdykcyą y Prawem Mieyskim nie stanął za pozwem uczciwego Walentego Rachonia Mł[odziana], więc pro inobedientia Sąd nasz Contumacem czyni gdyż za dwa nie stanął pozwami y z tey racyi naznacza Sąd nasz grzywien dwie Sądowi per medium y wieży dzień ieden y puty siedzieć będzie pokiey z siebie kondemnaty nie zniesie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 265,
        "pagina": "fol. 130r",
        "data_rok": "1760 (12 V)",
        "osoby_i_podmioty": "Antoni Prepad (Pracowity ze wsi Budzynia); Zofia Prepadowa [Zofia de giente Panaszkówna] (Żona Antoniego); Marcin Panaszek (Ojciec Zofii); Antoni Tokarz (Sławetny przedmieszczanin kraśnicki)",
        "kategoria": "Ugoda majątkowa",
        "opis_sprawy": "Wpis z poniedziałku przed Wniebowstąpieniem Pańskim (12 V 1760 r.): ugoda pracowitego Antoniego Prepada ze wsi Budzynia, jego żony Zofii z Panaszków i jej ojca Marcina Panaszka ze sławetnym Antonim Tokarzem, który wypłacił im 50 zł i został uwolniony od wszelkich dalszych roszczeń (ciąg dalszy na fol. 130v).",
        "kwoty_i_podatki": "50 złt (wypłata ugody)",
        "transkrypcja": (
            "[fol. 130r]\n"
            "Actu[m] Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria Secunda ante Festum Ascensionis Domini Jesu Christi 1760.\n"
            "Poniewasz maiące strony obydwie między sobą kłutnie y różne prawa do Dworu, to iest Pracowity Antoni Prepad ze wsi Budzynia y z małżonką swoją Zofyią de giente Panaszkowną oraz z oycem Marcinem Panaszkiem do Sławet[nego] Antoniego Tokarza Przed[mieszczanina] Kraśni[ckiego] racyione pieniędzy. Więc obie strony zgodzili się wiecznemi czasy y w Urzędzie naszym dali sobie ręce jako do wyży Antoniego Tokarza y żony y sukcessorow jego nie maiąc pretensyi, lecz tylko Antoni Tokarz oddał złot 50 przy tym zapisie y z tych pretensyi y z tych złot 50 wyży wyrażeni..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 266,
        "pagina": "fol. 130v",
        "data_rok": "1760 (12 V)",
        "osoby_i_podmioty": "Antoni Prepad (Podpis krzyżykiem); Zofia Prepadowa (Małżonka, podpis krzyżykiem); Szymon Pniewowski (Sławetny ławnik); Antoni Marakiewicz [Antoni Mazurkiewicz] (Pan posesjonat); Michał Krzywicki [Michał Ignacy Krzywicki] (Zacnie urodzony wójt i pisarz akt, podpis)",
        "kategoria": "Ugoda majątkowa (koniec)",
        "opis_sprawy": "Zakończenie ugody Antoniego Prepada (+) i Zofii Prepadowej (+) pod karą 30 zł na msze św. do kościoła kraśnickiego i 15 zł do dworu w razie jej złamania, przy ławniku Szymonie Pniewowskim, posesjonacie Antonim Marakiewiczu oraz wójcie i pisarzu akt Michale Ignacym Krzywickim (podpis własnoręczny).",
        "kwoty_i_podatki": "30 złt (na msze św.) + 15 złt (do dworu — wadium)",
        "transkrypcja": (
            "[fol. 130v]\n"
            "...rażeni kwituią jako żadna strona do żadney nie ma pretensyi powtornie wiecznemi czasy a gwarant by kto nas wyży wyrażał to iest Pracowity Antoni Prepad z żoną swoją ponowili lub dzieci jego zapisuie się vadium primarią do kościoła tuteyszego na Msze Święte złot 30 do Dworu złot 15, na co dla lepszey wiary jako nie umieiący pisać znakiem krzyża świętego utwierdzaią:\n"
            "Antoni Prepad (+)\n"
            "Zofyia Prepadowa Małżonka (+)\n"
            "Przy tym zapisie był Sław[etny] Szymon Pniewowski Ł[awnik] K[raśnicki], tudziesz Imść P[an] Antoni Marakiewicz Tuteyszy Posesyonat, także na ten czas będący Zacnie Urodzony Woyt y Pisarzem podpisuie się:\n"
            "Michał Ignacy Krzywicki Advocatus et Not[arius] Act[orum] mp."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 267,
        "pagina": "fol. 131r",
        "data_rok": "1760 (19 V)",
        "osoby_i_podmioty": "Antoni Tokarz (Sławetny donator, podpis krzyżykiem); Krzysztof Wietik [Krzysztof Węzik?] (Poprzedni posiadacz/pretendent); Michał Krzywicki [Michał Ignacy Krzywicki] (Zacnie urodzony obdarowany); Magdalena Krzywicka [Magdalena de giente Grodzicka] (Małżonka Michała); Szymon Pniewowski (Sławetny ławnik); Antoni Marakiewicz [Antoni Mazurkiewicz] (Pan posesjonat)",
        "kategoria": "Donacja ogródka / Sesja sądowa",
        "opis_sprawy": "Wieczysta donacja sławetnego Antoniego Tokarza (+) na rzecz zacnie urodzonego Michała Ignacego Krzywickiego i jego żony Magdaleny z Grodzickich kawałka ogródka pod zamczyskiem (na którym Krzysztof Wietik [Węzik?] miał hipotekę), przy ławniku Szymonie Pniewowskim i panu Mazurkiewiczu. Poniżej nagłówek sesji z poniedziałku po Wniebowstąpieniu (19 V 1760 r.).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 131r]\n"
            "Sub eodem actu\n"
            "Przed Urzędem y aktami ninieyszemi ninieyszemi stanąwszy personaliter Sław[etny] Antoni Tokarz maiąc kawałek possessyi pod zamczyskiem ogródka ktoren przedtym trzymał Krzysztof Wietik [Węzik?] maiąc plenipotencyą do tego ogródka uczynił donacyą wieczną y Intromissyi pozwolił Zacnie Urodzonemu Mich[ałowi] Ignacemu Krzywickiemu y małżonce jego Magdalenie de giente Grodzickiey y ich własnym sukcessorom na potomny czas, na co dla lepszey wiary y uwagi jako nie umieiący pisać znakiem krzyża ś[więtego] utwierdza:\n"
            "Antoni Tokarz (+)\n"
            "Przy tey Donacyi byli Sławetny Szymon Pniewowski Ł[awnik] K[raśnicki], P[an] Marakiewicz tuteyszy Posesyonat.\n"
            "Actu[m] Coram Officio Advocatiali Scabi[nali] et Consulari Jurato Crasnis[cense] Feria Secunda post Festu[m] Asc[ensionis] Dom[ini] 1760 anno."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 268,
        "pagina": "fol. 131v",
        "data_rok": "1760 (19 V)",
        "osoby_i_podmioty": "Wojciech Wiatrek (Uczciwy przedmieszczanin kraśnicki, uzyskujący libertację); Łukasz Trzeszkowski (Sławetny rajca); Grzegorz Pilaszkiewicz (Burmistrz); Szymon Pniewowski (Sławetny ławnik); Mikołaj Nowak (Uczciwy przedmieszczanin kraśnicki, świadek); Jan Wróblewski [Jan Wrublowski] (Młodzian, parobek, poszkodowany)",
        "kategoria": "Libertacja budowlana / Obdukcja pobicia",
        "opis_sprawy": "Udzielenie rocznej (i 6 niedziel) libertacji od składek miejskich, szarwarków i innych ciężarów (z wyjątkiem podatków skarbowych) dla Wojciecha Wiatrka budującego dom na swojej kwaterze, przy rajcy Łukaszu Trzeszkowskim, burmistrzu Grzegorzu Pilaszkiewiczu, ławniku Szymonie Pniewowskim i Mikołaju Nowaku. Poniżej początek obdukcji parobka Jana Wróblewskiego (ciąg dalszy na fol. 132r).",
        "kwoty_i_podatki": "libertacja na 1 rok i 6 niedziel",
        "transkrypcja": (
            "[fol. 131v]\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Woyciech Wiatrek Przed[mieszczanin] Kraśni[cki] ktory nie maiąc posiedzenia swego umyślił się budować na swoiey kwaterze, więc wyży wyrażony Woyciech Wiatrek uprosił sobie Libertacyią na rok cały y niedziel sześć u całego Urzędu tak Woytowskiego jako y Radzieckiego, jako wolny powinien być od składek pogłownego szarwarku y innych ciężarow tylko od skarbowych Urząd nasz nie uwalnia gdyż mocy na to nie ma, przy tey Libertacyi byli Sław[etni] Mężowie Łukasz Trzeszkowski Rayca, Grzegorz Pilaszkiewicz Burm[istrz], Szymon Pniewowski Ław[nik], uczciwy Mikołay Nowak Przed[mieszczanin] Kraśnicki.\n"
            "Sub eodem actu\n"
            "Obdukcyia Jana Wrubleskiego młodziana Parobka ktory przyszedłszy do Urzędu naszego prezentował rany swoie krwawe sinie zbite y zapuchłe, naprzod łopatka lewa cała zbita sinia y krwią zaszła, na teyże stronie na lewey ręce raz od łopatki ku..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 269,
        "pagina": "fol. 132r",
        "data_rok": "1760 (23 V)",
        "osoby_i_podmioty": "Jan Wróblewski [Jan Wrublowski] (Poszkodowany); Antoni Tokarz (Sławetny przedmieszczanin kraśnicki, obwiniony); Anna Kozakowa (Uczciwa wdowa, przedmieszczanka kraśnicka, manifestantka); Bartłomiej Celey (Uczciwy pozwany)",
        "kategoria": "Obdukcja pobicia / Manifestacja",
        "opis_sprawy": "Dokończenie obdukcji Jana Wróblewskiego (zbita cała dłoń i plecy, wina na Antoniego Tokarza). Poniżej wpis z piątku przed Zesłaniem Ducha Świętego (23 V 1760 r.): manifestacja wdowy Anny Kozakowej przeciw Bartłomiejowi Celeyowi o znieważenie jej w gospodzie słowami „ty babo przeklęta”.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 132r]\n"
            "...samemu łokciowi zbity sini y krwią zaszły y zapuchły na całą dłoń, pod łopatką lewą raz zbity sini y krwią zaszły na pułtora cala, na całe plecy na rękach ponieważ są zbite y nabrzmiałe winę daie Sław[etnemu] Antoni[emu] Tokarzowi Przed[mieszczaninowi] Kraśn[ickiemu].\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 6ta ante Festum Pentecostes proxima Anno Domini 1760.\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter uczciwa Ana Kozakowa wdowa Przed[mieszczanka] Kraśn[icka] solenie y jak naysole[mniey] manifestowała się y protestowała przeciw uczciwego Bartłomieia Celeya P[rzedmieszczanina] K[raśnickiego] oto ktory zapomniawszy Boiaźni Pana Boga y Miłości Bliźniego nie miawszy żadney racyi do Manifestantki, y nie uważaiąc na iey sieroctwo y mizeryią na gospodzie przestał nie godnie nie godziwemi słowy mówiąc ty babo przeklęta nie znasz nic, w czym Manifest[antka] maiąc krzywdę iterum atque iterum manifestat et protestat."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 270,
        "pagina": "fol. 132v",
        "data_rok": "1760 (28 V)",
        "osoby_i_podmioty": "Szlama Herszkowicz [Szlam Herszkowicz] (Niewierny mieszkaniec kraśnicki, oskarżyciel); Tomasz Michałek [Thomas Michałek] (Pracowity poddany ze wsi Batorza, pozwany); Michał Mieszawski [Michael Mieszawski] (Uczciwy ze wsi Popkowic, zakrystian kościoła popkowskiego, świadek); Dominik Frankiewicz (Urodzony organista kraśnicki)",
        "kategoria": "Inkwizycja świadków / Sesja sądowa",
        "opis_sprawy": "Inkwizycja ze strony niewiernego Szlamy Herszkowicza przeciw pracowitemu Tomaszowi Michałkowi ze wsi Batorza: świadek Michał Mieszawski (zakrystian kościoła w Popkowicach) zeznał, że przy spisywaniu karty przez urodzonego Dominika Frankiewicza organistę kraśnickiego Tomasz Michałek obiecał oddać kartę z podpisem na jarmark bychawski (lecz nie stawił się ani w Kraśniku, ani na św. Andrzeja w Bychawie). Poniżej nagłówek sesji ze środy przed Trójcą Świętą (28 V 1760 r.).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 132v]\n"
            "Sub eodem actu\n"
            "Interogatoryia ex Parte Infidelis Szlam[a] Herszkowicz incolae Crasn[icensis] Contra Laboriosu[m] Thoma[m] Michałek subditu[m] ex Villa Batorz.\n"
            "Testis Honestus Michael Mieszawski ex Villa Popkowice Zakrista serviens Ecclesiae Popkoviensi ante Imaginem Magni Crucifixi sub Conscientia et Juramento zeznał będący świadek przy karcie pisaney między Szlamą Herszkowiczem y pracowitym Tomaszem Michałkiem, którą kartę pisał Urodzony Dominik Frankiewicz Organista Kraśnicki, y to słyszał świadek jako Tomasz Michałek mówił że ci oddam kartę z podpisem na Bychawski jarmark to iest do Szlamy Herszkowicza mówił, y potym tenże Tomasz Michałek nie był w Kraśniku, y na jarmarku na ś[w.] Andrzey nie był w Bychawie.\n"
            "Actu[m] Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 4ta ante Festu[m] Sanc[tae] Trinitatis proxima 1760 anno."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 271,
        "pagina": "fol. 133r",
        "data_rok": "1760 (28 V)",
        "osoby_i_podmioty": "Szymon Gwoś (Pracowity manifestant); Anna Kalińska (Siostra Szymona Gwosia, żona Sebastiana); Sebastian Kaliński (Mąż Anny); Paweł Gwoś (Sąsiad); Marcin Więcknik (Sąsiad); Mikołaj Susto (Sąsiad); Antoni Zysko (Sąsiad); Szmulowa (Niewierna żydówka, pozwana); Teresa Łysakowa (Uczciwa wdowa, aresztująca)",
        "kategoria": "Manifestacja o zniesławienie / Areszt ogrodu",
        "opis_sprawy": "Manifestacja pracowitego Szymona Gwosia (w imieniu siostry Anny zamężnej za Sebastianem Kalińskim) oraz sąsiadów Pawła Gwosia, Marcina Więcknika, Mikołaja Susty i Antoniego Zyski ze wsi Rzeczycy (?) przeciw żydówce Szmulowej o bezpodstawne posądzenie Anny o kradzież płótna. Poniżej początek aresztu Teresy Łysakowej wdowy na intromisję ogrodu (ciąg dalszy na fol. 133v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 133r]\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter Pracowity Szymon Gwoś in assistencya siostry swoiey na imię Any ktora iest w małżeństwie za Sobestyanem Kalińskim, y inni sąsiedzi Paweł Gwoś, Marcin Więcknik, Mikołay Susto, Antoni Zysko ze wsi Rzeczycy [?] żytowie Płaczka Batorskiego, solenie jak naysole[mniey] manifestowali y protestowali przeciw niewierney Szmulowey żydowki ktora bez dania racyi wyży wyrażoną Anę Kalińską posądziła że miała skrzywić płótna ale od niey nie odebrała, ani żadney rzeczy nie widziawszy z poduszki obdarła y konfuzyą nakarmiła, w ktorey materyi Manifestanci iako na[szej] drodze nie czuiąc się do kradzieży jako naysolemniey manifestuią się y protestuią.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwa Teresa Łysakowa wdowa aresztowała Intromisyą..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 272,
        "pagina": "fol. 133v",
        "data_rok": "1760 (28 V)",
        "osoby_i_podmioty": "Teresa Łysakowa (Wdowa, aresztująca); Matyasz Łysak (Uczciwy zbywca ogrodu); Kobiałka stary [Kobiak?] (Nabywca ogrodu); Moszek Abrahamowicz (Starozakonny zbywca); Jachota (Małżonka Moszka Abrahamowicza, zbywczyni)",
        "kategoria": "Areszt ogrodu / Zapis placu w Parku",
        "opis_sprawy": "Dokończenie aresztu Teresy Łysakowej na intromisję ogrodu sprzedanego przez Matyasza Łysaka staremu Kobiałce do czasu rozgraniczenia miedz. Poniżej zapis z 28 V 1760 r. starozakonnego Moszka Abrahamowicza i jego żony Jachoty sprzedających własny plac w Parku (nadany od skarbu, od drogi publicznej od bramy krakowskiej do muru baszty; ciąg dalszy na fol. 134r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 133v]\n"
            "...Intromissyą ogrodu ktory przedał uczciwy Matyasz Łysak staremu Kobiałce [Kobiakowi] y po tey Intromissyi nie będzie pokiey się miedze sobą nie rozsądzą.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras[nicense] Feria 4ta ante Festum Sact[ae] Trinitatis proxima Anno Domini 1760.\n"
            "Przed Urzędem y aktami ninieyszemi W[oytowsko] Ł[awniczemi] stanąwszy personaliter Starozakonny Moszek Abrahamowicz y z małżonką swoią na imię Jachotą zdrowi na ciele y umyśle nie przymuszeni ani żadnym błędem uwiedzeni iasnie y iawnie zeznali y wywartliwemi słowy zeznali małżonek sam przez się, małżonka za przytomnością małżonka swego jako plac swoy własny w Parku leżący y nadany od skarbu od muru do muru jako z dawna ten plac ograniczony iest, y ten plac z murami nad samym wałem od drogi publiczney zacowszy od Krakowski Bramy zaczyna się od rogu muru Baszty y jak też..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 273,
        "pagina": "fol. 134r",
        "data_rok": "1760 (28 V)",
        "osoby_i_podmioty": "Moszek Abrahamowicz (Starozakonny zbywca, podpis hebrajski); Michał Krzywicki [Michał Ignacy Krzywicki] (Urodzony wójt i pisarz); Adam Radła (Sławetny ławnik); Bartłomiej Łatka (Uczciwy mieszczanin kraśnicki, oczyszczony); Błażej Ziarnowski (Uczciwy świadek); Marianna Ziarnowska (Żona Błażeja, świadek); Wojciech Ziarnowski (Syn Błażeja i Marianny, świadek)",
        "kategoria": "Donacja placu / Oczyszczenie z zarzutu",
        "opis_sprawy": "Zakończenie sprzedaży placu przez Moszka Abrahamowicza za 10 zł (z podpisem hebrajskim), przy wójcie Michale Ignacym Krzywickim i ławniku Adamie Radle. Poniżej zeznanie Błażeja Ziarnowskiego, jego żony Marianny i syna Wojciecha oczyszczające mieszczanina Bartłomieja Łatkę z zarzutu przechowywania rzeczy kradzionych (ciąg dalszy na fol. 134v).",
        "kwoty_i_podatki": "10 złt (cena placu)",
        "transkrypcja": (
            "[fol. 134r]\n"
            "...kończy do muru obalonego wiecznemi czasy przedali dali darowali za sumę złot 10 z kosztami y wieczną donacyą uczynili, jako do tego placu żadney pretensyi przedawcy nie maią tylko następcom ustępuią a gwarant by kto o ten plac upominał się zastępuią przedawcy od wszelkich impedyyi każdego czasu zastępować y oswabadzać gdzie tego potrzeba będzie, na co dla lepszey wiary ręką własną podpisuią się:\n"
            "[podpis hebrajski: Moszek Abrahamowicz]\n"
            "Przy tey Donacyi byli urodzony Michał Ignacy Krzywicki Woyt y Pisarz na ten czas aktualni, Sławetny Adam Radła Ławnik.\n"
            "Sub eodem actu\n"
            "Poniewasz uczciwy Bartłomiey Łatka M[ieszczanin] K[raśnicki] był obwiniony od rożnych ludzi jako by miał złodzieyskie rzeczy u siebie przechowywać. Więc Błażey Ziarnowski y z żoną swoią na imię Marianną y synem swoim Woyciechem pod sumieniem w Urzędzie zeznali y rzetelnie wyży wyrażonego Łatkę we wszystkiem oczyścili jako żadnych złodzieyskich rzeczy do tegoż nie nosili, tylko do schowania dali..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 274,
        "pagina": "fol. 134v",
        "data_rok": "1760 (3 VI)",
        "osoby_i_podmioty": "Katarzyna (Córka Ziarnowskich, wdowa); Błażej Ziarnowski (Podpis krzyżykiem); Marianna Ziarnowska (Żona Błażeja, podpis krzyżykiem); Wojciech Ziarnowski (Syn Błażeja, podpis krzyżykiem); Bartłomiej Łatka (Oczyszczony)",
        "kategoria": "Oczyszczenie z zarzutu / Sesja sądowa",
        "opis_sprawy": "Dokończenie oczyszczenia Bartłomieja Łatki: Ziarnowscy (+) oddali mu jedynie na przechowanie spódnicę rewersową i chustkę swojej córki Katarzyny wdowy; sąd nakłada wadium 14 grzywien i tydzień wieży za ewentualne ponowne pomówienie ze strony mieszczan lub propinacji stróskiej. Poniżej nagłówek sesji z wtorku przed Bożym Ciałem (3 VI 1760 r.).",
        "kwoty_i_podatki": "14 grzywien + 1 tydzień wieży (wadium)",
        "transkrypcja": (
            "[fol. 134v]\n"
            "...dali Córki swoiey Katarzyny wdowy to iest spódnicę rewersową podartą y chustkę szwapską też własne rzeczy na co dla lepszey wiary jako nie umieiący pisać znakiem krzyża ś[więtego] utwierdzaią:\n"
            "Błażey Ziarnowski (+)\n"
            "Żona tegoż (+)\n"
            "Woyciech syn (+)\n"
            "Pod tymże samym skryptem Vadium zapisuie się żeby kiedykolwiek lub z mieszczanow lub Przedmieszczanow czyli ze wsi propinacyi struski zadał wyży wyrażonemu Bartłomieyowi Łatce złodzieystwo lub w inszy jakikolwiek sposob zadania przechowania rzeczy kradzionych, Wadium zapisuie się grzywien skonie dwoie czternaście, Sądowi na połowę wieży tydzień jeden siedzieć będzie za kłudką.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 3tia ante Festu[m] Corporis Xsti proxima 1760 anno."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 275,
        "pagina": "fol. 135r",
        "data_rok": "1760 (3 VI)",
        "osoby_i_podmioty": "Teresa Trujczakowa [Teresa Truyczakowa] (Uczciwa poszkodowana); Wojciech Trujczak [Wojciech Truyczak] (Mąż Teresy); Jakub Bielecki (Uczciwy młynarz grzebienny, obwiniony); Wojciech Pałka (Uczciwy przedmieszczanin kraśnicki, obwiniony); Matyasz Łysak (Uczciwy przedmieszczanin kraśnicki, manifestant); Teresa Łysakowa (Uczciwa wdowa, pozwana)",
        "kategoria": "Obdukcja pobicia / Manifestacja",
        "opis_sprawy": "Obdukcja Teresy Trujczakowej w asystencji męża Wojciecha Trujczaka z 3 VI 1760 r. (zbita i posiniaczona lewa ręka od ramienia po łokieć, krwawe stłuczenie lewej nogi i opuchlizna po upadku na ziemię; wina na Jakuba Bieleckiego młynarza grzebiennego i Wojciecha Pałkę). Poniżej początek manifestacji Matyasza Łysaka przeciw wdowie Teresie Łysakowej (ciąg dalszy na fol. 135v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 135r]\n"
            "Obdukcyia uczciwey Teresy Truyczakowy Mieszczki, in assistencyą męża swego Woyciecha Truyczaka, ktora przyszedłszy do Urzędu naszego prezentowała rany swoie sine y krwawe, naprzod na ręce lewey nad ramieniem raz na członkow pięć długością, a wszerz na członku jednym od ramienia samego do czwierci łokcia spuchnięta, na ramieniu zapuchła ręka, y potym uderzywszy o ziemię tak dobrze iż z nosa krew poszła jako y zaszłaska była skrwawiona, noga lewa na pięcie raz do krwi zdarty y skóra zdarta, do tego będąc w ciąży wyży wyrażona Truyczakowa, y do tego wołał ty kurwo bestyio pobie do Lublina, winę daie uczciwemu Jakubowi Bieleckiemu młynarzowi grzebiennemu y Woyciechowi Pałce Przed[mieszczaninowi] Kraśni[ckiemu].\n"
            "Sub eodem actu\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Matyasz Łysak P[rzedmieszczanin] K[raśnicki] solenie y iak naysolemniey manifestował y protestował przeciw uczciwey Teresy Łysakowey wdowy..."
        ),
        "link_swa": LINK_SWA,
    },
]

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordów Partii 11 do {OUTPUT_PATH}")
