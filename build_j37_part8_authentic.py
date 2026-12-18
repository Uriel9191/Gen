import json
import os

OUTPUT_PATH = "/home/ubuntu/workspace/Gen/main_data_j37_part8.json"
LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 176,
        "pagina": "fol. 86v",
        "data_rok": "1759 (13 XII)",
        "osoby_i_podmioty": "Paweł Frączek [Paweł Frącka?] (Uczciwy sprawca zapruszenia ognia); Antoni Rzepecki (Uczciwy mieszczanin koprzywnicki, aktor); Mikołaj Pawka (Uczciwy mieszczanin kraśnicki, pozwany)",
        "kategoria": "Kondescensja pożarowa / Sprawa o dług",
        "opis_sprawy": "Dokończenie kondescensji w domostwie Brychowej/Łazarzowej: ustalono, że wina za nadpalenie słupa i przypalenie glinianej kuchenki w sieni spoczywa na Pawle Frączku, który palił ogień przy biciu wieprza. Poniżej sesja z czwartku po Niepokalanym Poczęciu NMP (13 XII 1759 r.): początek sprawy mieszczanina koprzywnickiego Antoniego Rzepeckiego przeciw Mikołajowi Pawce o dług (ciąg dalszy na fol. 87r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 86v]\n"
            "...kuchienka w sieni zostaiąca deszczkami założona y gliną zalepiona, ta kuchienka iest takiey putory, na tey kuchience uczciwy Paweł Frąszka [Frącka?] zabiwszy wieprza napalił na tey kuchience y ta kuchienka zapaliła się przez gwałtowny ogień tak dobrze że na wylot ogień przeszedł, y znaki były na sieni jako zaliwano ogień y glinę odriwali od kuchienki, słup opalony y węgle na nim znaczne, winę daiąc uczciwemu Pawłowi Frąszce.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni[cense] Feria 5ta post Festum Conceptionis B[eatae] V[irginis] Mariae proxima 1759 Anno.\n"
            "W sprawie przez Uczciwego Antoniego Rzepeckiego Mie[szczanina] Koprzywnickiego aktora sprawy z iedney, a pozwanego Uczciwego Mikołaja Pawki Mies[zczanina] Kraśni[ckiego] z drugiey, a to racyą długu o ktoren się upomina..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 177,
        "pagina": "fol. 87r",
        "data_rok": "1759 (19 XII)",
        "osoby_i_podmioty": "Antoni Rzepecki (Aktor); Mikołaj Pawka (Pozwany); Kacper Jasek [Kacper Jaśko?] (Pracowity z Popkowic, zastawiający); Izrael Leybusiewicz (Niewierny obywatel kraśnicki, zastawnik)",
        "kategoria": "Dekret o dług / Taksa zastawu",
        "opis_sprawy": "Dokończenie sprawy Antoniego Rzepeckiego przeciw Mikołajowi Pawce (pozwany zobowiązał się ściągnąć należności od dłużników i oddać aktorowi pod rygorem egzekucji). Poniżej wpis ze środy przed św. Tomaszem Apostołem (19 XII 1759 r.): taksa starego żupana niebieskiego sukiennego z czerwoną podszewką od pracowitego Kacpra Jaska z Popkowic, wycenionego na 9 zł u Żyda Izraela Leybusiewicza.",
        "kwoty_i_podatki": "9 złt (taksa żupana)",
        "transkrypcja": (
            "[fol. 87r]\n"
            "...na się to iest za rzeczy inne pretensye. Sąd nasz uważywszy między stronami kontrowersye, a że obie strony iako aktor yako pozwany dali sobie słowo że aktor instantaneo pieniędzy nie upomina się od pozwanego, ale pozwany obiecał oddać sumę wszystkę od innych odebrać y aktorowi na mieysce wniebostąpienia bez żadnego zawodu y prawa, a gdyby nie było na czas naznaczony pozwany nie oddał, według Prawa Sądowy będzie pod surową exekucyą y grzywnami.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni[cense] Feria 4ta ante Festum Sancti Thomae Apostoli proxima 1759 Anno.\n"
            "Taxa żupana niebieskiego sukiennego starego duzo zderowanego, ktory podszyty połową suknem czerwonym połową kirem żółtym, potrzebny stary u niego pas pod sukno, pracowitego Kacpra Jaska [Jaśka?] z Popkowic, otaxowany złotych 9 leży u niewiernego Izraela Leybusiewicza obywat[ela] Kraśnic[kiego]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 178,
        "pagina": "fol. 87v",
        "data_rok": "1759 (24 XII)",
        "osoby_i_podmioty": "Maciej Pokornicki (Uczciwy przedmieszczanin wójtowski, manifestant); Majer Rzeźnik (Niewierny obywatel kraśnicki, pozwany)",
        "kategoria": "Manifestacja / Obdukcja pobicia",
        "opis_sprawy": "Wpis z poniedziałku przed Bożym Narodzeniem (24 XII 1759 r.): manifestacja i obdukcja Macieja Pokornickiego z Przedmieścia Wójtowskiego przeciwko niewiernemu Majerowi Rzeźnikowi obywatelowi kraśnickiemu, który przy kupnie mięsa zranił go do krwi w skroń i poszarpał na nim suknię.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 87v]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni[cense] Feria Secunda ante Festum Nativitatis Xti proxima Anno Domini 1759 Anno.\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Maciey Pokornicki Przedm[ieszczanin] Woytowski solenie y iak naysolemniey manifestował się y protestował przeciw niewiernego Magiera Rzeźnika obywat[ela] Kraśnick[iego] oto iako Manifestant kupuiąc mięso nie wiedzieć z iakiey racyi uderzył, w skronie zranił do krwi, ta rana iest na pół członka małego długością y szerokością, a toto z ręki zrabiniałey suknia na ramieniu y z boku lewym skrwawiona także obie ręce pokrwawione, o ktorą krzywdę swoię Manifestant maiąc tak wielką krzywdę iterum manifestat et protestat."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 179,
        "pagina": "fol. 88r",
        "data_rok": "1759 (31 XII)",
        "osoby_i_podmioty": "Antoni Tokarz (Sławetny aresztujący); Paweł Rajca (Aresztujący); Wojciech Pas (Uczciwy mieszczanin kraśnicki, aresztujący); Albert Zarzycki [Alberty Zarzycki] (Serviens bez autentyku lubelskiego, sprawca); Dawid Krawiec (Starozakonny obywatel kraśnicki, poszkodowany)",
        "kategoria": "Areszt pola / Oblata / Obdukcja",
        "opis_sprawy": "Wpis z poniedziałku przed Trzema Królami (31 XII 1759 r.): areszt ćwierci pola na Łoposzce przez Antoniego Tokarza, Pawła Rajcę i Wojciecha Pasa. Poniżej oblata z grodu lubelskiego z 1755 r. dotycząca Alberta Zarzyckiego, który bez autentyku lubelskiego poranił w Kraśniku Żydów, a szczególnie Dawida Krawca; początek obdukcji Dawida Krawca (ciąg dalszy na fol. 88v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 88r]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria Secunda Ante Festum SS. Trium Regum proxima 1759 Anno.\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Sław[etny] Antoni Tokarz, Paweł Rayca y Uczciwy Woyciech Pas Mies[zczanie] Kraśn[iccy] aresztowali ćwierć pola nazwaną Łoposzkę, ktoby miał do tey ćwierci pretensyą intromisyi wziąć nie może poki rzeczy wyrażone nie rozsądzi się.\n"
            "Sub eodem actu\n"
            "Oblata In Castro Lublinensi anno 1755.\n"
            "Ministerialis Proregi Alberty Zarzycki serviens, ktory bez autentyku lubelskiego był w Kraśniku, Żydow przeieżdżaiąc poranił osobliwie Dawida Krawca obywat[ela] Kraśn[ickiego] Żydowkę mało nie zabił, powtórnie to zrobił.\n"
            "Sub eod[em] actu\n"
            "Obdukcyia Starozakonnego Dawida Krawca obywat[ela]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 180,
        "pagina": "fol. 88v",
        "data_rok": "1760 (2 I)",
        "osoby_i_podmioty": "Dawid Krawiec (Starozakonny obywatel kraśnicki, poszkodowany); Wojciech Zarzycki (Uczony balwierz lubelski); Krzysztof Wąsik (Uczciwy manifestant); Joachim Karabasz [Joachim Karabacz?] (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Obdukcja pobicia / Manifestacja",
        "opis_sprawy": "Dokończenie obdukcji Żyda Dawida Krawca z ranami pod prawym okiem, na nosie, twarzy i wyrwanymi włosami z pejsów (opatrzony przez uczonego Wojciecha Zarzyckiego). Poniżej wpis ze środy przed Trzema Królami (2 I 1760 r.): początek manifestacji Krzysztofa Wąsika przeciw przedmieszczaninowi Joachimowi Karabaszowi o pobicie (ciąg dalszy na fol. 89r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 88v]\n"
            "...obywatela Kraśn[ickiego], ktory przyszedłszy do Urzędu naszego prezentował rany swoie na przod pod prawym okiem raz krwawy wzdłuż na pułtora członka, wszerz na pół cala, na teyże stronie na nosie raz krwawy wzdłuż na dwa członki wszerz na pół cala, na teyże stronie za dołku zbity y sini wzdłuż na pułtora członka, wszerz na cal ieden, tak sama twarz spuchła y posiniała, włosy z peysom wytargane, ktory prezentowano w Urzędzie naszym na głowie cało fatyguie winę daiąc winę opatrzonemu Woyciechowi Zarzyckiemu uczonemu lubelskiemu.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras[nicense] Feria 4ta ante Festum SS. Trium Regum Anno Domini 1760.\n"
            "Przed Urzędem y Aktami ninieysz[emi] stanąwszy personaliter Krzysztof Wąsik solenie y iak naysolemniey manifestował się y protestował przeciw Uczciwego Joachima Karabasza [Karabacza?] Przed[mieszczanina] Kraśni[ckiego], ktory zapomniaw-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 181,
        "pagina": "fol. 89r",
        "data_rok": "1760 (2 I)",
        "osoby_i_podmioty": "Krzysztof Wąsik (Manifestant); Joachim Karabasz [Joachim Karabacz?] (Pozwany); Katarzyna Janiewska (Uczciwa de giente Gośkowiczówna, sprzedająca); Józef Pulanek (Kuśnierz, sąsiad miedzy); Adam Zalewski (Sławetny ławnik, sąsiad miedzy)",
        "kategoria": "Manifestacja / Donacja pola",
        "opis_sprawy": "Dokończenie manifestacji Krzysztofa Wąsika przeciw Joachimowi Karabaszowi o pobicie rękoma, wyrwanie włosów i siniak na prawej jagodzie. Poniżej donacja wieczysta Katarzyny Janiewskiej (de giente Gośkowiczówny), która sprzedaje swą ćwierć roli na Przedmieściu Zarzeczu (między kuśnierzem Józefem Pulankiem a ławnikiem Adamem Zalewskim) na pogrzeb swej matki za 24 zł (ciąg dalszy na fol. 89v).",
        "kwoty_i_podatki": "24 złt (cena ćwierci roli na pogrzeb matki)",
        "transkrypcja": (
            "[fol. 89r]\n"
            "...szy boiaźni P[ana] B[oga] y miłości bliźniego nie wie Manifestanta bił rękoma y włosy targał y ten toż prezentował w Urzędzie znak na iagodzie prawey brudny y posiniały, o ktorą krzywdę swoię iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y Aktami ninieysze[mi] w[łasnymi] stanąwszy personaliter Uczciwa Katarzyna Janiewska de giente Gośkowiczówna zdrowa na ciele y umyśle nie przymuszona ani żadnym błędem uwiedziona, iaśnie iawnie dobrowolnie zeznała y wyraźnemi słowy wyznała, iako ćwierć swoię własną na Przedmieściu Zarzeczu między miedzami z iedney strony Pulanka kuśnierza z drugiey strony Sław[etnego] Adama Zalewskiego [?], y iako ta ćwierć z dawna ograniczona iest, przedała na pogrzeb matki swoiey za sumę złotych polskich 24 oprocz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 182,
        "pagina": "fol. 89v",
        "data_rok": "1760 (2 I)",
        "osoby_i_podmioty": "Katarzyna Janiewska (Donatorka, podpis krzyżykiem); Józef Pałka (Uczciwy nabywca); Katarzyna Pałkowa (Żona Józefa Pałki, nabywczyni); Szymon Pniewowski (Sławetny ławnik kraśnicki); Grzegorz Jardzik (Uczciwy świadek donacji); Józef Skórzyński [Józef Skurzyński] (Szewczyk nieprzysięgły, poszkodowany)",
        "kategoria": "Donacja pola / Obdukcja pobicia",
        "opis_sprawy": "Dokończenie donacji Katarzyny Janiewskiej (+) dla Józefa Pałki i jego żony Katarzyny (przy ławniku Szymonie Pniewowskim i Grzegorzu Jardziku). Poniżej początek obdukcji szewczyka miejskiego nieprzysięgłego Józefa Skórzyńskiego (siniaki i guzy na głowie i pod lewym okiem; ciąg dalszy na fol. 90r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 89v]\n"
            "...innych kosztow Uczciwym Jozefowi Pałkowi y małżonce iego Katarzynie y ich sukcessorom wiecznemi czasy donacyą uczyniła, nic sobie prawa nie zostawuiąc ani sukcessorom swoim dla napomnionych kupców wieczyste dobrowolney ćwierci teyże przedażny pozwala każdego czasu wyprowadzenia Intromisyi y spokoyney posesyi, na co dla lepszey wiary y uwagi iako nie umiejąca pisać znakiem krzyża Ś[więtego] utwierdza:\n"
            "Katarzyna Janiewska (+)\n"
            "Przy tey donacyi byli Sławetny Szymon Pniewowski Ław[nik] Kraś[nicki], Uczciwy Grzegorz Jardzik.\n"
            "Sub eodem actu\n"
            "Obdukcyia Jozefa Skórzyńskiego szewczyka nie przysięgłego miasta, ktory przyszedłszy do Urzędu naszego prezentował rany swoie krwawe siniaki y zbite naprzod na głowie skura odciągnięta z włosami, pod okiem lewym siniak krwią zaszły, także nad tymże o-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 183,
        "pagina": "fol. 90r",
        "data_rok": "1760 (7 I)",
        "osoby_i_podmioty": "Józef Skórzyński [Józef Skurzyński] (Szewczyk, poszkodowany); Antoni Suliczyński (Sławetny ławnik kraśnicki, manifestant); Grzegorz Pilaszkiewicz (Sławetny przedmieszczanin kraśnicki, pozwany); Jan Zdybł [Jan Zdybeł] (Uczciwy mieszczanin kraśnicki, pozwany)",
        "kategoria": "Obdukcja pobicia / Manifestacja",
        "opis_sprawy": "Dokończenie obdukcji Józefa Skórzyńskiego (rany na lewej skroni, opuchnięta twarz, siniaki na obu rękach i zbite piersi). Poniżej wpis z poniedziałku po Trzech Królach (7 I 1760 r.): początek manifestacji ławnika Antoniego Suliczyńskiego przeciw Grzegorzowi Pilaszkiewiczowi i Janowi Zdybłowi o pobicie kijem i rózgami (ciąg dalszy na fol. 90v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 90r]\n"
            "...kiem na samey powiece guz siny krwią zaszły wzdłuż na członku jednym wszerz na cal, na skroni lewey guz krwawy wzdłuż na członku jednym, y twarz spuchła, na szyi zdrap krwawy mały na dwa członki wzdłuż, wszerz na pół cala małego, także prawie cała krwią zbroczona, na lewey ręce siniak pod łokciem wzdłuż na pułtora członka, wszerz na dwa cale, pod samym łokciem na teyże ręce łokieć spuchła na kości gnatowey, na prawey ręce siniak wzdłuż na pułtora członka wszerz na cal ieden, po nożach na piersiach zbroczony krwią y piersi.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras[nicense] Feria Secunda post Festum SS. Trium Regum Anno 1760.\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Sławet[ny] Antoni Suliczyński Ł[awnik] K[raśnicki] solenie y iak naysolemniey manifestował się y protestował przeciw Sławet[nego] Grzegorza Pilaszkiewicza Pod[danego] Kraś[nickiego] y Uczciwego Jana Zdybła Mies[zczanina] Kraś[nickiego] oto z iakiey racyi Manifestant kłótnią y bokiem nakarmiony, y w niwecz zpo-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 184,
        "pagina": "fol. 90v",
        "data_rok": "1760 (7 I)",
        "osoby_i_podmioty": "Antoni Suliczyński (Ławnik, manifestant); Grzegorz Pilaszkiewicz (Pozwany); Jan Zdybł (Pozwany); Łukasz Pałka (Uczciwy przedmieszczanin kraśnicki, manifestant); Józef Jardzik (Uczciwy dziesiętnik piaskowy, pozwany); Wojciech Droś [Wojciech Drąś] (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Manifestacja / Szkoda w saniach",
        "opis_sprawy": "Dokończenie manifestacji Antoniego Suliczyńskiego przeciw Pilaszkiewiczowi i Zdybłowi (którzy skazali go bezprawnie na bicie rózgami, co jest sprzeczne z prawem magdeburskim dla mieszczan). Poniżej początek manifestacji Łukasza Pałki przeciw dziesiętnikowi z Piasków Józefowi Jardzikowi i Wojciechowi Drosiowi o zabranie i uszkodzenie sań z chomątem (ciąg dalszy na fol. 91r).",
        "kwoty_i_podatki": "2 tynfy (sanie); 3 złt 12 gr (zęby i postronki)",
        "transkrypcja": (
            "[fol. 90v]\n"
            "...niewierany y rozgami sieczony, poniewasz na Manifestanta obydwa świadczyli y okazyą do niesłusznego bicia byli, co nigdy nie iest praktykowana rzecz żeby mieszczanin pod Prawem Maydeburskim był dekretowany, w ktorey materyi Manifestant maiąc tak wielką krzywdę iako naysolemniey iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Łukasz Pałka Przed[mieszczanin] Kraśnik[i] solenie y iak naysolemniey manifestował się y protestował przeciw Uczciwych Jozefa Jardzika Dziesiętnika Piaskowego y Woyciecha Drosia Przed[mieszczanina] Kraśn[ickiego], ktorzy Manifestantowi wielką krzywdę uczynili osobliwie że Manifestant prosił się Dziesiętnikowi ażeby nie iechał z żołnierzami, ale tenże Dziesiętnik serio przykazał Manifestantowi, a tenże Woyciech Droś z tey okazyi uczynił szkodę poniewasz porąbawszy sanie waloris Tynf[ów] 2, zębow waloru y z postronkami złot 3..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 185,
        "pagina": "fol. 91r",
        "data_rok": "1760 (9 I)",
        "osoby_i_podmioty": "Łukasz Pałka (Manifestant); Wojciech Droś [Wojciech Drąś] (Pozwany); Frydor Kowalczyk [Fiedor Kowalczyk] (Uczciwy mieszczanin na Piaskach, zastawiający); Antoni Pyzik (Uczciwy przedmieszczanin kraśnicki, zastawnik)",
        "kategoria": "Manifestacja / Zastaw pola",
        "opis_sprawy": "Dokończenie manifestacji Łukasza Pałki przeciw Wojciechowi Drosiowi (zgubił sanie i chomąto o wartości 2 zł 12 gr, uciekł przed żołnierzami). Poniżej wpis ze środy po Trzech Królach (9 I 1760 r.): zapis zastawny dwóch stajek pola na Przedmieściu Piaskach przez Fiedora Kowalczyka dla Antoniego Pyzika za dwa talary i 4 zł 24 gr procentu (ciąg dalszy na fol. 91v).",
        "kwoty_i_podatki": "12 gr (zęby); 2 złt (chomąto); 2 talary + 4 złt 24 gr (zastaw)",
        "transkrypcja": (
            "[fol. 91r]\n"
            "...groszy 12, kłonicą zębów złot 2 z pogubieniem, w ktorey materyi Woyciecha Drosia obligował Manifestant dawszy mu sukmanę y sustentacyą iako ktokolwiek, poniewasz żołnierzow zgubiwszy sanie y konie rzeczy Manifestanta uciekł z tey rzeczy że żołnierzom zgubił chomąto, w ktory materyi maiąc krzywdę iterum atque iterum manifestat et protestat.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cra[snicense] Feria 4ta post Festum SS. Trium Regum proxima Anno 1760.\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Frydor Kowalczyk Mies[zczanin] maiąc potrzebę swoię y sukcesyą na Przedmieściu Piaskach po rodzicach swoich puścił dwoie staiek w dwuch palach połych w szesnaście złot 4 gro 24 przysięgłego Uczciwemu Antoniemu Pyzikowi P[rzedmieszczaninowi] K[raśnickiemu] do oddania pieniędzy y puty trzymać powinien pokiey dwoch Talarow nie odda wyży wyrażony Frydor Kowalczyk, na co..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 186,
        "pagina": "fol. 91v",
        "data_rok": "1760 (9 I)",
        "osoby_i_podmioty": "Frydor Kowalczyk [Fiedor Kowalczyk] (Zastawiający, podpis krzyżykiem); Antoni Pyzik (Zastawnik); Szachna wdowa (Starozakonna aktorka); Andrzej Rzatkowski (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Zastaw pola / Sprawa o dług",
        "opis_sprawy": "Dokończenie zastawu Fiedora Kowalczyka (+) dla Antoniego Pyzika (ma trzymać grunt do jednego roku aż do spłaty). Poniżej sprawa starozakonnej Szachnowej wdowy przeciw Andrzejowi Rzatkowskiemu o 44 zł długu (pozwany przyznaje tylko 34 zł; sąd odracza sprawę do piątku celem ugody przez przyjaciół).",
        "kwoty_i_podatki": "44 złt (roszczenie); 34 złt (uznany dług)",
        "transkrypcja": (
            "[fol. 91v]\n"
            "...dla lepszey wiary y uwagi iako nie umiejący pisać znakiem krzyża Ś[więtego] utwierdza. Ten grunt powinien trzymać do roku iednego alias do ś[w.] Jerzego według zgody:\n"
            "Frydor Kowalczyk (+)\n"
            "Sub eodem actu\n"
            "W sprawie przez Starozakonną Szachnową wdowę aktorkę sprawy z iedney, a pozwanego Uczciwego Andrzeia Rzatkowskiego Przed[mieszczanina] Kraśni[ckiego] z drugiey, a to racyą długu aktorki złot 44 o ktory się upomina od pozwanego, ale pozwany negował, przyznaiąc tylko złot 34 według rachunku, przeto Sąd nasz ninieyszy Woyt[owski] Ławniczy uważywszy między stronami kontrowersyą daie dylacyą do piątku następuiącego, y pod to dylacyą Sąd nasz naznacza y daie na przyiacioł ażeby obie strony wziąwszy sobie po przyiacielu zgodę uczynili a prywatnie by ich przyiaciele nie zgodzili na termin następuiący bez pozwu stawali.\n"
            "Sub eodem actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 187,
        "pagina": "fol. 91v [dublet mikrofilmowy]",
        "data_rok": "1760 (9 I)",
        "osoby_i_podmioty": "Brak nowych podmiotów (dublet mikrofilmowy skanu #186)",
        "kategoria": "Dublet mikrofilmowy (fol. 91v)",
        "opis_sprawy": "Klatka mikrofilmowa będąca powtórnym zdjęciem karty fol. 91v (identyczna treść jak na skanie #186).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 91v — dublet mikrofilmowy skanu #186]\n"
            "...dla lepszey wiary y uwagi iako nie umiejący pisać znakiem krzyża Ś[więtego] utwierdza. Ten grunt powinien trzymać do roku iednego alias do ś[w.] Jerzego według zgody:\n"
            "Frydor Kowalczyk (+)\n"
            "Sub eodem actu\n"
            "W sprawie przez Starozakonną Szachnową wdowę aktorkę sprawy z iedney, a pozwanego Uczciwego Andrzeia Rzatkowskiego Przed[mieszczanina] Kraśni[ckiego] z drugiey, a to racyą długu aktorki złot 44 o ktory się upomina od pozwanego, ale pozwany negował, przyznaiąc tylko złot 34 według rachunku, przeto Sąd nasz ninieyszy Woyt[owski] Ławniczy uważywszy między stronami kontrowersyą daie dylacyą do piątku następuiącego, y pod to dylacyą Sąd nasz naznacza y daie na przyiacioł ażeby obie strony wziąwszy sobie po przyiacielu zgodę uczynili a prywatnie by ich przyiaciele nie zgodzili na termin następuiący bez pozwu stawali.\n"
            "Sub eodem actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 188,
        "pagina": "fol. 92r",
        "data_rok": "1760 (9 I)",
        "osoby_i_podmioty": "Łukasz Pałka (Uczciwy przedmieszczanin kraśnicki, aktor); Wojciech Droś [Wojciech Drąś] (Uczciwy przedmieszczanin kraśnicki, pozwany); Antoni Pyzik (Uczciwy przedmieszczanin kraśnicki, ręczyciel)",
        "kategoria": "Dekret odszkodowawczy / Rękojmia",
        "opis_sprawy": "Dekret w sprawie Łukasza Pałki przeciw Wojciechowi Drosiowi o zgubione sanie i chomąto (pozwany ma zapłacić 3 zł 24 gr za szkody i koszty oraz iść do więzienia do czasu zadośćuczynienia). Poniżej rękojmia Antoniego Pyzika, że Wojciech Droś nazajutrz zaspokoi aktora.",
        "kwoty_i_podatki": "3 złt 24 gr (odszkodowanie i koszty)",
        "transkrypcja": (
            "[fol. 92r]\n"
            "W sprawie przez Uczciwego Łukasza Pałki P[rzedmieszczanina] K[raśnickiego] aktora sprawy z iedney, a pozwanego Uczciwego Woyciecha Drosia P[rzedmieszczanina] K[raśnickiego] z drugiey, a to racyą zgubionych sani y z postronkami potrzebnikami kłonicem y kłotkami o ktore szkodę upomina się aktor od pozwanego, y pozwany przyznał że stracił, poniewasz uciekł z wszelkiey pracy aktora. Sąd nasz ninieyszy uważywszy między stronami kontrowersye nakazuie ażeby pozwany dał złot 3 gro 24 aktorowi za wszystkie szkody z kosztami prawnemi, poniewasz by pozwany powinien by dać pewniey więcey, tylko Sąd nad pozwanym ma dyskrecyą, po przeczytanym Dekrecie pozwany ma puść na dobrowolne więzienie, y puty siedzieć będzie pokiey strony y Sądu nie uspokoi.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Antoni Pyzik P[rzedmieszczanin] K[raśnicki] ręczył za więzienia z tey racyi iako Uczciwy Woyciech Droś dnia iutrzeyszego uspokoi według Dekretu należące gr[osze], a gdzieby nie uspokoił rękoiemca za to odpowiada Antoni Pyzik."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 189,
        "pagina": "fol. 92v",
        "data_rok": "1760 (11 I)",
        "osoby_i_podmioty": "Mikołaj Nowak [Nicolaus Nowak] (Uczciwy aktor); Wojciech Pałka [Adalbertus Pałka] (Uczciwy pozwany); Antoni Tokarz [Antoni Tokarczyk] (Uczciwy młodzian, syn Pawłowej Tokarowej, świadek 1 / pozwany); Katarzyna Wójcikowa (Żona Krzysztofa Wójcika, z domu Tokarówna, świadek 2 / pozwana); Krzysztof Wójcik (Pozwany)",
        "kategoria": "Inkwizycja świadków / Sprawa o kradzież",
        "opis_sprawy": "Wpis z piątku po Trzech Królach (11 I 1760 r.): inkwizycja świadków ze strony Mikołaja Nowaka przeciw Wojciechowi Pałce (Antoni Tokarczyk młodzian oraz Katarzyna żona Krzysztofa Wójcika zeznali, że nie dali żadnego powodu). Poniżej sprawa Mikołaja Nowaka przeciw Wojciechowi Pałce, Antoniemu Tokarzowi (synowi Pawłowej Tokarowej), Krzysztofowi Wójcikowi i jego żonie Katarzynie o kradzież różnych rzeczy (dylacja do poniedziałku).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 92v]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 6ta post Festum SS. Trium Regum proxima 1760.\n"
            "Interogatoryia ex Parte Honesti Nicolai Nowak actoris Crasni[censis] Contra Honestum Adalbertum Pałka.\n"
            "Testis 1mus Honestus Antonius Tokarczyk Juvenis zeznał, nic żadney racyi nie dał, y wszystkiego się zaparł.\n"
            "Testis 2da Katarzyna Krzysztofa Woycika żona zeznała nic żadney racyi nie zaparła się.\n"
            "Sub eodem actu\n"
            "W sprawie przez Uczciwego Mikołaja Nowaka P[rzedmieszczanina] K[raśnickiego] aktora sprawy z iedney, a pozwanych Woyciecha Pałki, Antoniego Tokarza młodziana Pawłowey Tokarowey syna, także Krzysztofa Woycika na imię Katarzyny żony z drugiey strony, a to racyą rożney kradzieży. Sąd nasz ninieyszy Woyt[owski] Ławnic[zy] uważywszy między stronami kontrowersyą, a że Sąd nasz dobrey w tey materyi nie ma informacyi, a do tego unikaiąc obrazy Pana Boga daie dylacyą na..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 190,
        "pagina": "fol. 93r",
        "data_rok": "1760 (14 I)",
        "osoby_i_podmioty": "Mikołaj Nowak (Uczciwy aktor); Wojciech Pałka (Uczciwy contumax); Antoni Tokarz (Syn Pawłowej Tokarowej, contumax); Pawłowa Tokarowa (Matka Antoniego); Krzysztof Wójcik (Contumax); Katarzyna Wójcikowa (Z domu Tokarówna, żona Krzysztofa, contumax)",
        "kategoria": "Dekret dylacyjny / Dekret zaoczny",
        "opis_sprawy": "Dokończenie dylacji w sprawie kradzieży (deliberacja do poniedziałku bez pozwu). Poniżej wpis z poniedziałku przed św. Agnieszką (14 I 1760 r.): dekret zaoczny (contumaces) przeciw Wojciechowi Pałce, Antoniemu Tokarzowi, Krzysztofowi Wójcikowi i jego żonie Katarzynie Tokarównie za niestawiennictwo w sprawie Mikołaja Nowaka (kara 4 grzywien po połowie stronie i sądowi oraz osadzenie w wieży; ciąg dalszy na fol. 93v).",
        "kwoty_i_podatki": "4 grzywny (stronie i Sądowi per medium)",
        "transkrypcja": (
            "[fol. 93r]\n"
            "...poniedziałek następuiący ażeby tak aktor iako y pozwani poniewasz osobliwie pozwanym daie deliberacyą, a prywatnie by nie wywiedli sumieniem dopiero Sąd nasz rozkaże stawać bez pozwu, a dopiero Sądu naszego surowa nastąpi exekucya.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria Secunda ante Festum SS. Agnetis proxima 1760 Anno.\n"
            "Poniewasz według Dekretu Dilacionis Sądu naszego Woyt[owskiego] Ławn[iczego] Uczciwi Woyciech Pałka, Antoni Tokarz syn Pawłowey Tokarowey, Krzysztofa żona Woycika na imię Katarzyna de giente Tokarówna, a że Sąd nasz Uczciwego Mikołaja Nowaka sprawa na dziś przypadaiąca dzeń o co sami nie stanęli do Sądu naszego y nie posłuszni Prawu naszemu, więc według Prawa Maydeburskiego Contumaces zostali alias pro inobediencia powinni dać Parti grzywien 4 Sądowi per medium y do wieży puść powinni y siedzieć puty pokiey strony y Sądu nie uspokoią, poniewasz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 191,
        "pagina": "fol. 93v",
        "data_rok": "1760 (18 I)",
        "osoby_i_podmioty": "Mikołaj Nowak (Aktor); Szymon Pniewowski (Sławetny ławnik kraśnicki); Adam Radła (Sławetny ławnik kraśnicki); Antoni Sulikowski (Zawieszony w urzędzie); Mikołaj Nowacki (Uczciwy świadek)",
        "kategoria": "Dekret zaoczny / Degradacja urzędnika",
        "opis_sprawy": "Dokończenie dekretu zaocznego przy ławnikach Szymonie Pniewowskim i Adamie Radle. Poniżej decyzja sądu o zawieszeniu/odsunięciu Antoniego Sulikowskiego od urzędu za wyjawianie sekretów sądowych, wyprowadzanie na śmierć (?) i znieważanie osób duchownych w gospodzie (przy ławnikach Szymonie Pniewowskim, Adamie Radle i Mikołaju Nowackim). Poniżej nagłówek sesji z piątku przed św. Agnieszką (18 I 1760 r.).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 93v]\n"
            "...Sąd nasz na termin naznaczył, lecz aktor stanął a pozwani nie stanęli, przy tey kondemna[cie] byli Sławet[ni] Szymon Pniewowski, Adam Radła Ław[nicy] Kraś[niccy].\n"
            "Sub eodem actu\n"
            "Antoni Sulik[owski] od Sądu naszego iest dekretowany ani przypuszczony będzie do elekcyi, putey za swoię winę nie odpowie, poniewasz sekreta Sądu naszego wyiawiał y do tego Sędziego na śmierć wyprowadzał, duchowne osoby obmawiał y posponował na gospodzie, więc nie będzie przypuszczony, przy tym anonsie byli Sław[etni] Szymon Pniewowski, Adam Radła Ław[nicy], Uczciwy Mikołay Nowacki M[ieszczanin] K[raśnicki].\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni[cense] Feria 6ta ante Festum Sanctae Agnetis proxima 1760 Anno."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 192,
        "pagina": "fol. 94r",
        "data_rok": "1760 (18 I)",
        "osoby_i_podmioty": "Mikołaj Nowak (Uczciwy przedmieszczanin kraśnicki, manifestant); Antoni Tokarz [Antoni Tokarczyk] (Uczciwy młodzian, pozwany)",
        "kategoria": "Manifestacja / Taksa fantów",
        "opis_sprawy": "Manifestacja Mikołaja Nowaka przeciw młodzianowi Antoniemu Tokarczykowi, który mimo wyroku zaocznego nie zadośćuczynił mu ani sądowi, lecz przyszedł do gospody miejskiej i porwał się do bicia manifestanta. Poniżej początek taksy: kontusz zielony zderowany (16 zł) i kożuch zderowany (9 zł; ciąg dalszy na fol. 94v).",
        "kwoty_i_podatki": "16 złt (kontusz); 9 złt (kożuch)",
        "transkrypcja": (
            "[fol. 94r]\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Mikołay Nowak P[rzedmieszczanin] K[raśnicki] solenie y iak naysolemniey manifestował się y protestował przeciw Uczciwego Antoniego Tokarczyka Młodziana, ktory będąc pozwany do Sądu od Manifestanta strony kradzieży, y będąc skondemnowany, lubo stanął na termin naznaczony, ale żadney Manifestantowi nie uczynił satysfakcyi, także y Sąd nie uspokoił y lekce sobie Prawo ważył, y po tym przyszedłszy do Gospody Miasto satysfakcyi chciał Manifestanta bić y do niego się porwał, ale Manifestant musiał z tey gospody uść oświadczywszy się ludźmi godnemi, w ktorey materyi Manifestant inkwizycyami dowodzić będzie, y iako naysolemniey iterum manifestat et protestat.\n"
            "Sub eodem actu\n"
            "Taxa kontusza zielonego duzo zderowanego, ktorego kontusza iest taxowany złot 16. Także kożuch zderowany taxowany złot 9."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 193,
        "pagina": "fol. 94v",
        "data_rok": "1760 (18 I)",
        "osoby_i_podmioty": "Adam Posuniak (Uczciwy mieszczanin kraśnicki, właściciel fantów); Moszek Bracznowicz [Moszek] (Starozakonny obywatel kraśnicki, zastawnik); Wojciech Pałka (Uczciwy przedmieszczanin kraśnicki, manifestant); Mikołaj Nowak (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Taksa fantów / Kontrmanifestacja",
        "opis_sprawy": "Dokończenie taksy fantów Adama Posuniaka (4 sznurki drobnych koralików i paciorki za 6 zł) przyniesionych do urzędu przez Żyda Moszka Bracznowicza. Poniżej manifestacja Wojciecha Pałki przeciw Mikołajowi Nowakowi o publiczne pomówienie go przed sąsiadami i na sesji wójtowskiej o kradzież i chodzenie w parcianym płótnie z jego płótna.",
        "kwoty_i_podatki": "6 złt (koraliki i paciorki)",
        "transkrypcja": (
            "[fol. 94v]\n"
            "...koraliki sznurków 4 drobnych y między temi koralikami tak lud iako y paciorki znaydowały się złot 6. Te fanty były Uczciwego Adama Posuniaka M[ieszczanina] K[raśnickiego]. Też same fanty przyniósł do Urzędu naszego Starozakonny Moszek Bracznowicz obywatel Kraśn[icki].\n"
            "Sub eodem actu\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Woyciech Pałka Przed[mieszczanin] Kraśni[cki] solenie y iak naysolemniey manifestował się y protestował przeciw Uczciwego Mikołaja Nowaka Przed[mieszczanina] Kraśni[ckiego] oto iako Mikołay Nowak nie wiedzieć z iakiey racyi zadał złodzieystwo publicznie nie tylko przed ludźmi y sąsiadami, ale też y do syna wey izbie woytowskiey zadał Manifestantowi mówiąc te słowa: żeś ty w tey parciance chodzisz z mego płótna, także o różne rzeczy iako o kosę y trustę, w czym Manifestant o tak wielką kalumnią swoię inkwizycyami dowodzić zechce, y solenie przeciw Uczciwego Nowaka uczynił manifestacyą."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 194,
        "pagina": "fol. 95r",
        "data_rok": "1760 (31 I)",
        "osoby_i_podmioty": "Mikołaj Nowak (Uczciwy przedmieszczanin kraśnicki, manifestant); Antoni Tokarz (Młodzian, pozwany); Krzysztof Wójcik (Pozwany); Katarzyna Wójcikowa (Żona Krzysztofa, pozwana); Wiktoria Tokarówna (Panna de giente Tokarówna, pozwana); Marcin Koza (Uczciwy przedmieszczanin kraśnicki, manifestant); Wojciech Koza (Przedmieszczanin kraśnicki, manifestant); Józef Koza (Przedmieszczanin kraśnicki, manifestant)",
        "kategoria": "Manifestacja / Sesja sądowa",
        "opis_sprawy": "Manifestacja Mikołaja Nowaka przeciw Antoniemu Tokarzowi młodzianowi, Krzysztofowi Wójcikowi, jego żonie Katarzynie i pannie Wiktorii de giente Tokarównie o niestawiennictwo przed sądem mimo pozwu. Poniżej wpis z czwartku przed Oczyszczeniem NMP (31 I 1760 r.): początek manifestacji Marcina, Wojciecha i Józefa Kozów (ciąg dalszy na fol. 95v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 95r]\n"
            "Sub eodem actu\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Mikołay Nowak Przed[mieszczanin] Kraśni[cki] solenie y iak naysolemniey manifestował się przeciw Uczciwych Antoniego Tokarza Młodziana y Krzysztofa Woycika żony na imię Katarzyny y Wiktorii Panny de giente Tokarówny, ktorzy będąc pozwani do Sądu naszego nie stanęli y nie byli posłuszni y Prawo lekce sobie ważyli y Manifestanta do niewinnych kosztow przyprowadzili. Więc w tey materyi Manifestant iako naysolemniey iterum atque iterum manifestat et protestat.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cra[snicense] Feria 5ta ante Festum Purificationis B[eatae] V[irginis] Mariae proxima Anno 1760.\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwi Marcin Koza, Woyciech Koza..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 195,
        "pagina": "fol. 95v",
        "data_rok": "1760 (31 I)",
        "osoby_i_podmioty": "Marcin Koza (Przedmieszczanin kraśnicki, manifestant); Wojciech Koza (Przedmieszczanin kraśnicki, manifestant); Józef Koza (Przedmieszczanin kraśnicki, manifestant); Antoni Panek (Uczciwy przedmieszczanin kraśnicki, pozwany); Bartłomiej Celey [Bartłomiej Celay] (Uczciwy przedmieszczanin kraśnicki, nabywca); Wojciech Pałka (Uczciwy przedmieszczanin kraśnicki, zbywca); Marcin Droś [Marcin Drąś] (Uczciwy sąsiad miedzy); Łukasz Rymarz (Uczciwy sąsiad miedzy); Grzegorz Pilaszkiewicz (Sławetny rezydent); Szymon Pniewowski (Sławetny rezydent)",
        "kategoria": "Manifestacja / Intromisja pola",
        "opis_sprawy": "Dokończenie manifestacji Marcina, Wojciecha i Józefa Kozów przeciw Antoniemu Pance o pomówienie ich w gospodzie o kradzież koni. Poniżej intromisja Bartłomieja Celeya do kwatery pola na Zarzeczu (między Marcinem Drosiem a Łukaszem Rymarzem) kupionej od Wojciecha Pałki za 55 zł, przeprowadzona przez rezydentów Grzegorza Pilaszkiewicza i Szymona Pniewowskiego (ciąg dalszy na fol. 96r).",
        "kwoty_i_podatki": "55 złt (cena kwatery pola)",
        "transkrypcja": (
            "[fol. 95v]\n"
            "...Koza, Jozef Koza Przed[mieszczanie] Kraśni[ccy] solenie y iak naysolemniey manifestowali się y protestowali przeciw Uczciwego Antoniego Panki Przed[mieszczanina] Kraśni[ckiego] oto iż ten nie wiedzieć z iakiey racyi Manifestantom zadał złodzieystwo iako by krowę konie mieli skortyżować y publicznie w gospodzie zadał, w ktorey materyi Manifestanci inkwizycyami dowodzić będzie y iako naysolemniey manifestuią się y protestuią.\n"
            "Sub eodem actu\n"
            "Intromisyia wyprowadzona przez Uczciwego Bartłomieia Celeya P[rzedmieszczanina] K[raśnickiego], ktory kupił kwaterę Pola u Uczciwego Woyciecha Pałki P[rzedmieszczanina] K[raśnickiego] za sumę złot pol[skich] 55 z kosztami, ta kwatera leży na Zarzeczu między miedzami z iedney Uczciwego Marcina Drosia, z drugiey strony Uczciwego Łukasza Rymarza, na tey Intromisyi byli Sławet[ni] Mężowie Grzegorz Pilaszkiewicz na ten czas Rezyd[ent], Szymon Pnie-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 196,
        "pagina": "fol. 96r",
        "data_rok": "1760 (1 II)",
        "osoby_i_podmioty": "Szymon Pniewowski (Ławnik kraśnicki, aktor); Antoni Pilaszkiewicz (Sławetny ławnik); Franciszek Barankiewicz (Sławetny ławnik); Maciej Piotroszczyk (Uczciwy sąsiad); Andrzej Piotroszczyk (Sąsiad); Wojciech Ziemba (Przedmieszczanin kraśnicki, sąsiad); Marianna Mandatka (Zmarła żona); Agnieszka Kawecka (Uczciwa wdowa, pozwana); Łapina wdowa (Pozwana); Córka Łapinej wdowy (Służąca)",
        "kategoria": "Intromisja pola / Sprawa o służbę",
        "opis_sprawy": "Dokończenie intromisji przy ławnikach Antonim Pilaszkiewiczu i Franciszku Barankiewiczu oraz sąsiadach Macieju i Andrzeju Piotroszczykach i Wojciechu Ziembie (uznana sukcesja po zmarłej żonie Mariannie Mandatce). Poniżej wpis z piątku przed Oczyszczeniem NMP (1 II 1760 r.): sprawa ławnika Szymona Pniewowskiego przeciw wdowom Agnieszce Kaweckiej i Łapinej o opuszczenie służby przez córkę Łapinej (ciąg dalszy na fol. 96v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 96r]\n"
            "...wowski, Antoni Pilaszkiewicz, Franciszek Barankiewicz Ławnicy y ta Intromisya nie była aresztowana, także też uczciwi sąsiedzi Maciey Piotroszczyk y Andrzey Piotroszczyk y Woyciech Ziemba Przedm[ieszczanie] Kraśni[ccy] przyznali jako prawdziwa sukcesyia po żonie iego Mariannie Mandatce.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras[nicense] Feria 6ta ante Festum Purificationis B[eatae] V[irginis] Mariae Anno Domini 1760.\n"
            "W sprawie przez Sławet[nego] Szymona Pniewowskiego Ławni[ka] Kraśni[ckiego] Aktora sprawy z iedney, a pozwanych Uczciwych Agnieszki Kawecki wdowy także y Łapini wdowy z drugiey, a to racyą córki Łapini wdowy ktora przyjęła służbę u aktora, a potym bez wiadomości aktora porzuciła y poszła bez..., y potym córka Łapini..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 197,
        "pagina": "fol. 96v",
        "data_rok": "1760 (4 II)",
        "osoby_i_podmioty": "Szymon Pniewowski (Ławnik, aktor); Kawecka wdowa (Pozwana); Franciszek Pała [Franciszek Pałka] (Uczciwy manifestant); Antoni Maciek [alias wdowy synek] (Pozwany)",
        "kategoria": "Dylacja / Manifestacja i obdukcja",
        "opis_sprawy": "Dokończenie dylacji w sprawie Szymona Pniewowskiego do poniedziałku. Poniżej wpis z poniedziałku po Oczyszczeniu NMP (4 II 1760 r.): manifestacja i obdukcja Franciszka Pały przeciw Antoniemu Maćkowi (synowi wdowy) o pobicie i sponiewieranie w gospodzie wbrew prawu magdeburskiemu (ciąg dalszy na fol. 97r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 96v]\n"
            "...gdy była pozwana do Sądu exkurowała się że by pasłużyła tylko że Kawecka wdowa zganiła y inne osoby, w ktory materyi Sąd nasz daie dylacyą do poniedziałku następuiącego, poniewasz Sąd nasz dobrey nie ma informacyi.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni[cense] Feria Secunda post Festum Purificationis B[eatae] V[irginis] Maryie 1760 Anno.\n"
            "Przed Urzędem y Aktami ninieyszemi stanąwszy personaliter Uczciwy Franciszek Pała solenie y iak naysolemniey manifestował się y protestował przeciw Antoniego Maćka P[rzedmieszczanina] K[raśnickiego] alias wdowy syna, ktory zapomniawszy boiaźni Pana Boga y miłości bliźniego, y do tego wielkiemi iest zaostrzony karami Prawo Maydeburskie gdyż Manifestanta nie wiedzieć z iakiey racyi Antoni Maciek w gospodzie bił y poniewierał, y tenże Manifestant rany swoie krwawe y sine pokazał, naprzod na no-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 198,
        "pagina": "fol. 97r",
        "data_rok": "1760 (4 II)",
        "osoby_i_podmioty": "Franciszek Pała [Franciszek Pałka] (Poszkodowany, manifestant); Szymon Pniewowski (Sławetny ławnik kraśnicki, aktor); Agnieszka Kawecka (Uczciwa wdowa, pozwana); Monika Grzegorzowa [Gryszyni Myśliczki?] (Pozwana); Bartłomiejowa Łapczyna [Łapina wdowa] (Uczciwa matka służącej)",
        "kategoria": "Obdukcja pobicia / Sprawa o plotki",
        "opis_sprawy": "Dokończenie obdukcji Franciszka Pały (rany na nosie, nad prawym i lewym okiem, opuchnięty nos, rana na lewej stronie zbroczona krwią). Poniżej kontynuacja sprawy ławnika Szymona Pniewowskiego przeciw wdowom Agnieszce Kaweckiej i Monice Grzegorzowej o zganienie służby i rozsiewanie plotek przeciw córce Bartłomiejowej Łapczynej (ciąg dalszy na fol. 97v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 97r]\n"
            "...sie krwawy mały, y niżey nosa raz krwawy mały, nad okiem prawym raz krwawy na pół cala małego długością y spuchły, na teyże stronie zdrap krwawy na cal mały, drugi nad prawym okiem zdrap mały, krwawy nos cały spuchły prawie cały, nad lewym okiem zdrapow małych trzy krwawych y spuchłych, na stronie lewey raz zbity y krwią zaszły na głowie fatyguie poniewasz był straszony, w ktory materyi Manifestant iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu\n"
            "W sprawie przez Sławet[nego] Szymona Pniewowskiego Ławn[ika] Kraśni[ckiego] aktora sprawy z iedney, a pozwanych Uczciwych Agnieszki Kawecki wdowy także y Gryszyni Myśliczki [?] z drugiey, a to racyą odganienia sługi uczciwey Bartłomieyowey Łapczyny córki, iako rzetelnie y sprawiedliwie obie strony Sąd nasz examinował, y uważywszy nasz Sąd Woyt[owski] y Ławn[iczy]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 199,
        "pagina": "fol. 97v",
        "data_rok": "1760 (6 II)",
        "osoby_i_podmioty": "Szymon Pniewowski (Aktor); Agnieszka Kawecka (Uczciwa wdowa, pozwana); Monika Grzegorzowa (Pozwana); Grzegorz Jardzik (Uczciwy pozwany); Wojciech Trujczak [Wojciech Trojczak] (Uczciwy przedmieszczanin kraśnicki, aktor)",
        "kategoria": "Dekret za plotki / Sprawa o kradzież",
        "opis_sprawy": "Dekret w sprawie Szymona Pniewowskiego: uznając winę za szerzenie plotek, sąd nakazuje Agnieszce Kaweckiej przeprosiny aktora i 1 grzywnę sądowi, a Monice Grzegorzowej 1 grzywnę po połowie dla aktora i sądu oraz uroczyste przeprosiny pod rygorem więzienia. Poniżej wpis ze środy po Oczyszczeniu NMP (6 II 1760 r.): początek sprawy Wojciecha Trujczaka przeciw Grzegorzowi Jardzikowi o zadanie kradzieży konia (ciąg dalszy na fol. 98r).",
        "kwoty_i_podatki": "1 grzywna (Kawecka Sądowi); 1 grzywna (Grzegorzowa aktorowi i Sądowi per medium)",
        "transkrypcja": (
            "[fol. 97v]\n"
            "...że strona pozwana iest winna, y powinna by surowo karana być, ale unikaiąc obrazy Pana Boga że takie baśnie y plotki sieią się w mieście naszym, y żeby na potym nie było tego, nakazuie Sąd nasz ażeby aktorowi primarią uczciwa Kawecka wdowa powinna aktorowi uczynić przez ludzi godnych deprekacyą Sądowi za przestrogę dać grzywnę iedną, a druga Monicyna Grzegorzowa że więcey wieś y plotek narobiła ma dać aktorowi grzywnę iedną Sądowi per medium y do tego solenną powinna z mężem y z godnemi uczynić deprekacyą, po przeczytanym Dekrecie pozwane powinni puść na dobrowolne więzienie y puty siedzieć będą pokiey według Dekretu nie uspokoią.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria 4ta post Festum Purificationis B[eatae] Mariae Anno Domini 1760.\n"
            "Lubo według Prawa Maydeburskiego pozwany był uczciwy Grzegorz Jardzik od uczciwego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 200,
        "pagina": "fol. 98r",
        "data_rok": "1760 (6 II)",
        "osoby_i_podmioty": "Wojciech Trujczak [Wojciech Trojczak] (Uczciwy przedmieszczanin kraśnicki, podpis krzyżykiem); Grzegorz Jardzik (Uczciwy podpis krzyżykiem); Jan Śliwa [Jan Śliski?] (Uczciwy aktor); Sebastian Pawlicki (Uczciwy pozwany); Grzegorz Grąbka [Grzegorz Gronka] (Uczciwy pozwany)",
        "kategoria": "Ugoda pod wadium / Sprawa o poniewieranie",
        "opis_sprawy": "Dokończenie sprawy i ugoda Wojciecha Trujczaka (+) z Grzegorzem Jardzikiem (+) pod wadium 12 grzywien i 4 tygodni wieży dla strony, która wznowiłaby kalumnię. Poniżej początek sprawy Jana Śliwy przeciw Sebastianowi Pawlickiemu i Grzegorzowi Grąbce o poniewieranie ojca aktora pozostającego w słabości (ciąg dalszy na fol. 98v).",
        "kwoty_i_podatki": "12 grzywien + 4 niedziele wieży (wadium)",
        "transkrypcja": (
            "[fol. 98r]\n"
            "...Woyciecha Truyczaka Przed[mieszczanina] Kraśnick[iego] według zadania kurestwa y złodzieystwa gdy żonie iego zadał, ale uczciwy Woyciech Truyczak przyszedłszy do Urzędu naszego protestował się w tey materyi, y po tym zeszły się obie strony zgodę między sobą uczynili wieczną sub vadio grzywien dwanaście y wieży niedziel cztery ktora strona ponowi te kalumnią, na co dla lepszey wiary iako nie umiejący pisać znakiem krzyża Świętego utwierdzaią:\n"
            "Woyciech Truyczak (+)\n"
            "Grzegorz Jardzik (+)\n"
            "Sub eodem actu\n"
            "W sprawie przez uczciwego Jana Śliwy [Śliskiego?] aktora sprawy z iedney, a pozwanych uczciwych Sobestyana Pawlickiego, Grzegorza Gronki z drugiey strony, a to racyą poniewierki Oyca aktora, iako się przed Sądem naszym skarżył że od pozwanych nie ma sustentacyi y nigdzie skłonienia głowy będąc teraz w słabości, a do tego iusz prawie na to ten..."
        ),
        "link_swa": LINK_SWA,
    },
]

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordów Partii 8 do {OUTPUT_PATH}")
