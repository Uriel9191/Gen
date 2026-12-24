import json

with open("/home/ubuntu/workspace/Gen/main_data_j32_part10.json", "r", encoding="utf-8") as f:
    part10_records = json.load(f)

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990281"

part11_records = [
    {
        "nr_skanu": "251",
        "pagina": "125v",
        "data_rok": "1748 (7 VI)",
        "osoby_i_podmioty": "Tomasz Młynarczyk (Uczciwy, świadek); Wojciech Pełka (uczestnik bójki); Krzysztof Grzymek (Uczciwy, świadek); Jakubowa Bielecka (Uczciwa, aktorka); Łukasz Pełka (aktor); Maciej Latoszowicz (wzm.); Marcin Ćwiek (Uczciwy, aktor z małżonką); Antoni Zaniecki (Uczciwy, pozwany)",
        "kategoria": "Inkwizycja o bójkę u Mortka / Dylacja Bieleckiej i Pełki / Wyrok o bezprawne zamknięcie w domu (Ćwiek vs Zaniecki)",
        "opis_sprawy": "Dokończenie inkwizycji w sprawie bójki u Mortka Żyda (zeznania T. Młynarczyka i K. Grzymka); dylacja w sprawie Jakubowej Bieleckiej i Łukasza Pełki przeciw Maciejowi Latoszowiczowi; wyrok w sprawie Marcina Ćwieka i jego żony przeciw Antoniemu Zanieckiemu o wepchnięcie żony aktora do izby i bezprawne zamknięcie drzwi na skobel jak w więzieniu.",
        "transkrypcja": """125v.
Pełki a sam wziął Woyciecha Pełkę wziąłem z sobą do Izby y popędziłem go na łóżku mówiąc do niego nie chodź On się mnie wykradłszy y pobiegł do sieni iest po trzeci raz alem tam nie wychodził Czegom nie widział co się tam działo, po chwili wyszedłszy widziałem że iuż leżał na wznak na ziemi alem nie widział kto go bił.
3tius Testis Ucciwy Krzysztof Grzymek zeznał żem to widział kiedy się w Izbie bili y za czupryny się wodzili ale w sieni nie widziałem bom nie wychodził.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwą Jakubową Bielecką y Łukaszem Pełką Aktorami A ponieważ z swoiey Strony Maciey Latoszowicz stawił świadectwo iako się w Izbie bili. A Aktorka z Łukaszem Pełką żadnego świadectwa nie stawili swoiey Strony iako się bili y kto w sieni zaczyn Sąd daie dylacyją Stronom do poniedziałku przyszłego aby swego świadectwa stawili na podziatek sami zaś aby stawali do Sądu także y przyjaciele iako y Pozwani y z temi co bili na środę przyszłą bez pozwu pod temi Terminami.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Marcinem Ćwiekiem y Małżonką iego Aktorami A Pozwanym Ucciwym Antonim Zanieckim ratione że przyszedłszy Małżonka Aktorowa w Dom Pozwanego y nie zastawszy Matki Żony Pozwanego tandym z dobrey swoiey chęci prosiła Pozwanego do Miasta obiecując mu gorzałki kupić z którey idąc rzekła do Pozwanego nawiedź mi w Maszce Więzienie iako do izby samey Aktorka weszła pierwey Pozwany ią wepchnął y wziąwszy za drzwi według zeznania świadka y sługi ze sieni szydło wziął y na skobel założył. Co iest rzecz niegodziwa sługi Mieyskiego powinność odbierać y do funkcyi iego wtrącać się bywszy Mieszczaninem Ucciwym a czynić samo chęć opatrzywszy bez przymusu żadnego. Sąd między Stronami sprawy wyrozumiawszy nakazuie uważając na to że innym Sąsiadom konfuzyją uczynił Pozwany do tego niebędący mu nic winnie Aktorki w swym domu zamknąwszy na skobel a potym kazał słudze zamknąć...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "252",
        "pagina": "126",
        "data_rok": "1748 (7 VI)",
        "osoby_i_podmioty": "Marcin Ćwiek (Uczciwy, aktor z małżonką); Antoni Zaniecki (Uczciwy, pozwany); Andrzej Kępa (Uczciwy, aktor z małżonką); Kazimierz Młynarski (Uczciwy, aktor); Franciszek Barankowicz (Uczciwy, pozwany); Marcin Rymarz [Marcin Rymarczyk] (Uczciwy, aktor); Gertruda Rymarzowa Wdowa (pozwana); Paweł Rymarz (nieboszczyk, stryj Marcina, wzm.); Sebastyan Rymarz (nieboszczyk, ojciec Marcina, wzm.)",
        "kategoria": "Wyrok za bezprawne zamknięcie / Dylacje (Kępa vs Zaniecki, Młynarski vs Barankowicz) / Wyrok o spadek Rymarzów",
        "opis_sprawy": "Dokończenie wyroku Marcina Ćwieka przeciw Antoniemu Zanieckiemu (grzywna słudze, grzywna sądowi, więzienie i przeprosiny); dylacja Andrzeja Kępy przeciw Antoniemu Zanieckiemu o uderzenie żony w gębę; dylacja Kazimierza Młynarskiego przeciw Franciszkowi Barankowiczowi o zadanie złodziejstwa i fałszu; wyrok Marcina Rymarza przeciw bratowej Gertrudzie Rymarzowej Wdowie po Pawle Rymarzu o 1,5 ćwierci na Zarzeczu i pobudynki po Sebastyanie Rymarzu (z 15 zł sąd ustępuje podupadłej wdowie 5 zł -> 10 zł).",
        "transkrypcja": """126.
każdy więc zaś panie ma dać słudze grzywnę iednę y sądowi grzywnę y po przeczytanym Dekrecie aby poszedł na więzienie z którego nie wyjdzie póki nie uspokoi w grzywnach a po wyjściu z więzienia aby przeprosił Aktora z Małżonką iego y Sąd za to że bez pozwolenia Sądu ważył się kogo do więzienia wsadzać.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Andrzeiem Kępą y Małżonką iego Aktorami A Pozwanym Ucciwym Antonim Zanieckim oto ratione uderzenia w gębę Małżonkę Aktorową w tey sprawie daie Sąd dylacyją do środy przyszłey aby Pozwany stawił świadectwo iako go na to kto namawiał aby bić Aktorkę y rozczepić na gospodzie y sam pozwany aby bez pozwu pod wyżey wyrażonym Terminem stawał.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Kazimierzem Młynarskim Aktorem A Pozwanym Ucciwym Franciszkiem Barankowiczem oto ratione zadania sobie złodzieystwa y o inne pretensye Sąd między Stronami sprawy wyrozumiawszy że nie może z żadney z Stron słusznego dowodu powziąć Zaczyn Stronom daie dylacyją do środy przyszłey aby Strony sobie wszystkie pretensye na piśmie poodpisywali y pozwów posłali do Sądu Pozwany zaś ma stanąć bez pozwu na wyżey wyrażony Termin.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Marcinem Rymarzem Aktorem A Pozwaną Gertrudą Rymarzową Wdową niegdy zmarłego Pawła Rymarza Małżonką a stryiem Aktorowym iako to nieboszczyk Paweł Rymarz zubożawszy nieboszczyka Sebastyana Rymarza Oćca Aktorowego wziął półtorey ćwierci na Zarzeczu y pobudynki z stodołą a podiął się tenże Paweł Rymarz za Sebastyana Rymarza Oyca Aktorowego wypłacić dług Złotych dziewięćdziesiąt według powieści Pozwaney a Małżonki powtórnego Małżeństwa Pawła Rymarza po którym zostało z tey ćwierci dwie córki z teyże Gertrudy spłodzonych którym Córkom Testamentem swym legował te półtorey ćwierci, pobudynki zaś co gorsze za żywota swego poprzedał a co lepsze do swego domu pozabierał. Na który spłacunek ani rezygnacyi od Sebastyana Rymarza żadnego dokumentu pomieniona Gertruda Rymarzowa tak na te półtorey ćwierci tak y na pobudynki nie ma. Sąd zważywszy między Stronami sprawy wyrozumiawszy na to uważaiąc że pomieniony Marcin Rymarz będąc na ten czas małoletnim dziecięciem kiedy umierał Nieboszczyk Paweł Rymarz a do tego że tegoż Marcina Rymarza brat był Sukcessorem do tych półtora ćwierci y do pobudynków wszystkich, aby był...""",
        "kwoty_podatki": "1 + 1 grzywna (Zaniecki); 90 zł (rzekomy dług)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "253",
        "pagina": "126v",
        "data_rok": "1748 (31 V – 7 VI)",
        "osoby_i_podmioty": "Marcin Rymarz (aktor); Gertruda Rymarzowa Wdowa (pozwana); Sebastyan Rymarz (nieboszczyk, wzm.); Szczepan Bąk (mąż postrzelonej ze wsi Popkowic, kwitujący); Zofia Bąkowa (postrzelona żona Szczepana, kwitująca); Jan Woytowicz (czeladnik szewski z Bełżyc, sprawca); Antoni Zakrzewski [Antoni Zatorszewski] (Imć Pan, Administrator wsi Popkowic, świadek); Pan Woronicz (Wielmożny Imć, Stolnik Bracławski, wzm.); Szymon Marszałek (zacnie Sławetny, Wójt Kraśnicki, świadek)",
        "kategoria": "Wyrok o spadek Rymarzów (10 zł) / Kopia Ugody po postrzeleniu w Popkowicach (50 zł)",
        "opis_sprawy": "Dokończenie wyroku Marcina Rymarza przeciw Gertrudzie Rymarzowej Wdowie (ustąpienie 5 zł z 15 zł ze względu na ubóstwo wdowy); wpis kopii ugody z 31 V 1748 r. zawartej w domu wójta Szymona Marszałka w obecności administratora Antoniego Zatorszewskiego (podpis: Antoni Zakrzewski), mocą której Szczepan Bąk i jego postrzelona żona Zofia ze wsi Popkowic kwitują czeladnika Jana Woytowicza za 50 zł odszkodowania (oprócz zapłaty cyrulikowi).",
        "transkrypcja": """126v.
mógł tego Testamentu denegować albo wymówić w oczy Nieboszczykowi Stryowi swemu aby był nie czynił A ponieważ żadnego dokumentu też Gertruda Rymarzowa nie pokazała na te Złotych 90 y na pobudynki ani Urzędney albo choć y ręczney kwitacyi od Sebastyana Rymarza Oyca Marcina Rymarza iako dokumentalnie ten dług zapłacił. Więc Sąd stosując się do komplanacyi sąsiedzkiey na którey czterech zasiadało nakazuie Sądem swym aby Marcin Rymarz według teyże uwagi sąsiedzkiey odebrał kwaterę pola na piętnaście zaś Złotych Sąd takową decyzyją daie widząc podupadłą Gertrudę Rymarzową ażeby Marcin Rymarz z tych piętnastu Złotych ustąpił Złotych pięć a o dziesięć Złotych aby się upominał temu który będzie trzymał y zasiewał tę ćwierć którą przedała Gertruda Rymarzowa.
Sub Eodem Actu.
Kopia Ugody.
Niżey na podpisie wyrażeni znamy skryptem naszym że będąc Żona moia na Jarmarku w Dzień Świętego Serwacego Dnia 13 Maia w Roku Teraźnieyszym którą niechcący ani nie umyślnie postrzelił Jan Woytowicz Czeladnik Szewski z Garwolina [z Bełżyc!] kunsztu szewskiego. A że zaś z łaski Pana Boga widzę że zdrowa przychodzi y wygoiona będzie. Zaczyn za ten postrzał Żony moiey y cierpliwość y o mieszkanie w domu moim przy prezencyi IM Pana Antoniego Zakrzewskiego Administratora Wsi Popkowic z Woli Pryncypałowego Wielmożnego IMci Pana Woronicza Stolnika Bracławskiego deputowanego, zeznałem na ugodę za które pretensye wyżey wyrażone wziąłem z Żoną moią Złotych Pięćdziesiąt z których odebrania do rąk moich kwituiemy y iako pisać nieumiejętni kładziemy Znaki krzyża Świętego że my się nie powinni o nic więcey upominać ani nikt gdyż się iuż nam stało zadosyć. To zaś wyżey wyrażone summę wzięliśmy krom Cerulika którego pomieniony Jan Woytowicz zagodził. Działo się w Domu Zacnie Sławetnego Szymona Marszałka Wóyta Kraśnickiego przy prezencyi Jego Samego y przy Sławetnych Panach Burmistrzach Dnia Ostatniego Maia 1748 Roku Szczepan Bąk + Zofia Bąkowa + Będący praesens na te wszystkie punkta własną ręką podpisuję się Antoni Zakrzewski.""",
        "kwoty_podatki": "15 zł -> 10 zł (Rymarz); 50 zł (odszkodowanie dla Sz. Bąka)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "254",
        "pagina": "127",
        "data_rok": "1748 (12 VI)",
        "osoby_i_podmioty": "Łucya Młynarka Grzebienna (Uczciwa, instygatorka); Augustyn Piasecki [Augustyn Piotrowczyk] (Uczciwy, świadek); Mordka Abramowicz [Żyd Mordek] (wzm.); Maciej Latoszowicz (uczestnik bójki); Wojciech Pełka (uczestnik bójki); Maciej Kawka (obwiniony); Wojciech Buś (Uczciwy, instygator); Katarzyna Tokarzowa Wdowa (Uczciwa, świadek); Ewa Busiowa (żona Wojciecha Busia, wzm.); Ćwiekówny (wzm.); Pawlicka (wzm.)",
        "kategoria": "Inkwizycja Ł. Młynarki (bójka u Mordka) / Inkwizycja W. Busia (kłótnia praczek nad rzeką)",
        "opis_sprawy": "Inkwizycja na instancję Uczciwej Łucyi Młynarki Grzebiennej: świadek Augustyn Piasecki zeznaje o bójce u Żyda Mordka między Maciejem Latoszowiczem a Wojciechem Pełką oraz o pochwyceniu go za włosy i uderzeniu o ziemię przez Macieja Kawkę; początek inkwizycji na instancję Wojciecha Busia: świadek Katarzyna Tokarzowa Wdowa zeznaje o kłótni praczek nad rzeką między żoną Busia, Ćwiekównami i Pawlicką.",
        "transkrypcja": """127.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Dominicam Trinitatis Proxima Anno Dni 1748.
Na Instancyją Ucciwey Łucyi Młynarki Grzebienney wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Ucciwy Augustyn Piasecki zeznał Sub Juramento pectorali Szedłem z gospody y poszedłem do Żyda Mordka y przyszedłszy zastałem wodzących się za czupryny Macieia Latoszowicza z Woyciechem Pełką y uchwyciwszy Macieia Latoszowicza za ramiona rzekłem do nich idź ty kpie do złego y ty do drugiego w tymże razie uchwycił mnie Maciey Kawka z tyłu za włosy y uderzył mnie o ziemię y na ziemi uderzył mnie nogą y rzekł mi ty kurwosyn ia się podniósłszy z ziemi poszedłem do Izby więcey nie widziałem co się działo.
Sub Eodem Actu.
Na Instancyją Ucciwego Woyciecha Busia wysłuchana Inkwizycyja
1mus Testis Ucciwa Katarzyna Tokarzowa Wdowa zeznała iam prała Chusty potym przyszła Busiowa pytała mnie gdzie myć iam odpowiedziała że my się, potym prosiłam iey aby poszła na drugi koniec ławy y poszła potym uprała Busiowa na inney ławie natarła potym przyszły Ćwiekówny y rzekły abym im uciekła z tey ławy, Busiowa rzekła że nie uciekaycie pako ia sobie niedopiorę, na te słowa rzekła Pawlicka skąd żeś przyjechała Imość a Ona odpowiedziała żem przyszła do swey pracy y rzekła Busiowey iakieś mi froncymerka, Busiowa iey odpowiedziała co ia tobie za bestyjo za froncymerka y powtórnie mówiła bestyjo a Ona odpowiedziała francymerko, potym rzekła Busiowa że wasz las wasza woda wasze Miasto, poiechał do lasa Busik iednego dnia to wziął a drugi mu uciekł, Busiowa mówiła że my własności nigdy nie mamy tylko wszystko wasze a Ona rzekła że nasze, potym rzekła Busiowa położyć sobie było na choicy chleb to by był cię nie ścinał, to sobie było położyć na członku niskim chleb tobie, potym rzekła Busiowa winna mi twoia Matka za garnki y obiecała mi Miodu dać, a Pawlicka odpowiedziała że wykupię dla ciebie Miód potym lepiey poprawiła siostrzy Ewy masz ty bartników co ci miód podbierą, potym rzekła Busiowa...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "255",
        "pagina": "127v",
        "data_rok": "1748 (12–17 VI)",
        "osoby_i_podmioty": "Ewa Busiowa (żona Wojciecha, wzm.); Agnieszka Bogucina (świadek); Adamowa Tokarzowa (praczka, wzm.); Ćwiekówny (wzm.); Anna Ćwiekowa (Uczciwa, aktorka); Wojciech Buś (Uczciwy, pozwany z małżonką); Mosiek Abramowicz (Niewierny, protestant); Wulw Moskowicz (syn Mośka, protestant); Wulw Ickowicz (Niewierny, Bakałarz, były zięć Mośka, obwiniony); Rabin Kraśnicki (wzm.); Duchowni Kraśniccy (wzm.)",
        "kategoria": "Dokończenie inkwizycji W. Busia / Dylacja Ćwiekowej / Protestacja Mośka Abramowicza przeciw bakałarzowi Wulwowi Ickowiczowi",
        "opis_sprawy": "Dokończenie zeznań świadków w sprawie W. Busia (zeznanie Agnieszki Boguciny); dylacja w sprawie Anny Ćwiekowej przeciw Wojciechowi Busiowi o poswar żony pozwanego; początek protestacji Mośka Abramowicza i jego syna Wulwa Moskowicza przeciw byłemu zięciowi bakałarzowi Wulwowi Ickowiczowi (rozwiedzionemu z córką Mośka), który po pożarze miasta i skwitowaniu za 50 zł sfałszował kartę w Józefowie na pusty plac.",
        "transkrypcja": """127v.
do Ewy żeś mi wybrała Cebulę z ogrodu, na to iey odpowiedziała albo ia tak chodzę po Ogrodach iak ty potym złotały rożne słowa alem tego nie uważała y to pamiętam żebyś się była włożyła gdyby nie był niepożytek koślawa.
Drugi Świadek Agnieszka Bogucina zeznała że przyszły Ćwiekówny do Ławy a my prały na rzece ławie z Adamową Tokarzową y rzekły Ćwiekówny do nas abyśmy uciekły z tey ławy iam zabrawszy swoie chusty y poszła przed Szulcińskiego tegom nie słyszała iako się wadziły Ćwiekówny z Busiową.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwą Anną Ćwiekową Aktorką A Pozwanym Ucciwym Woyciechem Busiem ratione poswaru Małżonki pozwanego w tey sprawie daie Sąd dylacyją do Piątku przyszłego aby Strony stawały do sprawy pozwany ma stanąć bez pozwu na Termin wyżey wyrażony.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda intra Octavam Corporis Christi Proxima Anno Dni 1748.
Przed tymże Urzędem personaliter stanąwszy Niewierny Mosiek Abramowicz y z Wulwem Moskowiczem Synem swoim Solennie z Wielkim żalem protestowali się przeciw Niewiernemu Wulwowi Ickowiczowi Bakałarzowi który był wziął poślubioną Córkę pomienionego Mośka Abramowicza z którą miał iednę Córkę potym się w kilkanaście lat rozwiódł y po rozwodzie pokorzała w kilka lat, potym po pogorzeniu Córki moiey pozwał mnie do Rabina Kraśnickiego o fanty y stanął Dekret Duchownych Kraśnickich abym przysiągł com zaraz Jurament wykonał iako wszystko pogorzało po przysiędze nakazali mi Dekretem abym dał kartę pomienionemu Wulwowi Ickowiczowi na Złotych 50 ieżeli mnie Pan Bóg wspomoże na tę Córkę którą ma z Córką moią iak ią będzie za Mąż wydawał. Na które Złotych 50 Dekret otrzymawszy zaraz mnie kwitował ze wszystkich pretensyi. A teraz Kartę zmyśliwszy sobie na którey mu się Żydzi w Józefowie podpisali którą prezentował przed Rabinem Kraśnickim którey Karty iako miał na plac pusty w Kraśniku ode mnie a iam mu żadney karty nie dawał na którym to Placu Domostwo pod czas Moskwy pogorzało. Ja iak...""",
        "kwoty_podatki": "50 zł (dekret Duchownych Kraśnickich)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "256",
        "pagina": "128",
        "data_rok": "1748 (17–22 VI)",
        "osoby_i_podmioty": "Mosiek Abramowicz (Niewierny, protestant); Wulw Ickowicz (Niewierny, Bakałarz, obwiniony); Rabin i Duchowni Kraśniccy (wzm.); Maciej Fruga (Uczciwy, protestant); Jan Szubartowski (Sławetny, obwiniony); Michał Grymuza (Sławetny, świadek); Maciej Bryczek (Uczciwy, świadek); Młynarczyk (czeladnik J. Szubartowskiego, obwiniony); Franciszek Potokowicz (Sławetny, aktor); Piotr Potokowicz (Sławetny, pozwany)",
        "kategoria": "Dokończenie protestacji Mośka Abramowicza / Protestacja M. Frugi przeciw J. Szubartowskiemu / Spór F. i P. Potokowiczów",
        "opis_sprawy": "Dokończenie protestacji Mośka Abramowicza przeciw Wulwowi Ickowiczowi o blokowanie budowy na placu kupionym po pożarze; protestacja Macieja Frugi przeciw Sławetnemu Janowi Szubartowskiemu o groźby pobicia (przy M. Grymuzie i M. Bryczku) oraz o policzek dany córce protestanta na gospodzie przez czeladnika Młynarczyka; początek sprawy Franciszka Potokowicza przeciw Piotrowi Potokowiczowi o 16 zł na klinie Kossykowskim.",
        "transkrypcja": """128.
swóy Plac własny kupnym sposobem nabyty nadto złożył drzewa y iuż wszystko drzewo oprawiwszy tylko co zakładać Rabin z Duchowności zegnali mi Maystra z Czeladzią na których wydałem kilka dziesiąt Złotych y niedopuszczaią mi się budować niemaiąc do mnie żadney pretensyi Oco iterum atque iterum protestował się.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabbathi in Vigilia Sancti Joannis Baptistae Proxima Anno Dni 1748.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Maciey Fruga Solennie z Wielkim żalem protestował się przeciw Sławetnemu Janowi Szubartowskiemu oto iż tenże Protestant po pierwszemu zbiciu y wniwecz obróceniu co go był pomieniony Jan Szubartowski zbił teraz tedy powtórnie Onże Protestantowi odgraża iako mówił przed Sławetnym Michałem Grymuzą y przed Ucciwym Maciejem Bryczkiem że mu dam raz to mu iuż więcey nie będzie potrzeba. Item powtórnie Protestant przeciw temuż Janowi Szubartowskiemu protestował iż będący przy tym praesens kiedy iego Młynarczyk dał policzek publicznie na gospodzie przy Wielu Ludziach Córce protestanta co to widząc a nie skarał oto swego Czeladnika o który policzek Córce swey mówił Protestant z Janem Szubartowskim Onże mu odpowiedział abyś nie patrzył mego Czeladnika ale mnie samego. Oco Protestant iterum atque iterum protestuie się.
Sub Eodem Actu.
W sprawie y Akcyi między Sławetnym Franciszkiem Potokowiczem Aktorem sprawy A Pozwanym Sławetnym Piotrem Potokowiczem oto ratione Złotych szesnastu które dał Aktor Pozwanemu na Klin Kossykowski któren klin w tych szesnastu miał bydz w zastawie do oddania pieniędzy iako samo Pozwany przed Sądem zeznał że w zastawie był. A że zaś samo Aktor nie chce tego ale iuż to wszystko rachuje co zebrał na tymże klinie y w tychże Złotych szesnastu przyjmie. Co Sąd obrachowawszy wiele wydał Aktor na sprzątanie kossiarzowi żniwiarce y grabarkom także y od zsuszania siana, z którego zbioru było żyto omłóciwszy ćwierć pszenice y owsa półczwarty ćwierci a Aktor iuż za korzec przyjmie, za ćwierć pszenice Zło: 2 a za korzec owsa Zło: ... ten zbiór wydał Zło: 5 y groszy 19 szeląg ieden. Aktor zaś wziął za ten zbiór iako to za ćwierć pszenice Zło: 2 y korzec owsa Zło: trzy. Za siano zaś co wziął Aktor rachuje sobie Pozwany Złotych siedm. Co by czyniło za ten zbiór y z sianem Złotych dwanaście. Sąd między Stronami sprawy wyrozumiawszy...""",
        "kwoty_podatki": "kilkadziesiąt zł (budowa Mośka); 16 zł (klin Kossykowski); 5 zł 19 gr 1 szel. / 12 zł",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "257",
        "pagina": "128v",
        "data_rok": "1748 (22–28 VI)",
        "osoby_i_podmioty": "Franciszek Potokowicz (Sławetny, aktor); Piotr Potokowicz (Sławetny, pozwany); Wojciech Buś (Uczciwy, protestant); Jan Ćwiek (Uczciwy, obwiniony z małżonką); Wojciech Stachowicz (Uczciwy, obdukowany/obwiniony); Jan Przecławski (Uczciwy, obwiniony/protestant); Grzegorz Potokowicz (świadek, wzm.)",
        "kategoria": "Wyrok F. i P. Potokowiczów (10 zł 22 gr) / Protestacja W. Busia / Wzajemne skargi W. Stachowicza i J. Przecławskiego",
        "opis_sprawy": "Dokończenie wyroku Franciszka Potokowicza przeciw Piotrowi Potokowiczowi (nakaz zwrotu 10 zł 22 gr i 2 grzywien); protestacja Wojciecha Busia przeciw Janowi Ćwiekowi i żonie o nękanie pozwami i niestawanie; obdukcja Wojciecha Stachowicza uderzonego w policzek do krwi przez Jana Przecławskiego oraz kontrprotestacja Jana Przecławskiego o zniewagę przy robocie z Grzegorzem Potokowiczem.",
        "transkrypcja": """128v.
uważając że był powinien samo na siebie tę niwkę y ze wszystkim pożytkiem iako przyznał Pozwany że wziął Zło: 16 do oddania ale syno Aktor krzywdy swoiey dobrowolnie ustępuje Sąd się stosuiąc do Strony Aktorowey tedy nakazuie Pozwanemu ażeby oddał Aktorowi Złotych 10 y gro: 22 a za siano lubo Pozwany rachuie Złotych siedm ale Sąd niewytrąca z tych Zło: 16 tylko Zło: 5 za zawód zaś Aktora tego Pozwany nie opowiedział ani słowa nie dotrzymał że wolał kogo innego w trawę wpuścić y wypasć za który zawód ma dać Pozwany Aktorowi grzywien dwie y Sądowi za nieposłuszeństwo że za pozwami nie stawał aż za trzecim pozwem ledwo stanął więc ma dać grzywien dwie po przeczytanym Dekrecie ma iść na więzienie póki Aktorowi nie odda Zło: 10 y groszy 22 także y grzywien tak Stronie iako iest y Sądowi. A że zaś na tey niwce zasiał Aktor do którego zasiewu nie ma się interessować Pozwany, Aktor zaś powinien będzie dać Czynsz Dworski.
Sub Eodem Actu.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Woyciech Buś Solennie z Wielkim żalem protestował się przeciw Ucciwemu Janowi Ćwiece y Małżonce iego iż pomieniony Jan Ćwiek y z Małżonką maiąc Prawo w tuteyszym Sądzie do którego Prawa byli Aktorami do którego Sądu pozywali Protestanta a na ten czas iako Pozwanego któren za każdym Pozwem stawał a Aktorowie nie stawali nie mogąc się doczekać Pozwany żadnego rozsądku przez niestawanie do Prawa będący Aktorami. Zaczyn tenże Pozwany uczynił się Aktorem y dał Pozew tymże Ćwiekom Małżonkom za którym pozwem nie stanęli Oco Protestant iterum atque iterum protestuie się.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Joannis Baptistae Anno 1748.
Obductio Ucciwego Woyciecha Stachowicza który pokazał takowe razy ze znosa krew cedził od uderzenia w policzek, w lewy drap zadał od którego drapu krew ciekła przez kark którą krew prezentował, któremu pokrwawieniu y pobiciu daie winę Obduktant Ucciwemu Janowi Przecławskiemu na co świadectwo ma.
Sub Eodem Actu.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Jan Przecławski Solennie z Wielkim żalem protestował się przeciw Ucciwemu Woyciechowi Stachowiczowi który Protestantowi mówił ty chłystku błaznie skurwysynu wlazłeś do cudzey pracy szelmo kanałko huńcwocie dawnoś ty przyszedł bez..., bralia byli y ogy... wreszcie powiedział szalwi... że na sumieniu... z Grzegorzem Potokowiczem za temi słowami wymówiwszy uchwycił mnie za...""",
        "kwoty_podatki": "10 zł 22 gr + 5 zł + 2 + 2 grzywny (Potokowicz)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "258",
        "pagina": "129",
        "data_rok": "1748 (28 VI – 1 VII)",
        "osoby_i_podmioty": "Jankiel Abramowicz (Niewierny, obdukowany/aktor); Jan Wiatrek (Uczciwy, obwiniony/instygator); Dziewczyna służebna Pana Dąbrowskiego (obdukowana); Pan Dąbrowski (protestant); Franciszek Barankowicz (Uczciwy, obwiniony); Agnieszka Insłowińska Wdowa (Uczciwa, obdukowana); Grzegorz Pilaszkiewicz (Sławetny, obwiniony); Tomasz Rachoń (Uczciwy, świadek); Jazdzykowa Wdowa (Uczciwa, świadek)",
        "kategoria": "Obdukcje (J. Abramowicz, służąca P. Dąbrowskiego, A. Insłowińska) / Inkwizycja J. Wiatrka",
        "opis_sprawy": "Obdukcja Niewiernego Jankiela Abramowicza pobitego przez Jana Wiatrka i dylacja w sprawie; obdukcja dziewczyny służebnej Pana Dąbrowskiego pobitej przez Franciszka Barankowicza za płotem przy praniu chust; obdukcja Agnieszki Insłowińskiej Wdowy pobitej kijem w swoim domu przez Sławetnego Grzegorza Pilaszkiewicza; inkwizycja na instancję Jana Wiatrka (zeznania Tomasza Rachonia i Jazdzykowej Wdowy o bójce Wiatrka z Żydem prowadzącym konia).",
        "transkrypcja": """129.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta in Vigilia Sanctorum Petri et Pauli Apostolorum Proxima Anno Dni 1748.
Obductio Niewiernego Jankiela Abramowicza który pokazał dwa sine razy na ręce lewey siniaki niewielkie na łopatce któremu zadaniu tych razów daie winę Janowi Wiatrkowie.
Sub Eodem Actu.
O które pobicie pomieniony Jankiel przypozwał pomienionego Jana Wiatrka z których Sąd wyrozumiawszy rożne mowy a ponieważ Strony zabieraią się na świadectwo Zaczyn Sąd daie dylacyją do poniedziałku przyszłego z któremi maią Strony stawać po obydwu Stronach Strona ma stanąć bez pozwu.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta in Vigilia Sanctorum Petri et Pauli Apostolorum Proxima Anno 1748.
Obductio dziewczyny służebney Pana Dąbrowskiego która pokazała na rękach siniaków trzy y na plecach siniaków dwa któremu pobiciu daie winę Ucciwemu Franciszkowi Barankowiczowi który dziewczynę według iey powieści bił co się mu podobało bez uczynienia żadney szkody tylko co wlazła za płot chust prać o co się Pan Dąbrowski protestował że go postponował słowy y na dziewczynę wołał ty szelmo kanaliio.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda in Vigilia Visitationis Beatissimae Mariae Virginis Proxima Anno Dni 1748.
Obductio Ucciwey Agnieszki Insłowińskiey Wdowy która pokazała rękę sinią y krwią zaszłą między łokciem y ramieniem dużo napuchłą któremu uderzeniu raz kijem daie winę Sławetnemu Grzegorzowi Pilaszkiewiczowi to zaś uderzenie Obduktantka w Domu swoim.
Sub Eodem Actu.
Na Instancyją Ucciwego Jana Wiatrka wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Ucciwy Tomasz Rachoń tacto pectore zeznał żem widział że z Miasta Żyd prowadził za sobą konia y przyszedłszy do płotu Wiatrkowego począł Żyd płot odgradzać y przyszedł Wiatrek do Żyda y mówił mu na co Żydzie płot odgradzasz a Żyd się nie mam gdzie podzieć kiedym się tu zatłukł, ale tu drogi tędy nie masz y między sobą przemawiali się potym Wiatrek pochwyciwszy gałęzi y uderzył Żyda trzy razy alem tego nie widział aby go szarpał y potym uderzeniu Żyd klął y wołał ty psie.
2dus Testis Ucciwa Jazdzykowa Wdowa zeznała żem słyszała co mówił Żyd biy że mnie Wiatrek go też uderzył trzy razy alem tego nie widziała aby go szarpał tom słyszała co Żyd wołał ty rozboyniku złodzieiu a On mu odpowiedział nie rędy droga nie masz tu sprawy.""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "259",
        "pagina": "129v",
        "data_rok": "1748 (1–5 VII)",
        "osoby_i_podmioty": "Marcin Rymarczyk [Marcin Rymarz] (kwitujący); Gertruda Rymarzowa Wdowa (Uczciwa, skwitowana); Antoni Okoń (Uczciwy, manifestant); Grzegorz Pilaszkiewicz (Sławetny, obwiniony); Cechmistrzowie (wzm.); Jan Garczyński (Uczciwy, zbywca/nabywca); Gertruda Garczyńska (żona Jana, zbywczyni/nabywczyni); Jędrzej Joś (Uczciwy, nabywca); Ewa Josiowa (żona Jędrzeja, nabywczyni); Tomasz Nowaczek (sąsiad, wzm.); Wawrzyniec Joś (sąsiad, wzm.); Augustyn Piasecki (Uczciwy, zbywca); Maryanna Piasecka (żona Augustyna, zbywczyni); Antoni Latoszowicz (Uczciwy, świadek); Wawrzyniec Posoniak (gospodarz, wzm.)",
        "kategoria": "Kwitacja Rymarzów (10 zł) / Manifestacja cechowa A. Okonia / Intromisje (50 zł i 70 zł) / Inkwizycja G. Pilaszkiewicza",
        "opis_sprawy": "Kwitacja Marcina Rymarczyka dla Gertrudy Rymarzowej Wdowy z 10 zł (podpis krzyżem '+'); manifestacja Antoniego Okonia przeciw Grzegorzowi Pilaszkiewiczowi i Cechmistrzom o niesprawiedliwy wyrok w cechu bez wysłuchania jego świadków; intromisje: Jędrzeja i Ewy Josiów do ćwierci Josiowskiej kupionej od Jana i Gertrudy Garczyńskich za 50 zł oraz Jana i Gertrudy Garczyńskich do ćwierci Bartoszkowskiej kupionej od Augustyna i Maryanny Piaseckich za 70 zł; początek inkwizycji G. Pilaszkiewicza (zeznanie Antoniego Latoszowicza o kłótni u Wawrzyńca Posoniaka o ogród Ćwiklińskiego).",
        "transkrypcja": """129v.
Sub Eodem Actu.
Niżey na podpisie wyrażony zeznaję tym skryptem moim żem odebrał od Ucciwey Gertrudy Rymarzowey Wdowy według Dekretu Złotych dziesięć z których odebrania kwituię y na to iako pisać nieumiejący kładę Znak krzyża Świętego Marcin Rymarczyk +.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Festum Visitationis Beatissimae Mariae Virginis Proxima Anno Dni 1748.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Antoni Okoń Solennie z Wielkim żalem Manifestował się iż maiąc sprawę z Sławetnym Grzegorzem Pilaszkiewiczem w Cechu Panowie Cechmistrzowie wysłuchali świadectwo z Strony Grzegorza Pilaszkiewicza tylko na gołe słowo co zeznali bez Juramentu y zaraz mnie osądzili Dekretem surowym nie wysłuchawszy moiego świadectwa od którego Dekretu musiałem appellować kiedy mnie bez moich świadków sądzili oco iterum atque iterum Manifestant manifestuie się.
Sub Eodem Actu.
Intromissya do Ćwierci Pola Josiowskiey którą przedał Ucciwy Jan Garczyński y Gertruda Małżonkowie Ucciwemu Jędrzeiowi Josiowi y Ewie Małżonce iego za summę Zło: pięćdziesiąt z iedney strony Tomasza Nowaczka z drugiey strony Wawrzyńca Josia leżąca.
Sub Eodem Actu.
Intromissya do Ćwierci Bartoszkowskiey którą przedali Ucciwy Augustyn Piasecki y Maryanna Małżonka iego Ucciwemu Janowi Garczyńskiemu y Gertrudzie Małżonce iego za summę Zło: Siedmdziesiąt między miedzami z iedney Bartoszkowskiey ćwierci z drugiey strony Smokowskiey leżąca.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Visitationis Beatissimae Mariae Virginis Proxima Anno Dni 1748.
Na Instancyją Sław: Grzegorza Pilaszkiewicza wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Ucciwy Antoni Latoszowicz zeznał żeś my się na gospodzie zabawiali u Wawrzyńca Posoniaka potym przyszedł do nas Antoni Okoń y siadł sobie tamże zabawiając się przyszedł Grzegorz Pilaszkiewicz z Żoną swoią potym poszła Grzegorzowa ku piecowi a Antoni Okoń za nią y zmówili się strony Ogroda Ćwiklińskiego y pytał się iey Antoni Okoń żeś ty Ćwiklanka także...""",
        "kwoty_podatki": "10 zł (kwitacja Rymarzów); 50 zł (ćwierć Josiowska); 70 zł (ćwierć Bartoszkowska)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "260",
        "pagina": "130",
        "data_rok": "1748 (5 VII)",
        "osoby_i_podmioty": "Antoni Latoszowicz (świadek); Grzegorz Pilaszkiewicz (Sławetny, aktor/obwiniony z żoną); Antoni Okoń (Uczciwy, pozwany/obwiniony); Wawrzyniec Posoniak (Uczciwy, świadek); Pani Błażejowska (Szlachetna Imć, aktorka); Helena Strzałkowska (Panna, pozwana); Maryanna Strzałkowska (Panna, siostra Heleny, pozwana); Strzałkowscy (nieboszczyki rodzice, wzm.)",
        "kategoria": "Dokończenie inkwizycji G. Pilaszkiewicza / Sprawa Pani Błażejowskiej z pannami Strzałkowskimi / Wyrok Pilaszkiewicz vs Okoń",
        "opis_sprawy": "Dokończenie inkwizycji (zeznania Antoniego Latoszowicza i Wawrzyńca Posoniaka o bójce Grzegorza Pilaszkiewicza z Antonim Okoniem, podczas której żona Grzegorzowa biła męża kijem i dała mu dwa razy w gębę); wyrok Szlachetnej Pani Błażejowskiej przeciw pannom Helenie i Maryannie Strzałkowskim o 6 talarów bitych po rodzicach Strzałkowskich (odmowa przysięgi przez aktorkę i zapowiedź odwołania do Trybunału); początek wyroku G. Pilaszkiewicz vs A. Okoń.",
        "transkrypcja": """130.
ia z Ćwiklanki wyszedł kiedyśm ia wyszedł z Ćwiklanki tak iak y ty to mi się tak połowa Ogroda należy iako y tobie usłyszawszy Grzegorz Pilaszkiewicz wyszedł z za stołu y poszedł do nich y rzekł do swoiey Żony idź do Chałupy potym rzekł do Antoniego Okonia co masz za pretensyją na gospodzie do mnie skoro Ogród masz Urząd to się należy upominać przypozwawszy mnie potym się poczęli przemawiać y rzekł pierwey Grzegorz Antoniemu ty kpie On mu odpowiedział ty sam kpie, rzekł potym Grzegorz ty psie po trzy razy a Antoni za każdym razem odpowiadał ty sam psie, potym się pochwycili za łby skoczyli do siebie ale my także skoczyli do nich y niedaliśmy im bić skoczyła z tyłu Żona Grzegorzowa y uderzyła Męża swego kijem przez plecy raz y za stołem dwa razy w gębę mu dała potym wziąwszy się poszła Grzegorzowa y z Bratem.
2dus Testis Ucciwy Wawrzyniec Posoniak Similia recognovit.
Sub Eodem Actu.
W sprawie y Akcyi między Szlachetną Imcią Panią Błażejowską Aktorką sprawy A Pozwanemi Heleną y Maryanną Strzałkowskiemi Siostrami ratione pożyczanych Sześciu talarów bitych które pożyczyła Nieboszczykom Strzałkowskim Małżonkom na które pieniądze wzięła od Nieboszczki Złotych 14 które przyznaie Aktorka na ten zaś pomieniony dług żadnego od Nieboszczyków Strzałkowskich nie ma skryptu ani ręcznego ani aktowego przez tak wiele lat, a że zaś pomienione Strzałkowczanki bronią się tym że my tego mało wiemy byty na ten czas nie wiedziałyśmy o tym długu aż po śmierci naszego Oyca dowiedziałyśmy się od Matki naszey że się prosiła y deklarowała płacić ale niewiemy iaką Summę Sąd między Stronami przesłuchawszy nakazuie Panney Błażejowskiey aby przysięgła iako prawdziwie y sprawiedliwie pożyczyła wyżey wyrażoną Summę y nic więcey nie wzięła tylko Zło: 14 iak przed tym tak y potym po wykonaney przysiędze nastąpi ostateczna Decyzyja po przeczytanym Dekrecie Pozwane Strony kontentowały się y gotowe były do słuchania przysięgi. Sub Eodem Actu Pani zaś Błażejowska na ten Dekret tak odpowiedziała że ia tu przysięgać nie będę ale póydź ze mną do Trybunału. Oco się Strzałkowczanki manifestowały się że Pani Błażejowska przysięgać niechciała.
Actum Crasnicii eadem Die.
W sprawie y Akcyi między Sławetnym Grzegorzem Pilaszkiewiczem Aktorem A Pozwanym Ucciwym Antonim Okoniem oto ratione przenawiania się na gospodzie strony Ogroda z Małżonką Aktora z czego się chatał stanął y konfuzya wielka Aktorowi że wziął kijem po plecach y policzkowany A lubo się w Inkwizycyi pokazało że pierwey rzekł Aktor Pozwanemu ty kpie to się iednak nie należało mu na zad odmawiać ty sam taki y innych słów wymawiać że sameś taki ale powinien był Pozwany iako Starszemu ustąpić tylko się oświadczyć y ustąpić iakkolwiek...""",
        "kwoty_podatki": "6 talarów bitych - 14 zł (Błażejowska vs Strzałkowskie)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "261",
        "pagina": "130v",
        "data_rok": "1748 (5–10 VII)",
        "osoby_i_podmioty": "Grzegorz Pilaszkiewicz (Sławetny, aktor); Antoni Okoń (Uczciwy, pozwany); Matyasz (parobek Sz. Szankiewicza, obwiniony); Szymon Szankiewicz (Sławetny, gospodarz parobka, wzm.); Katarzyna (dziewka służebna, obwiniona); Ayzyk Jaskowicz [Icko Jaskowicz] (Niewierny, obywatel kraśnicki, protestujący); Wulw Moskowicz (Niewierny, obywatel kraśnicki, protestujący); Chaia Jaskowa Wdowa (Niewierna, matka, wzm.); Łucya Młynarka (Uczciwa, aktorka); Łukasz Pełka (syn Łucyi, wzm.); Wojciech Pełka (syn Łucyi, obwiniony); Maciej Latoszowicz (pozwany); Wojciech Ćwiek (pozwany); Matyasz Kawka (pozwany)",
        "kategoria": "Aprobata dekretu cechowego / Wyrok obyczajowy (chłosta rózgami) / Areszt domu Chaji Jaskowej / Bójka u Mortka",
        "opis_sprawy": "Dokończenie wyroku G. Pilaszkiewicza przeciw A. Okoniowi (aprobata dekretu cechowego); wyrok obyczajowy przeciw parobkowi Sz. Szankiewicza Matyaszowi i służącej Katarzynie za 4-letnie grzeszne pożycie (kara chłosty po 100 rózg); areszt majątkowy Icka Jaskowicza i Wulwa Moskowicza przeciw zapisowi domu w Kraśniku przez matkę Chaię Jaskową Wdowę najmłodszemu synowi (odesłanie do Sądów Komisarskich); początek wyroku w sprawie Łucyi Młynarki (za synami Łukaszem i Wojciechem Pełkami) przeciw Maciejowi Latoszowiczowi, Wojciechowi Ćwiekowi i Matyaszowi Kawce o bójkę w święta.",
        "transkrypcja": """130v.
Sąd między Stronami sprawy wyrozumiawszy tudzież Inkwizycyje przesłuchawszy y Dekret cechowy przeczytawszy któren we wszystkich punktach Sąd approbuiemy.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Die Sabbathi post Festum Visitationis Beatissimae Mariae Virginis Proxima Anno 1748.
W sprawie występney przeciw przykazaniu Boskiemu którą popełnili Matyasz Parobek Sławetnego Szymona Szankiewicza z Katarzyną Dziewką służebną że zapomniawszy boiaźni Bożey grzech z sobą płodzili kto wie iako dawno służący z sobą w kupie przez lat cztery, iako tego złego uczynku dobry iest znak kiedy przynoszą parobkiem obciążyła Sąd tedy zabiegając takowym niecnotliwym występkom ażeby przezorny kwiat takowych występków czynić Sąd naznacza ażeby byli oboie rózgami karani ażeby we dwoie wzięli po sto rózg.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sanctae Margarithae V. M. Proxima Anno 1748.
Przed tymże Urzędem personaliter stanąwszy Niewierni Icko Jaskowicz y Wulw Moskowicz Obywatele Kraśniccy swoim y sióstr swoich imieniem Aresztowali ażeby żadnego ani zapisu ani Intromissyi nie czynić po niegdy mieli swoiey fary facty w podziale z Domostwa w Kraśniku będącego którego Domostwa Matka ich Niewierna Chaia Jaskowa Wdowa chce synowi najmłodszemu zapisać powiadaiąc że mi syn najmłodszy zapłacił to Domostwo co się powtóre aresztu zarzucili póki się nie rozsądzą o to Domostwo w Sądach Kommissarskich Zamku Zamoyskiego.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwą Łucyją Młynarką Aktorką obstawaiącą przy synach swoich przy Łukaszu y Woyciechu których na gospodzie bito iako Obdukcyja świadczy że byli pobici w którym to Chatałassie byli Maciey Latoszowicz, Woyciech Ćwieka y Matyasz Kawka, która to okazya y chatałas wszczął się znowu a ponieważ pokazało się na Woyciecha Pełkę że On był największym Motorem do bitwy także y na Łukasza brata iego gdyż naypierwey policzkowali, tak wyżey wyrażeni Maciey Latoszowicz y Woyciech Ćwieka z Matyaszem Kawką strony zamiast bronienia to się sami bili Sąd między Stronami wyrozumiawszy Sądem swoim decyduie iż podczas uroczystości Świąt Świątecznych zamiast chwały Pana Boga wielkie chatałasy dziwowisko ludzkie stało się za tę penę nakazuie Woyciechowi Pełce aby dał Sądowi grzywien trzy do Kaplicy Matki Nayświęt...""",
        "kwoty_podatki": "po 100 rózg (kara); 3 grzywny do kaplicy (W. Pełka)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "262",
        "pagina": "131",
        "data_rok": "1748 (10–23 VII)",
        "osoby_i_podmioty": "Wojciech Pełka (pozwany); Maciej Latoszowicz (pozwany); Łukasz Pełka (wzm.); Matyasz Kawka (pozwany); Wojciech Ćwiek (pozwany); Mikołaj Nowak [Mikołaj Nowaczek] (Uczciwy, aktor); Marcin Zdyb (Uczciwy, pozwany); Maciej Łapka (Uczciwy, świadek); Franciszek Panczyk (Sławetny, pozwany); Franciszek Barankowicz (Uczciwy, pozwany); Kazimierz Młynarski (Uczciwy, instancyonujący); Jan Biniaszowicz (Uczciwy, manifestant); Russak (parobek Pawła Bieńka, obwiniony); Paweł Bieniek (Uczciwy, gospodarz Russaka, wzm.)",
        "kategoria": "Wyrok za bójkę u Mortka / Sprawa o rój pszczół / Kondemnata / Manifestacja J. Biniaszowicza",
        "opis_sprawy": "Dokończenie wyroku w sprawie bójki świątecznej (grzywny do kaplicy, stronom i sądowi oraz dni więzienia dla W. Pełki, M. Latoszowicza, M. Kawki i W. Ćwieka); dylacja Mikołaja Nowaka przeciw Marcinowi Zdybiowi o rój pszczół (świadek Maciej Łapka zeznaje 11 VII 1748); kondemnata zaoczna z instancji Kazimierza Młynarskiego na Franciszku Panczyku i Franciszku Barankowiczu (5 grzywien i 3 dni więzienia); początek manifestacji Jana Biniaszowicza przeciw Russakowi parobkowi Pawła Bieńka o ciężkie pobicie.",
        "transkrypcja": """131.
szey grzywnę iednę za nieobserwę Święta więzienia dwa dni siedzieć, Matyaszowi Latoszowiczowi aby dał Sądowi grzywien trzy do kaplice grzywnę iednę Stronie Woyciechowi y Łukaszowi grzywien dwie więzienia dwa dni, Matyasz Kawka ma dać Stronie grzywnę iednę Sądowi grzywnę iednę więzienia dwa dni, Woyciech Ćwieka ma dać Stronie grzywnę iednę Sądowi grzywnę iednę więzienia dzień ieden które to więzienie maią zasieść po przeczytanym dekrecie z którego nie wyidą póki nie uspokoią w grzywnach tak Strony iako y Sąd a po wyjściu z więzienia maią się obólnie przeprosić.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Mikołaiem Nowakiem Aktorem A Pozwanym Ucciwym Marcinem Zdybiem ratione roiu pszczół które na swym polu pozwany nalazł do których pszczół przyznał się Aktor, a że zaś Pozwany ma mieć świadectwo takowe że iakoby miał mówić Aktor do Macieia Łapki te słowa że ieżeli się ty nie weprzesz w te pszczoły to ia się weprę. Zaczyn Sąd daie dylacyją do Piątku przyszłego aby Pozwany świadectwo stawił iako te słowa od Macieia Łapki słyszał tym też Pozwany ma stanąć bez pozwu.
Sub Eodem Actu.
Będący Sławetny Franciszek Panczyk y Ucciwy Franciszek Barankowicz na Instancyją Ucciwego Kazimierza Młynarskiego dwiema Pozwami przypozwani za któremi Pozwami do Sądu nie stanęli. Więc za nieposłuszeństwo są Contumaces in quorum Contumationem decernitur poena aby dali Grzywien pięć per medium parti et Judicio y więzienia po dniu siedzieć.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quinta ante Festum Sanctae Margarithae Virginis et Martyris Proxima Anno Dni 1748.
Na Instancyją Ucciwego Marcina Zdybia wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
Ucciwy Maciey Łapka to zeznał że przede mną nie mówił Mikołay Nowaczek tych słów ieżeli się ty nie weprzesz w te pszczoły to się ia weprę, te zaś słowa przed Urzędem powiedział Marcin Zdyb że słyszał od Macieia Łapki iako są w dylacyi wyżey opisane.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia post Festum Sanctae Mariae Magdalenae Proxima Anno Dni 1748.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Jan Biniaszowicz Solennie z Wielkim żalem Manifestował się przeciw Russakowi Parobkowi Ucciwego Pawła Bieńka który Manifestantowi dał policzek od tegoż uderzenia krew nosem cedził y twarz skrwawił iako się prezentował iako był krwią na twarzy zbroczony tegoż Manifestanta wziąwszy za włosy uderzył o ziemię y głową...""",
        "kwoty_podatki": "grzywny (bójka świąteczna); 5 grzywien (kondemnata)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "263",
        "pagina": "131v",
        "data_rok": "1748 (23–24 VII)",
        "osoby_i_podmioty": "Jan Biniaszowicz (Uczciwy, manifestant/instygator); Russak (parobek Pawła Bieńka, obwiniony); Józef Jazdzyk (Uczciwy, świadek); Jan Tkacz (wzm.); Paweł Bieniek (Uczciwy, wzm.); Mortha Józefowicz (Niewierny, aktor); Jędrzej Rzadkowski (Uczciwy, pozwany); Jakub Rzeźnik (Niewierny, aktor)",
        "kategoria": "Inkwizycja J. Biniaszowicza / Wyrok o narowistą krowę (26 zł) / Początek sprawy J. Rzeźnika",
        "opis_sprawy": "Dokończenie manifestacji i inkwizycja Jana Biniaszowicza (zeznanie Józefa Jazdzyka o wycenie obrusa Jana Tkacza na 2 szóstaki bite / 20 gr / 8 gr przez Pawła Bieńka i pobiciu Tkacza przez parobka); wyrok Mortha Józefowicza przeciw Jędrzejowi Rzadkowskiemu o złą krowę kupioną na jarmarku w dzień św. Kiliana (uciekała od bydła, pastuchy zbiły ją i zasypały solą oczy — nakaz odbioru krowy i zwrotu 26 zł po potrąceniu 8 zł za mleko i zbicie); początek sprawy Jakuba Rzeźnika.",
        "transkrypcja": """131v.
tłukł o ziemię y kolanami w plecy za włosy trzymając za szyję bił po głowie na co Manifestant ma świadectwo Oco iterum atque iterum Manifestant manifestuie się.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta in Vigilia Sancti Jacobi Apostoli Proxima Anno Domini 1748.
Na Instancyją Ucciwego Jana Biniaszowicza wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Ucciwy Józef Jazdzyk zeznał że przyniósł Jan Tkacz moy obrusek y pytałem się go co od niego on powiedział że dwa szóstaki bite iamo dawał za niego szesnaście groszy potym mówił Tkacz że go od dwudziestu groszy nie spuszczę na te słowa odezwał się Parobek Bieńków żeby dać ośm groszy a Tkacz mu rzekł a cóż to tobie Russaku do tego cudze rzeczy szacować potym się odezwał ten parobek co ia tobie za Russak ty psie rusie ia ciebie y za tym słowem dał Tkaczowi w gębę potym się uchwycili obadwa y na ziemię się wywrócili potym wywrócił Tkacza Parobek pod się y bił pięściami na ziemi gdzie mógł od którego pobicia był skrwawiony.
Sub Eodem Actu.
W sprawie y Akcyi między Niewiernym Morthą Józefowiczem Aktorem A Pozwanym Ucciwym Jędrzeiem Rzadkowskim oto ratione krowy którą kupił Aktor u Pozwanego w Jarmark w dzień Świętego Kiliana y iako swe własne pieniądze oddawszy wziął tąż krowę według powieści Aktora że od bydła uciekała którą pastuchy zbili pałkami y dużo ochudzili y zdmieraiąc na pasie oczy solą zasypali z czego krowie oczy ropieniem zawrały Pozwany zaś powiada że ia krowę przedałem zdrową bez żadnego szwanku a do tego wymowy nie było takowey ani wolno było odprowadzić y we dwie Niedzieli iako ią Aktor odprowadził Pozwanemu w niedziel dwie y dwa dni cielę od niey przedawszy. Sąd między Stronami sprawy wyrozumiawszy a ponieważ widząc Aktor że się ta krowa nie chciała bydła trzymać powinien był wprzódy Pozwanemu y z cielęciem odprowadzić tedy Sąd nakazuie Pozwanemu unikaiąc Obrazy Pana Boga ażeby swą krowę nazad wziął, za to zaś że tak długo krowę u siebie Aktor trzymał ma stracić na swych pieniądzach które dał za krowę Złotych ośm wytrąciwszy tedy sobie Pozwany za mleko y zbicie krowy Złotych ośm ma resztę pieniędzy Zło: 26 iako nayprędzey Aktorowi oddać aby sobie Aktor nie rościł do niego pretensyi.
Sub Eodem Actu.
W sprawie y Akcyi między Niewiernym Jakubem Rzeźnikiem Aktorem...""",
        "kwoty_podatki": "26 zł (zwrot za krowę po potrąceniu 8 zł)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "264",
        "pagina": "132",
        "data_rok": "1748 (24 VII – 16 VIII)",
        "osoby_i_podmioty": "Jakub Rzeźnik (Niewierny, aktor); Jan Wiatrek (Uczciwy, pozwany); Mosiek Rzeźnik (Niewierny, aktor); Antoni Kępa (Uczciwy, pozwany z małżonką); Łukaszowa Więcorkowa (wzm.); Józef Żołądź (Szlachetnie Urodzony Pan, Administrator Rzeczycy Księżej, protestant); Wawrzyniec Wróbel (Uczciwy, obwiniony z dwoma synami); Maciej Fruga (Uczciwy, świadek); Łukasz Krzeszowski (Sławetny, Cechmistrz Kunsztu Płócienniczego, protestant); Bracia Cechu Płócienniczego (protestujący); Maciej Bryczek (Uczciwy, obwiniony); Szymon Jerszowski (brat cechowy, wzm.)",
        "kategoria": "Wyrok J. Rzeźnika (32 zł 15 gr) / Sprawa o korale / Zastąpienie drogi administratorowi / Zniewaga Cechu Płócienniczego",
        "opis_sprawy": "Dokończenie wyroku Jakuba Rzeźnika przeciw Janowi Wiatrkowi o pobicie i zaginione 25 tynfów i 2 szóstaki bite (32 zł 15 gr — nakaz przysięgi samo trzeci, 2 grzywny aktorowi, 1 grzywna sądowi i dzień więzienia); dylacja Mośka Rzeźnika przeciw Antoniemu Kępie o korale z Łukaszowej Więcorkowej; protestacja administratora Rzeczycy Księżej Józefa Żołędzia przeciw Wawrzyńcowi Wróblowi i jego dwóm synom o zastąpienie drogi do Kraśnika (przy Macieju Frudze); protestacja cechmistrza płócienniczego Łukasza Krzeszowskiego z braćmi przeciw Maciejowi Bryczkowi o znieważenie Szymona Jerszowskiego i całego cechu.",
        "transkrypcja": """132.
A Pozwanym Ucciwym Janem Wiatrkiem oto ratione pobicia Aktora w którey bitwie zginęło Aktorowi tynfów dwadzieścia pięć y dwa szóstaki bite co uczyni Zło: 32 y groszy 15 Sąd między Stronami sprawy wyrozumiawszy nakazuie Pozwanemu ażeby z dwiema sąsiadami przysiągł w przyszły Poniedziałek iako żadnych pieniędzy na ten czas kiedy bił nie wziął za pobicie zaś Aktora ma dać Aktorowi grzywien dwie Sądowi grzywnę iednę y więzienia dzień aby siedział po wykonanym Juramencie według tego Dekretu Jurament wykonał samo trzeci.
Sub Eodem Actu.
W sprawie y Akcyi między Niewiernym Mośkiem Rzeźnikiem Aktorem A Pozwanym Ucciwym Antonim Kępą oto ratione Nici Koralów zgrabionych które porała Małżonka Aktorowa u Małżonki Pozwanego, która teraz powiada żem ich kupiła u Łukaszowey Więcorkowey która na żniwo poszła na Przedmieście Góry Sąd daie dylacyją do Poniedziałku przyszłego ażeby Pozwany stawił do Sądu pomienioną Łukaszowę y samo pod temi Terminami ażeby bez Pozwu stanął.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ipso Festo Sancti Petri in Vinculis Proxima Anno Dni 1748.
Przed tymże Urzędem personaliter stanąwszy Szlachetnie Urodzony Pan Józef Żołądź Administrator Rzeczyce Księżey Solennie z Wielkim żalem protestował się przeciw Ucciwemu Wawrzyńcowi Wróblowi który protestantowi bez dania Okazyi tak teraz iako y przed tym jadącemu protestantowi do Kraśnika na drodze publiczney pomieniony Wawrzyniec Wróbel z synami swoimi dwiema z kijmi zastąpili y konia powstrzymali za cugle syn starszy, ledwo co kijmi nie stłukli Oco iterum atque iterum Protestant protestuie się na co ma świadka który z nim iechał Ucciwego Macieia Frugę.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Assumptionis Gloriosissimae Mariae Virginis Proxima Anno Domini 1748.
Przed tymże Urzędem personaliter stanąwszy Sławetny Łukasz Krzeszowski Cechmistrz Kunsztu Płócienniczego y z Bracią Cechu swoiego Solennie protestowali się przeciw Ucciwemu Maciejowi Bryczkowi który bez dania okazyi żadney tegoż Cechu Bratu imieniem nazwanego Szymona Jerszowskiego skonfundował mówiąc mu świecie ty kpie boś taki sam y tak dalej Oco iterum atque iterum protestowali się że pomieniony Maciey Bryczek iuż powtórnie daie okazyją iako nazaiutrz po Świętym Jędrzeiu tymże Braci dał napaść y konfundował którym powiedział że was wszystkich kpi posiadam.""",
        "kwoty_podatki": "25 tynfów + 2 szóstaki bite = 32 zł 15 gr; 2 + 1 grzywna",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "265",
        "pagina": "132v",
        "data_rok": "1748 (19–28 VIII)",
        "osoby_i_podmioty": "Wojciech Szantyk (pracowity ze wsi Stróży, protestant); Marcin Chruściel (protestant); Marcin Morel (Uczciwy, obwiniony); Chłop komornik Pana Szankiewicza (obwiniony); Szymon Szankiewicz (Pan, wzm.); Pan Plitański (instygator/aktor); Grzegorz Pilaszkiewicz (Sławetny, Burmistrz, deputowany); Andrzej Sadowski (Pisarz Miejski, deputowany); Tomasz Rachoń (Uczciwy, pozwany i syn jego); Szymon Jerszowski (Uczciwy, aktor); Józef Gęska (Uczciwy, pozwany)",
        "kategoria": "Protestacja chłopów ze Stróży / Wizja siana i czapki (Plitański vs Rachoń) / Spór o stajko na pustanku Kuczyńskim",
        "opis_sprawy": "Protestacja pracowitych Wojciecha Szantyka ze Stróży i Marcina Chruściela przeciw Marcinowi Morelowi i chłopu komornikowi Pana Szankiewicza o pobicie barczem w gospodzie; wizja skradzionego siana na instancję Pana Plitańskiego (burmistrz Grzegorz Pilaszkiewicz i pisarz Andrzej Sadowski); sprawa Pana Plitańskiego przeciw Tomaszowi Rachoniowi o nocną kradzież siana przez syna pozwanego i porzuconą czapkę; początek sprawy Szymona Jerszowskiego przeciw Józefowi Gęsce o stajko pola na pustanku Kuczyńskim.",
        "transkrypcja": """132v.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sancti Bartholomaei Apostoli Proxima Anno 1748.
Przed tymże Urzędem personaliter stanąwszy pracowity Woyciech Szantyk ze Wsi Stróży oraz y z Marcinem Chruścielem protestuią się przeciw Ucciwemu Marcinowi Morelowi protestuie się Woyciech Szantyk że bez dania Okazyi barczem szczękę pod Uchem prawym zbił z którey do krwi stłukł y na prawą rękę ułystkuie od uderzenia tegoż barczem także Marcin Chruściel pokazał raz sini na łopatce lewey mówiąc że mnie dwa razy barczem uderzył Marcin Morel. Ciż protestuią się przeciw Chłopu komornikowi Pana Szankiewicza że tegoż Marcina Chruściela na gospodzie pobił przy którym Chruścielu zdiął się Szantyk przy którym y iemu się dostało y od tegoż komornika y od Marcina Morela.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sancti Augustini Proxima Anno Dni 1748.
Na Instancyją Pana Plitańskiego z Urzędu Wóytowskiego byli deputowani Sławetni Grzegorz Pilaszkiewicz y Andrzej Sadowski na oglądanie siana na sznurach którego siana przyniesiono pod dziesiątki do czego było go dobry postronek.
Sub Eodem Actu.
W sprawie y Akcyi między P. Plitańskim Aktorem sprawy A Pozwanym Ucciwym Tomaszem Rachoniem oto ratione siana którego nabrał syn Pozwanego nocnym sposobem y zaniósł dwa razy pod Oyców jęczmień co postrzegłszy Pocztowi kiedy to siano nosił syn Pozwanego tedyż go Pocztowy kijem uderzył y uciekając Czapka mu z głowy spadła którą Pocztowy wziął y oddał P. Plitańskiemu, P. Plitański zaś tę czapkę oddał dla lica do Wóyta Tomasz Rachoń powiada że to Czapka iest nie moia y nie wiem czyia iest Sąd w tey sprawie daie dylacyją do środy przyszłey aby P. Plitański stawił Sąsiadów bliskich aby mogli uznać czyia ta czapka iest. Pozwany zaś na Termin wyżey wyrażony aby bez pozwu stanął.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ipso Festo Sancti Augustini Episcopi Proxima Anno Dni 1748.
W sprawie y Akcyi między Ucciwym Szymonem Jerszowskim Aktorem A Pozwanym Ucciwym Józefem Gęską oto ratione stajka Pola na Pustanku Kuczyńskim które stajko między niemi sprzeczka że Aktor po...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "266",
        "pagina": "133",
        "data_rok": "1748 (28 VIII)",
        "osoby_i_podmioty": "Szymon Jerszowski (aktor); Józef Gęska (pozwany); Starosta ze Stróży [Staroży] (świadek, wzm.); Pan Plitański (aktor); Tomasz Rachoń (Uczciwy, pozwany i syn jego)",
        "kategoria": "Dylacja (Jerszowski vs Gęska) / Wyrok za nocną kradzież siana: 30 plag na śród miasta (Plitański vs Rachoń)",
        "opis_sprawy": "Dokończenie sprawy Szymona Jerszowskiego z Józefem Gęską o stajko na pustanku Kuczyńskim (dylacja na świadectwo Starosty ze Stróży); surowy wyrok w sprawie Pana Plitańskiego przeciw Tomaszowi Rachoniowi o nocną kradzież siana przez syna i zaparcie się porzuconej czapki: dla syna mimo niedorosłych lat kara 30 plag publicznie na śród miasta, a dla ojca 4 grzywny do Kaplicy Matki Najświętszej Różańcowej, 4 grzywny stronie, 3 grzywny sądowi i 2 dni więzienia.",
        "transkrypcja": """133.
wiada żem ia to stajko obeznał a Pozwany powiada że nie było obezname Sąd między Stronami sprawy wyrozumiawszy daie dylacyją do Piątku przyszłego aby Stróżskiego Stawosta świadectwo iako było to stajko obezname, a Pozwany aby stawił świadectwo iako nie było obezname Pozwany też ma stanąć na Termin wyżey wyrażony bez Pozwu.
Sub Eodem Actu.
W sprawie y Akcyi między P. Plitańskim Aktorem sprawy A Pozwanym Ucciwym Tomaszem Rachoniem oto ratione nocnym sposobem pokradzenia siana które syn Pozwanego z krogów Aktorowych po dwa razy brał y zanosił pod swoie jęczmienia iako wyżey Urzędnie było tego siana y temuż synowi wzięta iest przez Pocztowych Czapka y zaniesiona do Urzędu Wóytowskiego, będący pierwszym Pozwem Pozwany przypozwany któremu to była prezentowana którey to Czapki zaparł się mówiąc że w moim domu takowey Czapki nie masz y nie iest moia ani syna moiego y te słowa pozwany przybliżywszy ku stołowi mówił że gotowem przysiądz iako nie moia Czapka. Sąd między Stronami sprawy wyrozumiawszy aby według Prawa Syn żeby był na życiu karany za kośną trawę ale Sąd uważając na iego młodość y niedojście lata więc Sąd nakazuie ażeby był plagami publice na śród miasta karany to wziąć ma plag trzydzieści. Ociec zaś wiedząc dobrze o czynku swego że to w nocy uczynił a do tego swoiey Czapki Własney zaparł się y śmiał to mówić przed Panem Bogiem stoiącym na stole że gotowem przysiądz że nie moia Czapka za które zaprzenie się y za Obrazę Pana Boga ma dać do Kaplice Matki Nayświętszey Różańcowey grzywien cztery Stronie ma dać za koszta prawne grzywien cztery Sądowi grzywien trzy y więzienia ma siedzieć dwa dni z którego dotąd nie wypuszczony póki do Sądu syna nie stawi y grzywien wyrażonych nie odda po wyjściu zaś z więzienia ma Aktora przeprosić. A że zaś Aktor podał kilka punktów o czynienie szkód przeciw Pozwanemu na które punkta potrzeba by aby świadectwo Aktorowi stawiać Co Sąd uważając teraźnieyszy czas że niepodobna ludzi zwodzić więc tę sprawę do dalszego czasu y wolnieyszego odkłada kiedy Aktor będzie miał ludzi sposobnych to wolno będzie sądzić się z Pozwanym.""",
        "kwoty_podatki": "30 plag (kara syna); 4 + 4 + 3 grzywny (ojciec)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "267",
        "pagina": "133v",
        "data_rok": "1748 (30 VIII – 4 IX)",
        "osoby_i_podmioty": "Stanisław Kilianek (Uczciwy, taksator); Andrzej Boguta (Uczciwy, taksator); Augustyn Piasecki (Uczciwy, obwiniony); Matyasz Łapka (obwiniony); Jędrzej Stolarz (Uczciwy, instygator/aktor); Marcin Dębski (Uczciwy, świadek); Łukasz Macal (Uczciwy, obwiniony/pozwany); Marcin Morel (rozjemca, wzm.); Maciej Bryczek (rozjemca, wzm.); Leybuś Chaimowicz (Niewierny, aktor); Wawrzyniec Jazdzyk (Uczciwy, pozwany)",
        "kategoria": "Wizja owsa (20 snopów) / Bójka J. Stolarza z Ł. Macalem / Spór L. Chaimowicza z W. Jazdzykiem (32 zł)",
        "opis_sprawy": "Wizja owsa wypasionego bydłem miejskim na półkojkach (20 snopów szkody, taksatorzy Stanisław Kilianek i Andrzej Boguta, winni Augustyn Piasecki i Matyasz Łapka); inkwizycja i wyrok w sprawie Jędrzeja Stolarza przeciw Łukaszowi Macalowi o pobicie po zamówieniu stołka u Marcina Dębskiego (rozbronili Marcin Morel i Maciej Bryczek — 2 grzywny stronie, 2 grzywny sądowi i 2 dni więzienia); początek sprawy Niewiernego Leybusia Chaimowicza przeciw Wawrzyńcowi Jazdzykowi o 32 zł z karty sprzed 15 lat.",
        "transkrypcja": """133v.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Augustini Proxima Anno Dni 1748.
Wizya Owsa wypasionego bydłem Mieyskim na półkojkach na którey wizyi byli Ucciwi Stanisław Kilianek y Andrzej Boguta którzy uznali szkody snopów dwadzieścia tey szkodzie daią winę Ucciwy Augustyn Piasecki Matyaszowi Łapkowi pastusze y iego heledze.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Nativitatis Beatissimae Mariae Virginis Proxima Anno 1748.
Na Affektacyją Instancyją Jędrzeia Stolarza wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Ucciwy Marcin Dębski zeznał że ia przeszłey okazyi nie widzę między ale wczorayszego dnia przyszedł do mnie Stolarz y przyniósł mi składany stołek y drobno na chebanek y rzekł do mnie P. Marcinie to waści daruję ale mi waszeć kup gorzałki w tym nie wiem skąd się wziął Łukasz Macal przybiegłszy do niego dał mu w gębę aż krwią oblał potym go za czuprynę o ziemię potym bił na ziemi iamo skoczył y wziąłem mu głowę między swoie nogi aby go nie mógł bić a ręce oderwałem od czupryny potym skoczył Marcin Morel y chciał wyrwać kołonice z wozu ale mu chłop niechciał dać, co widząc Maciey Bryczek uchwycił Macala y trzymał bo żeby był nie Bryczek to by go byli stłukli.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Jędrzeiem Stolarzem Aktorem A Pozwanym Ucciwym Łukaszem Macalem oto ratione pobicia Aktora iako to pobicie na twarzy iest widome y z Inkwizycyi pokazało się czego Pozwany nie powinien był czynić aby się mścić gdyż ieżeli miał iaką urazę do Aktora to się powinien był na niego żalić a sprawiedliwości sobie nie robić po piiamu broń Boże było zaboyki gdyby był nie miał kto zbronić Sąd między Stronami sprawy wyrozumiawszy nakazuie Pozwanemu ażeby dał Pozwany za to pobicie Aktorowi grzywien dwie y Sądowi grzywien dwie y więzienia dwa dni a po wyjściu z więzienia aby się obopólnie przeprosili.
Sub Eodem Actu.
W sprawie y Akcyi między Niewiernym Leybusiem Chaimowiczem Aktorem A Pozwanym Ucciwym Wawrzyńcem Jazdzykiem oto ratione winnych Złotych trzydziestu dwóch iako karta opiewa dana Aktorowi którey iest iuż lat 15 na które Złotych 32 dał Pozwany Aktorowi to zbożem y innemi rzeczami iako regestrem swym podał pozwany Zło: 28 gro: 24. A Aktor nie przyznaie tylko Zło: 14 y gro: 25 sprzecznych Zło: 13 gr: 9...""",
        "kwoty_podatki": "20 snopów owsa; 2 + 2 grzywny (Macal); 32 zł (karta L. Chaimowicza)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "268",
        "pagina": "134",
        "data_rok": "1748 (4–11 IX)",
        "osoby_i_podmioty": "Leybuś Chaimowicz (Niewierny, aktor); Wawrzyniec Jazdzyk (Uczciwy, pozwany); Grzegorz Jazdzyk (Uczciwy, poszkodowany/instygator); Tomasz Rachoń (Uczciwy, taksator); Wawrzyniec Rymarczyk (Uczciwy, taksator); Augustyn Piotrowczyk (wzm.); Szymon Kołton (wzm.); Cech Kunsztu Szewskiego (instygator); Stanisław Reiniak (Uczciwy, świadek); Wawrzyniec Posoniak (żona jego wzm.); Wojciech Rachoń (świadek); Pan Plitański (wzm.)",
        "kategoria": "Wyrok L. Chaimowicza (prowizja 8 zł) / Wizja tatarki (50 snopów) / Inkwizycja Cechu Szewskiego (skóra ze zdechłej krowy)",
        "opis_sprawy": "Dokończenie wyroku Leybusia Chaimowicza przeciw Wawrzyńcowi Jazdzykowi (przysięga na sporne 13 zł 9 gr 1 szel., dopłata 3 zł 27 gr 2 szel. i 8 zł prowizji w dwóch ratach); wizja 50 snopów szkody w tatarce Grzegorza Jazdzyka (taksatorzy Tomasz Rachoń i Wawrzyniec Rymarczyk, pastuchy Augustyna Piotrowczyka aż po Szymona Kołtona); inkwizycja Cechu Kunsztu Szewskiego (zeznanie Stanisława Reiniaka o odmowie zdjęcia skóry ze zdechłej krowy na prośbę żony Wawrzyńca Posoniaka); początek inkwizycji Grzegorza Jazdzyka (zeznanie Wojciecha Rachonia).",
        "transkrypcja": """134.
których oddanie Zło: 28 gr: 2 sz: 1 Pozwany powiada iakom wypłacił różnemi czasy nierazem za które gotowem przysiądz. Aktor zaś od tey Summy upomina się za te lata prowizyi. Sąd tedy między Stronami sprawy wyrozumiawszy ponieważ się samo Pozwany zabiera do Juramentu na Złotych trzynaście y gro: 9 szeląg ieden 28 gro: 2 szel: 1 którego Sąd bliższym czyni do Juramentu niżeli Aktora któremu Sąd nakazuie ażeby w przyszły Piątek przysiągł na sprzecznych Zło: 13 gr: 9 sz: 1 po wykonanym Juramencie ma bydz wolny od tych pieniędzy na co przysięże tenże Pozwany ma dopłacić według karty do Zło: 32 Zło: 3 groszy 27 sze: 2 y że zaś Aktor nie upominał się przez tak długi czas czego Sądowi nie można zmiarkować więc za te lata Sąd nakazuie Pozwanemu ażeby dał Aktorowi prowizyi Zło: 8 to ma oddać dwiema ratami pierwszą ratę w Poniedziałek pierwszy po Świętym Jerzym Zło: 5 gro: 27 sz: 2 drugą ratę po Świętym Franciszku także w poniedziałek pierwszy Zło: 6.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia ante Festum Exaltationis Sanctae Crucis Proxima Anno Dni 1748.
Wizya Szkody w tatarce Ucciwego Grzegorza Jazdzyka którey szkody uznali na dwoygu staykach Ucciwi Tomasz Rachoń y Wawrzyniec Rymarczyk starobraty snopów pięćdziesiąt tey szkodzie daie Przedmieszczanom z Zarzecza począwszy od Augustyna Piotrowczyka aż po Szymona Kołtona.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Exaltationis Sanctae Crucis Proxima Anno 1748.
Na Instancyją Cechu Kunsztu Szewskiego wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
Ucciwy Stanisław Reiniak zeznał iż przyszła do mnie z soboty na Niedzielę Małżonka Wawrzyńca Posoniaka prosiła mnie abym poszedł z krowy zdechłey skórę zdjąć iam się wymawiał iednak żem się iey namówił y poszedłem do tey Chałupy z nią tam się wymawiałem że mogę za to w kłopocie iakim Ona też rzekła że ponieważ się boicie kłopotu to dać pokóy potym mi dała Chleba kawałek za drogę y wziąwszy poszedłem nazad alem y krowy nie widział.
Sub Eodem Actu.
Na Instancyją Grzegorza Jazdzyka wysłuchana iest Inkwizycyja Woyciech Rachoń zeznał żem wyiechał w Niedzielę odwieziony na kobyło do swoiey tatarki więc żem był o dwoie stay od tatarki widziałem że bydło poprzez pola przeszło do tatarki Grzegorza Jazdzyka y w tatarce iadło iakem zawołał na pastuchów dopiero się pobudzili y wygnali z tatarki ci pastuszy byli Augustyna Piotrowczyka y P. Plitańskiego.""",
        "kwoty_podatki": "13 zł 9 gr 1 szel. (sporne); 3 zł 27 gr 2 szel. + 8 zł prowizji; 50 snopów tatarki",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "269",
        "pagina": "134v",
        "data_rok": "1748 (11–16 IX)",
        "osoby_i_podmioty": "Grzegorz Jazdzyk (Uczciwy, aktor); Augustyn Piotrowczyk (Uczciwy, pozwany); Szymon Kołton (Uczciwy, pozwany); Kazimierz Ćwiek (Uczciwy, obdukowany/aktor); Szymon Marzec (Uczciwy, obwiniony/pozwany z matką i żoną); Józef Jazdzyk (Uczciwy, obwiniony/pozwany)",
        "kategoria": "Wyrok za wypasienie tatarki (50 snopów) / Obdukcja i wyrok K. Ćwieka (wadium 10 grzywien)",
        "opis_sprawy": "Wyrok w sprawie Grzegorza Jazdzyka przeciw Augustynowi Piotrowczykowi, Szymonowi Kołtonowi i innym o wypasienie 50 snopów tatarki (nakaz przysięgi aktora i oddania tatarki, 2 grzywny aktorowi, 2 grzywny sądowi i dzień więzienia); obdukcja Kazimierza Ćwieka oraz wyrok w jego sprawie przeciw Szymonowi Marcowi i Józefowi Jazdzykowi o wzajemne obelgi i pobicie (grzywny, po 2 dni więzienia, wadium 10 grzywien i tydzień za kłódką).",
        "transkrypcja": """134v.
W sprawie y Akcyi między Ucciwym Grzegorzem Jazdzykiem Aktorem A Pozwanemi Ucciwemi Augustynem Piotrowczykiem Szymonem Kołtonem y innemi oto ratione wypasienia tatarki którey szkody w tatarce uznali sąsiedzi snopów pięćdziesiąt między temi pomienionemi iest sprzeczka że Aktor świadectwem dowodzi iako pozwanych pastusi bydłem wypaśli pastuchy zaś się zapieraią przy których y gospodarze obstawaią iako nie oni wypaśli Sąd między Stronami sprawy wyrozumiawszy ponieważ Pozwani wiary nie daią świadkowi który cielesną przysięgą swoie zeznanie potwierdził Zaczyn Sąd nakazuie Aktorowi aby w przyszły Piątek przysiągł przy swoim świadectwie iako ci pastusi wypaśli po wykonanym Juramencie maią pozwani oddać według uznania sąsiedzkiego snopów pięćdziesiąt y za koszta Aktorowi grzywien dwie y Sądowi dwie grzywny y więzienia dzień siedzieć z którego nie wyidą póki nie uspokoią Aktora y Sąd.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sancti Matthaei Apostoli et Evangelistae Proxima Anno Dni 1748.
Obductio Ucciwego Kazimierza Ćwieki który pokazał razy na głowie sinich y krwią zaszłych trzy na karku raz szeroki odłoni na łopatce lewey razów dwa długich na chromą piędź na biodrze prawey raz sini y krwią zaszły na ręce obu razów trzy sinich y krwią zaszłych któremu pobiciu daie winę Obduktant Ucciwym Szymonowi Marcowi y Józefowi Jazdzykowi.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sancti Matthaei Evangelistae Proxima Anno 1748.
W sprawie y Akcyi między Ucciwym Kazimierzem Ćwieką A Pozwanemi Ucciwymi Szymonem Marcem y Józefem Jazdzykiem oto ratione dawney zwadek między sobą y publikowania różnemi słowy także ratione pobicia Aktora które pobicie było widome Pozwanym Sąd między Stronami sprawy wyrozumiawszy nakazuie tak Aktorowey Stronie iako też Szymonowi Marcowi y Matce żony iego ażeby za to publikowanie różnemi słowy dali Sądowi po grzywnie iedney y w więzieniu po dwa dni ażeby siedzieli, ażeby zaś na potym tych chatałasów y wywoływania na siebie nie bywało Sąd zakłada między niemi Vadium ażeby która Strona miała wywoływać powinna będzie płacić grzywien dziesięć przez połowę stronie y sądowi y w więzieniu za kłódką niedzielę siedzieć...""",
        "kwoty_podatki": "50 snopów tatarki + 2 + 2 grzywny; 10 grzywien (wadium)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "270",
        "pagina": "135",
        "data_rok": "1748 (16–25 IX)",
        "osoby_i_podmioty": "Józef Jazdzyk (pozwany); Kazimierz Ćwiek (aktor z żoną); Jazdzykowa (ciotka K. Ćwieka, wzm.); Józef Żołądź (Szlachetnie Urodzony Pan, aktor); Wawrzyniec Wróbel (Uczciwy, pozwany i dwaj synowie); Maciej Fruga (Uczciwy, świadek); Kicia de gente Adama Moskowicza (Niewierna, zbywczyni); Giersyn Catowicz (Niewierny, obywatel kraśnicki, opiekun Kici)",
        "kategoria": "Wyrok K. Ćwieka / Wyrok o zastąpienie drogi P. Żołędziowi / Zapis Kici Moskowiczówny",
        "opis_sprawy": "Dokończenie wyroku Kazimierza Ćwieka przeciw Józefowi Jazdzykowi (3 grzywny aktorowi, 3 grzywny sądowi, 2 dni więzienia, przeprosiny ciotki Jazdzykowej); wyrok w sprawie Szlachetnie Urodzonego Józefa Żołędzia przeciw Wawrzyńcowi Wróblowi o zastąpienie drogi publicznej pod figurą przez synów pozwanego podczas jazdy z Rzeczycy Księżej z Maciejem Frugą (2 grzywny aktorowi, dzień więzienia); początek zeznania Niewiernej Kici de gente Adama Moskowicza w asystencji opiekuna Giersyna Catowicza.",
        "transkrypcja": """135.
Józef Jazdzyk Aktorowi ma dać grzywien trzy y sądowi grzywien trzy gdyż powinien był rozważać a nie tak ciężko bić y w więzieniu aby dwa dni siedział a po wyściu z więzienia aby się przeprosili, także y Aktor z Żoną swoią aby przeprosili Jazdzykową iako ciotkę swoię.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sancti Michaelis Archangeli Proxima Anno 1748.
W sprawie y Akcyi między Szlachetnie Urodzonym Panem Józefem Żołędziem Aktorem A Pozwanym Ucciwym Wawrzyńcem Wróblem oto ratione że jadący Aktor z Rzeczyce Księżey z Ucciwym Maciejem Frugą który zeznał pod Summieniem żeśmy iechali ścieżką iedną za koniem y żadney szkody nie uczyniliśmy aniśmy tey samej ścieżki my sami nie uczynili ale z dawna dawnych czasów ta ścieżka bywała, tedyż iuż wyiechawszy na drogę publiczną pod samą figurę, Pozwany z dwiema synami samo trzeci na drodze publiczney zastąpili y za cugle konia pod Aktorem syn Pozwanego uchwycił. Co widząc Aktor że by było mogło z tego wielki chatałas stanąć się cierpliwie zniósł o który zastęp na drodze uczynił Manifest sub Actu Feria Quarta ipso Festo Sancti Petri in Vinculis Proxima 1748 Sąd między Stronami sprawy wyrozumiawszy a ponieważ ta ścieżka bywała z dawnych czasów a do tego że sam Aktor tey ścieżki nie uczynił tedyż nie powinien był Pozwany nie tylko ścieżką zabronić przeiechać bez uczynienia szkody, ale co większa w ciąsz na drodze publiczney zastępować z obronną ręką, za które zastępowanie ma dać Aktorowi grzywien dwie y więzienia dzień aby siedział z którego nie ma schodzić póki Aktora w grzywnach nie uspokoi a po zejściu z więzienia aby Aktora przeprosił Secundum Decretum satisfactum Citatus quietatur.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sancti Michaelis Archangeli Proxima Anno 1748.
Przed Urzędem y Aktami Ninieyszemi Wy. Z. Przysięgłemi Kraśnickiemi Oblicznie stanąwszy Niewierna Kicia de gente Adci [Adama] Moskowicza Córka cum assistentia Opiekuna swego Niewiernego Giersyna Catowicza Obywatela Kraśnickiego którego sobie obiedwie Strony za przyjaciela przybrały zdrowa będąc na ciele y umyśle nieprzymuszona ani żadnym błędem uwiedziona iasnie świadomie dobrowolnie zeznała y wyraźliwemi słowy wyznała...""",
        "kwoty_podatki": "3 + 3 grzywny (Jazdzyk); 2 grzywny (Wróbel)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "271",
        "pagina": "135v",
        "data_rok": "1748 (25–27 IX)",
        "osoby_i_podmioty": "Kicia de gente Adama Moskowicza (Niewierna, zbywczyni); Buba Oriowa Lewkowiczowa (Niewierna, sąsiadka, wzm.); Szachna Moskowiczowa (Niewierna, nabywczyni); Peszla de gente Faywłówna Nisinowiczówna (Niewierna, nabywczyni); Mosiek Rzeźnik (Niewierny, aktor); Jazdzykowa Wdowa (Uczciwa, pozwana i syn jej)",
        "kategoria": "Sprzedaż ławki w Bóżnicy Białogłowskiej (190 zł) / Sprawa o powierzoną krowę (M. Rzeźnik vs Jazdzykowa)",
        "opis_sprawy": "Dokończenie sprzedaży przez Kicię Moskowiczównę swojej ławki w Bóżnicy Białogłowskiej Kraśnickiej (obok ławki Buby Oriowej Lewkowiczowej) Niewiernym Szachnie Moskowiczowej i Peszli de gente Faywłównie Nisinowiczównie za 190 zł gotowych (podpisy hebrajskie); początek sprawy Mośka Rzeźnika przeciw Jazdzykowej Wdowie o krowę daną na stanowisko za 24 zł (syn pozwanej wziął 6 gr przypaśnego, po czym krowa zaginęła).",
        "transkrypcja": """135v.
swoią własną Ławkę kupnym sposobem nabytą nikomu nie zawiedzioną ani żadnym długiem onerowaną w Bożnicy Białogłowskiey Kraśnickiey leżącą między Ławkami alias mieyscami z iedney Niewierney niżej wyrażoney Kupczyni z drugiey strony Niewierney Buby Oriowey Lewkowiczowey tak iako iest z dawna wymierzona Niewiernym Szachnie Moskowiczowey y Peszli de gente mąż iey Faywłównie Nisinowiczównie Obywatelom Kraśnickim y ich Sukcessorom przedała dała darowała y wiecznie rezygnowała a to za Summę Złotych Polskich Sto dziewięćdziesiąt monety y liczby w Koronie idącey w każdy Złoty rachuiąc po groszy trzydzieści gotowych y zupełnie odliczonych y do rąk swoich odebranych pieniędzy z których odebrania y rzetelnego odliczenia pomieniona Przedawczyna Kupców swoich y ich Sukcessorów kwituie y wolnemi czyni wiecznemi czasy nic sobie Prawa ani Potomkom swoim nie zostawuiąc ale na pomienionych Kupców swoich y ich Sukcessorów wlewaiąc dopuszczaiąc spokoyney possessyi bez żadney przeszkody różnych Osób którego kupna y iedney Ławki mocni będą pomienieni Kupcy y ich Sukcessorowie zażywać przedać dać darować y na swóy pożytek iaki będą chcieć naylepszy obracać Submittuiąc się też pomieniona Przedawczyna tychże Kupców swoich od wszelakich Impertyi różnych osób tak pobliższych iako y odległych zastępować y oswobadzać ile tego potrzeba będzie według Prawa Maydeburskiego Co iest do Akt Ninieyszych zapisano [podpisy hebrajskie].
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Festum Sancti Michaelis Archangeli Proxima Anno Dni 1748.
W sprawie y Akcyi między Niewiernym Mośkiem Rzeźnikiem Aktorem A Pozwaną Ucciwą Jazdzykową Wdową ratione krowy którą dał Aktor na stanowisko do czasu pewnego którey krowy Pozwana niechciała przyiąć a syn wziął od Aktora przypasnego gr: 6 ta krowa piątego dnia zginęła...""",
        "kwoty_podatki": "190 zł (ławka w bóżnicy); 24 zł (krowa); 6 gr (przypaśne)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "272",
        "pagina": "136",
        "data_rok": "1748 (27 IX – 9 X)",
        "osoby_i_podmioty": "Mosiek Rzeźnik (Niewierny, aktor); Jazdzykowa Wdowa (Uczciwa, pozwana i syn jej); Marcin Morel (Sławetny, Vice Cechmistrz Kunsztu Płócienniczego, manifestant); Lewek Piekarz (Niewierny, obwiniony z małżonką i córką); Pan Malanowski (Imć, Towarzysz z kompanii J.K.M., aktor); Anna Zdybiówna (pozwana); Antoni Okoń (Uczciwy, pozwany)",
        "kategoria": "Wyrok M. Rzeźnika (12 zł) / Manifestacja M. Morela przeciw L. Piekarzowi / Sprawa towarzysza P. Malanowskiego",
        "opis_sprawy": "Dokończenie wyroku Mośka Rzeźnika przeciw Jazdzykowej Wdowie (12 zł na św. Franciszek, drugie 12 zł aktor traci); manifestacja Vice Cechmistrza Płócienniczego Marcina Morela przeciw Lewkowi Piekarzowi o najście na dom i podrapanie do krwi po sporze o córkę Lewkową sikającą na ścieżce; odroczenie sprawy towarzysza Imć Pana Malanowskiego przeciw Annie Zdybiównie (niedawno urodziła dziecię) o obmowę niecnotliwą, z apelacją towarzysza; początek wyroku Mośka Rzeźnika przeciw Antoniemu Okoniowi o dług (5 zł 22 gr).",
        "transkrypcja": """136.
szacował Aktor Zło: 24 Sąd między Stronami sprawy wyrozumiawszy Ponieważ Pozwana wymawia się że tey krowy przyjąć niechciała a syn iey czyli to z pozwoleniem Matki kupili nie, wziął od Aktora groszy sześć przypasnego którey krowy powinien był doylić dać aby w ney Aktor nie miał szkody iednakże to Sąd uważając że Pozwana broniła y niechciała przyiąć więc za syna aby oddała Aktorowi po Jarmarku Kraśnickim na Święty Franciszek Zło: 12 a drugie 12 ma Aktor stracić ponieważ Pozwana odmawiała.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabbathi post Festum Sancti Francisci Confessoris Proxima Anno 1748.
Przed Urzędem y Aktami W. Z. personaliter stanąwszy Sławetny Marcin Morel Vice Cechmistrz Kunsztu Płócienniczego Solennie z Wielkim żalem Manifestował się przeciw Niewiernemu Lewkowi Piekarzowi który naszedłszy Manifestanta w Domu Jego własnym za czuprynę wziął y na czole drapów trzy do krwi uczynił y na boku nosa ieden a to z tey okazyi stało się że idąc Manifestant do domu swego z Małżonką swoią w tym nadybali Córkę pomienionego Lewka piekarza opuściwszy naturę czyniącą na samej ścieżce którą chodzą do swego domu więc na nią poczęli narzekać że na drodze plugawi za to tedy narzekanie w domu Manifestanta naszli y pobili Oco iterum atque iterum Manifestant manifestuie się.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Dominicam Sacratissimi Rosarii Anno Dni 1748.
W tey sprawie którą wniósł IMć Pan Malanowski Towarzysz z Kompanii J. K. M. o zadanie niecnotliwe od Anny Zdybiówny że iakoby miała z nim zaciągać. Która y za to obciążenie odniosła karanie publiczne będący ieszcze w ciąży z Dworskiego rozkazu, teraz tedy taż pomieniona Anna leżący po tym niedawno dziecię porodziwszy Zaczyn Sąd tę sprawę odkłada do Niedziel trzech póki do lepszego zdrowia nie przyidzie y innych racyi. A ponieważ IMć pomieniony niżey zapisanej... według tego Dekretu nie kontentował się appellatium zapisuie.
Sub Eodem Actu.
W sprawie y Akcyi między Niewiernym Mośkiem Rzeźnikiem Aktorem A Pozwanym Ucciwym Antonim Okoniem oto ratione długu Złotych pięciu y groszy 22 które sobie Aktor u Pozwanego za towar różnemi czasy nabrany co ma wynikać długu przyznanego Aktorowi od Pozwanego że iest winien tylko Zło: 2 y gro: 22 a sprzecznych Zło: 3 więc o te trzy Zło: ma stanąć...""",
        "kwoty_podatki": "12 zł (Jazdzykowa); 5 zł 22 gr (Okoń)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "273",
        "pagina": "136v",
        "data_rok": "1748 (9–11 X)",
        "osoby_i_podmioty": "Mosiek Rzeźnik (Niewierny, aktor); Antoni Okoń (Uczciwy, pozwany i żona jego); Jan Szubartowski (Sławetny, protestant/aktor); Szymon Jerszowski (Sławetny, obwiniony/pozwany); Franciszek Potokowicz (Sławetny, aktor); Józef Gęska (Uczciwy, pozwany); Sebastyan Pawlicki (Uczciwy, pozwany); Grzegorz Pilaszkiewicz (Sławetny, pozwany)",
        "kategoria": "Wyrok M. Rzeźnika / Spór J. Szubartowskiego z Sz. Jerszowskim (żerdzie i sukmana) / Wypasienie żyta (35 snopów) / Sprawa o prosię",
        "opis_sprawy": "Dokończenie wyroku Mośka Rzeźnika przeciw Antoniemu Okoniowi (przysięga żony pozwanego na 3 zł); protestacja i sprawa Jana Szubartowskiego przeciw Szymonowi Jerszowskiemu o posądzenie kradzieży kopy żerdzi przy Młynie Kraśnickim oraz zabranie sukmany na polu (dylacja na świadków); wyrok Franciszka Potokowicza przeciw Józefowi Gęsce i Sebastyanowi Pawlickiemu o 35 snopów wypasionego żyta; dylacja w sprawie Franciszka Potokowicza przeciw Grzegorzowi Pilaszkiewiczowi o zabrane prosię i pobicie żony.",
        "transkrypcja": """136v.
z Żoną swoią w Piątek przyszły y ma na te Zło: 3 przysiądz iako ich oddał przed Aktorowi a po wykonanym Juramencie na Zło: 3 wolen ma bydz od nich a tych Zło: 2 y gro: 22 aby przy Juramencie oddał Aktorowi które są przyznane od Pozwanego.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Festum Dominicae Sacratissimi Rosarii Anno Dni 1748.
Przed tymże Urzędem Oblicznie stanąwszy Sławetny Jan Szubartowski Solennie z Wielkim żalem protestował się przeciw Sław: Szymonowi Jerszowskiemu iż zadał Protestantowi iako mu zabrał żerdzi w lesie do czego Protestant nie czuie się gdyż się iustyfikuje żem w lesie nie postał iak że w ten czas kiedy do Młyna Kraśnickiego nastał y to powiada że temu samemu w tymże Roku kopę żerdzia ukradziono było to z tey racyi był w lesie iako y ludzi śledź był kto zabrał. O które zadanie y powtóre Protestant protestuie się.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Dominicam Sanctissimi Rosarii Proxima Anno Dni 1748.
W sprawie y Akcyi między Sławetnym Janem Szubartowskim Aktorem A Pozwanym Sławetnym Szymonem Jerszowskim oto ratione sukmany na polu którą wziął y powiada że ią przy ludziach wziął tudzież o zadanie Aktorowi że żerdzi Pozwanemu z lasa pozabierał Sąd w tey sprawie daie dylacyją ażeby Pozwany stawił świadectwo iako tych ludzi przy których świadectwo tę sukmanę wziął także y na te żerdzi ma świadka stawić o które Aktora obwinia z któremi ludźmi ma stanąć we środę przyszłą pod temi Terminami bez pozwu.
Sub Eodem Actu.
W sprawie y Akcyi między Sławetnym Franciszkiem Potokowiczem Aktorem A Pozwanemi Ucciwemi Józefem Gęską y Sebastyanem Pawlickim oto ratione Żyta wypasionego Aktorowi którey szkody uznano snopów pięćdziesiąt a ponieważ zabrał Aktor snopów 15 tego żyta Zaczyn Sąd nakazuie Pozwanym aby snopów Żyta oddali 35 do którego oddania maią pociągać tych których części bydło w tym życie bywało.
Sub Eodem Actu.
W sprawie y Akcyi między Sławetnym Franciszkiem Potokowiczem Aktorem A Pozwanym Sławetnym Grzegorzem Pilaszkiewiczem ratione prosięcia które wziął syn Pozwanego iako wniósł skargę Aktor do Sądu z czego się Pozwany wymawia że lubo wziął syn to wziął z tey racyi że zamiast zapłaty od krowy to go ieszcze Małżonka pobiła przy którym pobiciu byli ludzie Zaczyn Sąd daie dylacyją do środy przyszłey aby Pozwany o to pobicie świadectwo stawił y sam bez pozwu pod temi Terminami stanął.""",
        "kwoty_podatki": "3 zł + 2 zł 22 gr (Okoń); 35 snopów żyta",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "274",
        "pagina": "137",
        "data_rok": "1748 (14–15 X)",
        "osoby_i_podmioty": "Antoni Szulciński (Sławetny, aktor); Szymon Jerszowski (Sławetny, pozwany); Katarzyna Grzynczyna [Katarzyna Grzymkowa] Wdowa (Uczciwa, komplanująca); Grzegorz Grzymek (Uczciwy młodzian, pasierb Katarzyny, komplanujący); Wojciech Grzymek (nieboszczyk, ojciec Grzegorza, wzm.); Petronella Grzymkówna (córka Wojciecha i Katarzyny, wzm.); Antoni Tokarczyk (przyjaciel/komplanator); Jan Szubartowski (przyjaciel/komplanator); Wojciech Wilczyński (przyjaciel/komplanator); Antoni Pilaszkiewicz (przyjaciel/komplanator)",
        "kategoria": "Wyrok o zabitego wieprzaka (3 zł) / Kompromis spadkowy Katarzyny Grzymkowej z pasierbem Grzegorzem Grzymkiem",
        "opis_sprawy": "Wyrok Antoniego Szulcińskiego przeciw Szymonowi Jerszowskiemu o zabitego w tatarce wieprzaka (3 zł wg taksy i zwrot wieprzaka); kompromis przed przyjaciółmi między Katarzyną Grzynczyną Wdową a jej pasierbem Grzegorzem Grzymkiem młodzianem wg testamentu nieboszczyka Wojciecha Grzymka: Katarzyna z córką Petronellą zatrzymuje chałupę i ogród na Błoniu, a Grzegorz ćwierć pola Groszkowską; nadto w sprawie wołu na 47 zł (20 zł szkody) Katarzyna wypłaci pasierbowi 10 tynfów na św. Marcin oraz 10 zł wujowi za wołu.",
        "transkrypcja": """137.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sancti Lucae Evangelistae Proxima Anno Dni 1748.
W sprawie y Akcyi między Sławetnym Antonim Szulcińskim Aktorem A Pozwanym Sławetnym Szymonem Jerszowskim oto ratione wieprzaka którego zabił teraz po Świętym Michale tatarkę wożąc y rozgrodził y tą dziurą wlazł tenże wieprzak tamże go zabił Sąd między Stronami sprawy wyrozumiawszy lubo Pozwany powiada że ma przez lato kilka roboty Aktorowe słusznie to powinien był oświadczyć że szkodę czyni albo zaiąć raz y drugi czego nie uczynił Pozwany ieno czekał razy co sam winien że odgrodziwszy y zabił. Więc Sąd za tego wieprzaka na taksę Pozwanemu ażeby według taksy zapłacił którego otaxowali Zło: trzy które to ma Aktorowi co in frangi oddać a wieprzaka aby mu Pozwany oddał.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia ante Festum Sancti Lucae Evangelistae Proxima Anno 1748.
Między Ucciwą Katarzyną Grzynczyną Wdową z iedney y Ucciwym Grzegorzem Grzymkiem Młodzianem z drugiey strony byli zaproszeni za przyjaciół na kompromis niżey wyrażeni którzy takowe rozporządzenie uczynili w niżey opisany sposób stosując się do Testamentu Nieboszczyka Woyciecha Grzymka który Testamentem odkazał pomienioney Katarzynie Żonie swoiey powtórnego Małżeństwa aby się budowała na ogrodzie na Błoniu leżącym y tenże Ogród ażeby wiecznemi czasy zażywała z Petronellą Córką pozostałą spłodzoną z tymże Grzymkiem, Ćwierć zaś pola Groszkowską nazwaną odkazał Grzegorzowi Synowi swemu pierwszego Małżeństwa na teyże ćwierci aby sobie Katarzyna Grzynczyna zasiewała połowę ogrodu póki sama będzie chciała. A ponieważ do tych czas taż Katarzyna zasiewała pola y wszelkie powinności iako Dworskie tako y Mieyskie z niey odprawiała y ma odprawiać wszystkie pomienione powinności do przyszłego Świętego Jana Chrzciciela w Roku przyszłym 1749 po zebraniu zaś tego zboża którego ma teraz zasianych staiek sześcioro nie ma się iuż więcey taż pomieniona Katarzyna Grzynczyna do tey ćwierci interessować krom połowy ogrodu, ani też Grzegorz Grzymek aby się nie interessował iak do Chałupy tak y do ogroda któren na błoniu leży. Za tego zaś wołu którego wzięła była Katarzyna Grzynczyna y deklarowała oddać Zło: 47 ale że w tym wole stała się szkoda 20 od żalów więc my Komplanatorowie nakazuiemy naszym kompromisem aby Grzegorzowi Pasierbowi swemu tynfów 10 dała na Święty Marcin w Roku Ninieyszym a to z tey racyi że y On tego wołu zażywał y brał siano na swoię stronę A że zaś dokumentem pokazała że ieszcze niegdyś żona nieboszczyka Oyca iego akceptantów za wołu wuiowi złotych 10 które powinny bydz od...""",
        "kwoty_podatki": "3 zł (wieprzak); 47 zł -> 10 tynfów + 10 zł (Grzymkowie)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "275",
        "pagina": "137v",
        "data_rok": "1748 (15–16 X)",
        "osoby_i_podmioty": "Katarzyna Grzynczyna [Katarzyna Grzymkowa] Wdowa (komplanująca); Grzegorz Grzymek (komplanujący); Antoni Tokarczyk (komplanator); Jan Szubartowski (komplanator); Wojciech Wilczyński (komplanator); Antoni Pilaszkiewicz (komplanator); Jan Szubartowski (Sławetny, aktor); Szymon Jerszowski (Sławetny, pozwany); Pan Strzygowski (aktor); Katarzyna Kępina (Uczciwa, pozwana i syn jej); Pani Strzygowska (żona aktora, wzm.)",
        "kategoria": "Dokończenie kompromisu Grzymków / Wyrok J. Szubartowskiego z Sz. Jerszowskim / Sprawa P. Strzygowskiego z K. Kępiną",
        "opis_sprawy": "Dokończenie kompromisu Katarzyny Grzymkowej z pasierbem Grzegorzem Grzymkiem (podział żelaznych statków, brony, sierpa; podpisy krzyżami i 4 przyjaciół); wyrok Jana Szubartowskiego przeciw Szymonowi Jerszowskiemu o szkodę w owsie i zabraną sukmanę parobkowi (nakaz zwrotu sukmany i przysięgi parobka o żerdzie w lesie); sprawa Pana Strzygowskiego przeciw Katarzynie Kępinie o różne rzeczy (chleb, mąka, kury, szklanki, garnki, nóż składany, zapaśka zgrzebna, kaptur kurzy) oraz o pobicie żony aktora przez syna pozwanej (inkwizycja wykazała, że syn tylko się bronił).",
        "transkrypcja": """137v.
de Katarzyny za te złotych dziesięć aby te żelazne statki popalare brona item z pary stat żelazo y z kutek płużnych aby sobie zatrzymała. Jedna z nich co ma oddać y sierp Będący na tym kompromissie iako pisać nieumiejętni swemi rękami kładziemy Znaki krzyża świętego Katarzyna Grzynczyna + Antoni Tokarczyk + Jan Szubartowski Grzegorz Grzymek + Woyciech Wilczyński + Antoni Pilaszkiewicz +.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sancti Lucae Proxima Anno Dni 1748.
W sprawie y Akcyi między Sławetnym Janem Szubartowskim Aktorem A Pozwanym Sławetnym Szymonem Jerszowskim ratione szkody w owsie w którym lubo zastał parę wołów y koni parę to powinien był Pozwany słusznie każąc te szkodę opatrzyć aby było przed Sądem dla słusznego dokumentu opowiedziano Sąd tedy niemaiąc żadney informacyi z tego sąsiada któren ten owies opatrywał ponieważ niemógł na ten czas uznać iakiego mogło bydz szkody gdyż ten owies dopiero był bardzo rzadki y mały Zaczyn Sąd tey szkody nie przyznaie ani przysięga Pozwanemu, a do tego że parobka pobił y sukmanę wziął y do tych czas trzyma ią u siebie Więc Sąd nakazuie ażeby tę sukmanę wrócił Aktorowi. A że zaś Pozwany powiada na Aktorowego Parobka że mu żerdzi w lesie pozabierał y temi żerdziami grodzono y maią bydz w płocie Aktorowym Więc Sąd Pozwanemu na te żerdzie uznać kto ich będzie y ma przysiądz iako iego własne a po wykonanym Juramencie ma parobek dać Pozwanemu grzywien dwie Sądowi grzywnę iednę.
Sub Eodem Actu.
W sprawie y Akcyi między Panem Strzygowskim Aktorem A Pozwaną Ucciwą Katarzyną Kępiną oto ratione różnych rzeczy które do Sądu podał regestrem iako to bochnów chleba pięcioro mąki kwater kury troie szklanek dwie garków wielkich y małych okusek drobichowy nóż składany za złoty garnek cztery pały zapaśka zgrzebna kaptur kurzy co są mu powinny. Pozwana takową replikę dała że ia o niczym niewiem gdyżem ia tego nie brała a com miała w moich rękach to przyznaję miałam nóż w moich rękach y zapaśkę zgrzebną Sąd między Stronami zważywszy sprawę bliższym czyni Aktora do Juramentu więc na co przysięże w przyszły Piątek to powinna będzie zapłacić lub oddać Item zaszła skarga powtórna od Aktora na syna Pozwaney o pobicie Małżonki iego Sąd tedy wysłuchawszy Inkwizycyi pod Summieniem zeznaney w którey się pokazało że syn Pozwaney nie bił tylko się bronił a Pani Strzygowska pogotkowała...""",
        "kwoty_podatki": "2 + 1 grzywna (parobek); 1 zł (nóż składany)",
        "link_swa": SWA_LINK
    }
]

all_records = part10_records + part11_records
with open("/home/ubuntu/workspace/Gen/main_data_j32_part11.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j32_part11.json: {len(all_records)} rekordów (part10={len(part10_records)}, part11={len(part11_records)})")
