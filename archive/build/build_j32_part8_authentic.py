import json

with open("/home/ubuntu/workspace/Gen/main_data_j32_part7.json", "r", encoding="utf-8") as f:
    part7_records = json.load(f)

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990281"

part8_records = [
    {
        "nr_skanu": "176",
        "pagina": "87",
        "data_rok": "1747 (5 V)",
        "osoby_i_podmioty": "Antoni Szulciński (protestant); Maciej Latoszowicz (obwiniony); Szymon Jerszowski (Sławetny, aktor); Mikołaj Kawka (Uczciwy, pozwany); Reina Jazdzykowa Wdowa (Uczciwa, aktorka); Grzegorz Pilaszkiewicz (Uczciwy, pozwany); Adam Głowacki (nieboszczyk, wzm.)",
        "kategoria": "Protestacja o żyto / Dług za stajko (6 zł) / Dług na ogrodzie",
        "opis_sprawy": "Dokończenie protestacji A. Szulcińskiego przeciw M. Latoszowiczowi o niewymłócenie kopy żyta na półtora korca; wyrok Sz. Jerszowskiego przeciw M. Kawce o 6 zł za troje stajek; wyrok Reiny Jazdzykowej Wdowy przeciw G. Pilaszkiewiczowi o 10 zł z 30 zł długu nieboszczyka A. Głowackiego na ogrodzie Kępińskim alias Głowackim (sąd odciął 2 zł -> 8 zł).",
        "transkrypcja": """87.
niechciał poiechać y tak bez tego młocenia wyszedł ze stodoły a w tey kopie było żyta korcy półtora które to żyto na swóy obrócił pożytek.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Dominicam Rogationum Proxima Anno Domini 1747.
W sprawie y Akcyi między Sławetnym Szymonem Jerszowskim Aktorem A Pozwanym Ucciwym Mikołaiem Kawką oto ratione Złotych sześciu za staiek troie które to staię trzymał Pozwany od Aktora Sąd między Stronami sprawę wyrozumiawszy nakazuie Pozwanemu aby za Niedziel dwie oddał Aktorowi złotych sześć pod winami Zamkowemi y Mieyskiemi.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwą Reiną Jazdzykową Wdową Aktorką A Pozwanym Ucciwym Grzegorzem Pilaszkiewiczem oto ratione złotych dziesiątka z trzydziestu złotych które to trzydzieści złotych był winien nieboszczyk Adam Głowacki na ogrodzie Kępińskim alias Głowackim o który dług w roku tysiąc siedmset trzydziestym czwartym był Dekret między Stronami, Sąd tedy dzisieyszy w tenże Dekret wgłąbnąwszy odciął z tych dziesiątka złotych Pozwanemu złotych dwa tak że tylko ma oddać Aktorkom złotych Ośm za niedziel dwie pod winami Zamkowemi y Mieyskiemi.""",
        "kwoty_podatki": "6 zł (stajek troje); 10 zł z 30 zł -> 8 zł (odcięto 2 zł)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "177",
        "pagina": "87v",
        "data_rok": "1747 (6–10 V)",
        "osoby_i_podmioty": "Jan Szubartowski (Sławetny, Ławnik Przysięgły, protestant/aktor); Petronella Pryczyńska (Pani, córka Szymona Szankiewicza, obwiniona/protestantka); Maciej Fruga (wzm.); Pan Radliński (towarzysz, obwiniony); Pan Modrzycki (towarzysz, obwiniony); Antoni Tokarczyk (taksator); Wojciech Wilczyński (taksator); Tomasz Młynarczyk (taksator); Maciej Łapka (taksator); Antoni Wilczyński (taksator); Antoni Kępa (wzm.); Zofia Ćwiekowa (wzm.); Jan Kępa (wzm.); Szymon Szankiewicz (Sławetny, Burmistrz Kraśnicki, protestant); Piotr Rodzenek (Uczciwy, pozwany); Wolakowie (nieboszczyki, wzm.)",
        "kategoria": "Nocne wywabienie żony / Taksa klina na niwkach (50 zł) / Zniesławienie",
        "opis_sprawy": "Protestacja ławnika J. Szubartowskiego przeciw Petronelli Pryczyńskiej o wywabienie jego żony w nocy do chałupy M. Frugi, gdzie towarzysze Radliński i Modrzycki zgasili świece; kontrprotestacja P. Pryczyńskiej; taksa klina na niwkach na 50 zł (A. Kępa spłacił Zofię Ćwiekową 8 zł i Jana Kępę 6 zł); protestacja Burmistrza Sz. Szankiewicza przeciw J. Szubartowskiemu o zniesławienie; początek sprawy J. Szubartowskiego przeciw P. Rodzenkowi o sznur na Stawisku i ćwierć Wolakowską na Górach.",
        "transkrypcja": """87v.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Sabbato post Dominicam Rogationum Proximo Anno Dni 1747.
Przed tymże Urzędem Osobiscie stanąwszy Sławetny Jan Szubartowski Ławnik Przysięgły Miasta Kraśnika Solennie protestował się przeciwko Pani Petronelli Pryczyńskiey o to że w wieczór nocną porą zwabiła sobie Żonę jego z domu do chałupy Macieia Frugi y tamże zamknąwszy się z dwiema Towarzyszami to iest z Panem Radlińskim y Panem Modrzyckim zgasili świece co z wielką niesławą y krzywdą honoru protestanta stało się.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Pani Petronella Pryczyńska Córka Sławetnego Szymona Szankiewicza Solennie protestowała się przeciwko Sławetnemu Janowi Szubartowskiemu o to że ią niewinnie pomówił y oczernił przed ludźmi o złe obcowanie z Towarzyszami w chałupie Macieia Frugi y na honorze iey wielką krzywdę uczynił.
Sub Eodem Actu.
Taxa Klina na niwkach przez Sławetnych Antoniego Tokarczyka, Woiciecha Wilczyńskiego, Tomasza Młynarczyka, Macieia Łapkę y Antoniego Wilczyńskiego na gruncie wysadzonych uczyniona na złotych pięćdziesiąt z których to pieniędzy Antoni Kępa oddał Zofii Ćwiekowey złotych ośm a Janowi Kępie złotych sześć.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Dominicam Exaudi Proxima Anno Dni 1747.
Przed tymże Urzędem Osobiscie stanąwszy Sławetny Szymon Szankiewicz Burmistrz Kraśnicki Solennie protestował się przeciwko Sławetnemu Janowi Szubartowskiemu o to że go publicznie przed ludźmi zniesławił y z dziewką służebną pomówił.
Sub Eodem Actu.
W sprawie y Akcyi między Sławetnym Janem Szubartowskim Aktorem A Pozwanym Ucciwym Piotrem Rodzenkiem oto ratione sznuru na Stawisku y ćwierci Wolakowskiey na Górach, którą to ćwierć y sznur Pozwany trzyma y sam zbiera...""",
        "kwoty_podatki": "50 zł (taksa klina); 8 zł; 6 zł",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "178",
        "pagina": "88",
        "data_rok": "1747 (10 V)",
        "osoby_i_podmioty": "Jan Szubartowski (Sławetny, aktor); Piotr Rodzenek (Uczciwy, pozwany); Wolak (syn Wolaków, wieczny kalika, wzm.); Maciej Fruga (świadek); Antoni Okoń (świadek); Wojciech Grudnicki [Grudziński] (świadek); Petronella Pryczyńska (wzm.); Pan Radliński (wzm.); Pan Modrzycki (wzm.)",
        "kategoria": "Wyrok o sznur na Stawisku / Inkwizycje w sprawie nocnego spotkania",
        "opis_sprawy": "Wyrok w sprawie J. Szubartowskiego przeciw P. Rodzenkowi: ponieważ Rodzenek od kilku lat żywi syna Wolaków wiecznego kalikę, sąd nakazuje wspólne zbieranie z sznuru i dzielenie pożytków po połowie; początek inkwizycji z powództwa J. Szubartowskiego przeciw P. Pryczyńskiej i towarzyszom (zeznania Macieja Frugi, Antoniego Okonia i Wojciecha Grudnickiego).",
        "transkrypcja": """88.
od kilku lat żywiąc Syna tychże Wolaków wiecznego kalikę któren nie może na siebie robić Sąd tedy między Stronami sprawę wyrozumiawszy nakazuie aby ten sznur na Stawisku y ćwierć Wolakowską na Górach Aktor z Pozwanym zarówno po połowie siali y zbierali póki tenże kalika żyw będzie a po śmierci iey aby się według prawa dalsza dyspozycyja stała.
Inkwizycyja z Strony Sławetnego Jana Szubartowskiego przeciw Pani Petronelli Pryczyńskiey y innym wysłuchana.
Pierwszy świadek Ucciwy Maciey Fruga przysięgły zeznał pod sumieniem iż widział w chałupie swoiey Panią Pryczyńską z żoną Szubartowskiego y z dwiema Towarzyszami to iest z Panem Radlińskim y Panem Modrzyckim którzy tamże przy świecy siedzieli a potym świeca zgasła a iak świeca zgasła to niewiem co się działo bo wyszedłem z izby na dwór.
Drugi świadek Ucciwy Antoni Okoń przysięgły zeznał pod sumieniem iż słyszał od ludzi że Pani Pryczyńska była w chałupie Macieia Frugi z żoną Szubartowskiego y z dwiema Towarzyszami ale sam oczyma swemi tego nie widział.
Trzeci świadek Ucciwy Woiciech Grudnicki przysięgły zeznał pod sumieniem iż przechodząc koło chałupy Macieia Frugi widział światło a potym w krótce zgasło y słyszał tamże głosy męskie y białogłowskie ale kto tam był z pewnością nie wie.""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "179",
        "pagina": "88v",
        "data_rok": "1747 (10–12 V)",
        "osoby_i_podmioty": "Jakub Słowiński (magister kunsztu ciesielskiego, świadek); Maryanna Biegaiowa (Uczciwa, świadek); Józef Pułko (Uczciwy, świadek); Stanisław Zarobnik (świadek); Pan Namiestnik (wzm.); Pan Barański (wzm.); Jan Szubartowski (Sławetny, wzm.); Petronella Pryczyńska (wzm.); Franciszek Barankowicz (pocztowy u Barańskiego, wzm.)",
        "kategoria": "Inkwizycje w sprawie nocnego spotkania",
        "opis_sprawy": "Ciąg dalszy inkwizycji w sprawie J. Szubartowskiego przeciw P. Pryczyńskiej: zeznania Jakuba Słowińskiego (majstra ciesielskiego), Maryanny Biegaiowej, Józefa Pułki oraz Stanisława Zarobnika (wzmianki o P. Namiestniku, P. Barańskim i Franciszku Barankowiczu).",
        "transkrypcja": """88v.
Czwarty świadek Sławetny Jakub Słowiński Magister Kunsztu Ciesielskiego przysięgły zeznał pod sumieniem iż gdy szedł wieczorem przez rynek widział Pana Radlińskiego y Pana Modrzyckiego idących w stronę chałupy Macieia Frugi a potym słyszał że tam byli z białogłowami ale czy świecę zgasili tego nie widział.
Piąty świadek Ucciwa Maryanna Biegaiowa przysięgła zeznała pod sumieniem iż widziała żonę Szubartowskiego idącą do chałupy Macieia Frugi za Panią Pryczyńską a potym za chwilę przyszli tamże dwaj Towarzysze a gdy wyszła na dwór to widziała że w oknie światło zgasło.
Szósty świadek Ucciwy Józef Pułko przysięgły zeznał pod sumieniem iż był w ten wieczór u Pana Barańskiego y widział tam Pana Namiestnika a o tym co się działo u Macieia Frugi słyszał tylko od Franciszka Barankowicza pocztowego u Pana Barańskiego że tam byli Towarzysze z białogłowami.
Siódmy świadek Ucciwy Stanisław Zarobnik przysięgły zeznał pod sumieniem iż nic pewnego o tym nie wie tylko słyszał po mieście gadki że u Macieia Frugi zgaszono świecę kiedy tam była Pani Pryczyńska z żoną Szubartowskiego.""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "180",
        "pagina": "89",
        "data_rok": "1747 (12 V)",
        "osoby_i_podmioty": "Pan Borkowski (świadek); Jędrzejowa Zdybiowa (świadek); Mikołajowa Biegaiowa (świadek); Anna Chrzanowska (świadek); Sebastyan Chmiel (Uczciwy, obdukowany); Wojciech Ćwiek (syn Marcina Ćwieka, obwiniony); Marcin Ćwiek (ojciec Wojciecha, wzm.); Maciej Kawka (obwiniony); Wojciech Daczka (rozjemca, wzm.)",
        "kategoria": "Inkwizycje / Obdukcja pobicia (S. Chmiel)",
        "opis_sprawy": "Dokończenie inkwizycji w sprawie Szubartowskiego i Pryczyńskiej (zeznania Pana Borkowskiego, Jędrzejowej Zdybiowej, Mikołajowej Biegaiowej i Anny Chrzanowskiej); obdukcja ran Ucc. Sebastyana Chmiela pobitego bez przyczyny kijmi i pięściami przez Wojciecha Ćwieka (syna Marcina) i Macieja Kawkę (rozbraniał ich Wojciech Daczka).",
        "transkrypcja": """89.
Ósmy świadek Pan Borkowski przysięgły zeznał pod sumieniem iż widział w wieczór Towarzyszów idących ku chałupie Frugi ale co tam czynili tego nie widział.
Dziewiąty świadek Ucciwa Jędrzejowa Zdybiowa przysięgła zeznała iż widziała Panią Pryczyńską wychodzącą z chałupy Frugi bardzo prędko po zgaszeniu świecy.
Dziesiąty świadek Ucciwa Mikołajowa Biegaiowa przysięgła zeznała że słyszała hałas w chałupie Frugi ale kto się tam z kim kłócił tego nie rozeznała.
Jedenasty świadek Ucciwa Anna Chrzanowska przysięgła zeznała że nic nie widziała tylko od sąsiadów słyszała o zgaszeniu świecy.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Dominicam Exaudi Proxima Anno Dni 1747.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Sebastyan Chmiel pokazał rany świeże na głowie y plecach sine y krwią zaszłe zadane sobie bez żadney przyczyny przez Ucciwego Woiciecha Ćwieka syna Marcina Ćwieka y Macieia Kawkę którzy go na ulicy napadłszy kijmi y pięściami zbili aż ich Ucciwy Woiciech Daczka rozbraniał o co tenże Sebastyan Chmiel Solennie protestował się.""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "181",
        "pagina": "89v",
        "data_rok": "1747 (12–15 V)",
        "osoby_i_podmioty": "Sebastyan Chmiel (Uczciwy, aktor); Wojciech Ćwiek (syn Marcina, pozwany); Maciej Kawka (pozwany); Wojciech Daczka (świadek); Antoni Troyczak (aktor); Antoni Tokarczyk (pozwany)",
        "kategoria": "Wyrok za pobicie / Komplanacja (Troyczak vs Tokarczyk)",
        "opis_sprawy": "Dokończenie sprawy pobicia Sebastyana Chmiela (zeznanie świadka Wojciecha Daczki i wyrok skazujący Wojciecha Ćwieka oraz Macieja Kawkę na zapłatę nawiązki i grzywien sądowych); początek komplanacji między Antonim Troyczakiem a Antonim Tokarczykiem.",
        "transkrypcja": """89v.
W sprawie y Akcyi między Ucciwym Sebastyanem Chmielem Aktorem A Pozwanymi Ucciwemi Woiciechem Ćwiekiem synem Marcina y Macieiem Kawką oto ratione pobicia y poranienia Aktora na ulicy. Świadek Woiciech Daczka zeznał pod sumieniem iż widział iako Pozwani Aktora kijmi bili y ledwo ich rozbronił. Sąd tedy między Stronami sprawę wyrozumiawszy nakazuie Pozwanym aby Aktorowi za rany y ból zapłacili złotych dwanaście a sądowi grzywien dwie za wiolencyją publiczną y żeby na potym spokoynie się zachowali pod winą więzienia.
Sub Eodem Actu.
Komplanacyja między Ucciwemi Antonim Troyczakiem z iedney a Antonim Tokarczykiem z drugiey strony o pretensyje wzaiemne...""",
        "kwoty_podatki": "12 zł (nawiązka); 2 grzywny (sądowi)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "182",
        "pagina": "90",
        "data_rok": "1747 (15 V)",
        "osoby_i_podmioty": "Antoni Troyczak (komplanujący); Antoni Tokarczyk (komplanujący); Szymon Szankiewicz (Burmistrz Kraśnicki, wzm.); Petronella Pryczyńska (córka Sz. Szankiewicza, aktorka); Jan Szubartowski (Sławetny, Ławnik, pozwany)",
        "kategoria": "Komplanacja / Wyrok o obrazę honoru P. Pryczyńskiej",
        "opis_sprawy": "Dokończenie komplanacji A. Troyczaka z A. Tokarczykiem; wyrok w sprawie z powództwa Burmistrza Sz. Szankiewicza i jego córki P. Pryczyńskiej przeciw J. Szubartowskiemu o zniesławienie (sąd nakazuje Szubartowskiemu przeprosić i odwołać słowa pod grzywną).",
        "transkrypcja": """90.
którzy to Strony między sobą wszystkie pretensyje y krzywdy za poradą ludzi dobrych umorzyli y pod zakładem dziesięciu grzywien pokój sobie przyrzekli.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Jubilate Proxima Anno Dni 1747.
W sprawie y Akcyi między Panią Petronellą Pryczyńską Córką Sławetnego Szymona Szankiewicza Burmistrza Kraśnickiego Aktorką A Pozwanym Sławetnym Janem Szubartowskim Ławnikiem Kraśnickim oto ratione obrazy honoru y niesłusznego pomówienia o zgaszenie świecy z Towarzyszami w chałupie Macieia Frugi. Sąd tedy inkwizycyje przesłuchawszy a nie nalazłszy pewnego dowodu na Aktorkę nakazuie Pozwanemu ażeby Aktorkę publicznie przed Urzędem przeprosił y odwołał to wszystko co na honor iey mówił a Sądowi grzywien cztery zapłacił.""",
        "kwoty_podatki": "10 grzywien (zakład); 4 grzywny (sądowi)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "183",
        "pagina": "90v",
        "data_rok": "1747 (15–19 V)",
        "osoby_i_podmioty": "Grzegorzowa Pryczyńska [Petronella Pryczyńska] (protestantka); Jan Szubartowski (Sławetny, obwiniony); Szymon Szankiewicz (Burmistrz Kraśnicki, obwiniony)",
        "kategoria": "Kontrprotestacja o zniesławienie ('przez skoczkę za mąż') / Manifestacja przeciw Burmistrzowi",
        "opis_sprawy": "Kontrprotestacja Grzegorzowej Pryczyńskiej przeciw J. Szubartowskiemu o zadanie jej niegodności wiary i słów, że 'przez skoczkę poszła za mąż'; manifestacja J. Szubartowskiego przeciw Burmistrzowi Sz. Szankiewiczowi o znieważenie na sali sądowej i zelżywe słowa.",
        "transkrypcja": """90v.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Pani Grzegorzowa Pryczyńska Solennie protestowała się przeciwko Sławetnemu Janowi Szubartowskiemu iż tenże Szubartowski nie kontentując się pierwszą krzywdą honoru zadał iey teraz przed ludźmi niegodność wiary y powiedział te słowa że przez skoczkę poszła za mąż o co iterum atque iterum protestuie się.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Dominicam Jubilate Proxima Anno Dni 1747.
Przed tymże Urzędem Osobiscie stanąwszy Sławetny Jan Szubartowski Ławnik Kraśnicki Solennie manifestował się przeciwko Sławetnemu Szymonowi Szankiewiczowi Burmistrzowi Kraśnickiemu o to że tenże Burmistrz na sądowym mieyscu przeciw powadze urzędowey zelżywemi słowy go znieważył y z izby sądowej wypychał.""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "184",
        "pagina": "91",
        "data_rok": "1747 (19–22 V)",
        "osoby_i_podmioty": "Szymon Szankiewicz (Burmistrz Kraśnicki, apelujący); Jan Szubartowski (Ławnik, pozwany); Mosiek Rzeźnik (Niewierny, aktor); Franciszek Panczyk (pozwany); Antoni Okoń (pozwany); Kazimierz Młynarski (aktor); Antoni Tokarczyk (pozwany)",
        "kategoria": "Apelacja do Trybunału Zamoyskiego / Długi rzeźnicze (8 zł, 18 zł) / Spór o wołu",
        "opis_sprawy": "Apelacja Burmistrza Sz. Szankiewicza od dekretu w sprawie z J. Szubartowskim do Trybunału Zamoyskiego; wyroki Niewiernego Mośka Rzeźnika przeciw Franciszkowi Panczykowi o 8 zł oraz przeciw Antoniemu Okoniowi o 18 zł (nakazano 8 zł?); początek sprawy Kazimierza Młynarskiego przeciw Antoniemu Tokarczykowi o wołu.",
        "transkrypcja": """91.
W sprawie między Sławetnym Szymonem Szankiewiczem Burmistrzem Kraśnickim a Sławetnym Janem Szubartowskim Ławnikiem Kraśnickim po ogłoszonym dekrecie Sławetny Szankiewicz tym dekretem nie kontentując się appellował do Wysokiego Trybunału Zamoyskiego która to appellacyja iemu dopuszczona iest.
Sub Eodem Actu.
W sprawie y Akcyi między Niewiernym Mośkiem Rzeźnikiem Aktorem A Pozwanym Ucciwym Franciszkiem Panczykiem oto ratione złotych ośmiu za mięso wzięte Sąd nakazuie Pozwanemu aby za niedziel dwie oddał Aktorowi złotych ośm pod winami.
Sub Eodem Actu.
W sprawie między tymże Niewiernym Mośkiem Rzeźnikiem Aktorem A Pozwanym Ucciwym Antonim Okoniem oto ratione złotych ośmnastu długu winnego Pozwany przyznał się tylko do złotych ośmiu Sąd nakazuie Pozwanemu aby przysiągł że więcey nie winien a złotych ośm oddał.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Cantate Proxima Anno Dni 1747.
W sprawie między Sławetnym Kazimierzem Młynarskim Aktorem A Pozwanym Sławetnym Antonim Tokarczykiem oto ratione wołu na dozimowanie danego...""",
        "kwoty_podatki": "8 zł (Panczyk); 18 zł / 8 zł (Okoń)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "185",
        "pagina": "91v",
        "data_rok": "1747 (22–24 V)",
        "osoby_i_podmioty": "Jan Szubartowski (Sławetny, Ławnik, stawiający się samo siódm); Mikołaj Biegay (współprzysiężnik); Maciej Fruga (współprzysiężnik); Antoni Okoń (współprzysiężnik); Wojciech Koza (współprzysiężnik); Maciej Bryczek (współprzysiężnik); Antoni Szulciński (współprzysiężnik); Wojciech Frankiewicz (współprzysiężnik); Szymon Szankiewicz (Burmistrz, wzm.)",
        "kategoria": "Stawienie się samo siódm do przysięgi (oczyszczenie)",
        "opis_sprawy": "Stawienie się Sławetnego Jana Szubartowskiego samo siódm z siedmioma współprzysiężnikami (Mikołajem Biegaiem, Maciejem Frugą, Antonim Okoniem, Wojciechem Kozą, Maciejem Bryczkiem, Antonim Szulcińskim i Wojciechem Frankiewiczem) celem oczyszczenia się z zarzutów Burmistrza Szymona Szankiewicza.",
        "transkrypcja": """91v.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Dominicam Cantate Proxima Anno Dni 1747.
Przed tymże Urzędem Osobiscie stanąwszy Sławetny Jan Szubartowski Ławnik Kraśnicki stawił się samo siódm z ludźmi godnymi y przysięgłymi to iest z Ucciwemi Mikołaiem Biegaiem, Macieiem Frugą, Antonim Okoniem, Woiciechem Kozą, Macieiem Bryczkiem, Antonim Szulcińskim y Woiciechem Frankiewiczem gotowy będąc do wykonania przysięgi oczyszczaiącey się z zarzutów od Sławetnego Szymona Szankiewicza Burmistrza Kraśnickiego uczynionych o co Urząd zważywszy gotowość stron y obecność świadków akt ten do ksiąg przyiął.""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "186",
        "pagina": "92",
        "data_rok": "1747 (24–29 V)",
        "osoby_i_podmioty": "Jan Wiatrek (Uczciwy, obdukowany); Tomasz Rachoń (obwiniony); Stanisław Zarobnik (świadek); Antoni Szulciński (wzm.); Jakub Mazarz (świadek, wzm.); Maciej Latoszowicz (wzm.); Szymon Wolak (protestant); Wawrzyniec Jazdzyk (obwiniony); Antoni Tokarczyk (protestant); Tomasz Młynarczyk (obwiniony)",
        "kategoria": "Obdukcja pobicia (J. Wiatrek) / Zeznanie o młocce żyta / Szkoda w pszenicy",
        "opis_sprawy": "Obdukcja Ucc. Jana Wiatrka pobitego przez Tomasza Rachonia; zeznanie Stanisława Zarobnika o młocce żyta A. Szulcińskiego wraz z Jakubem Mazarcem u M. Latoszowicza; protestacja Sz. Wolaka przeciw W. Jazdzykowi o szkodę półkopy w pszenicy; protestacja A. Tokarczyka przeciw T. Młynarczykowi.",
        "transkrypcja": """92.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Dominicam Cantate Proxima Anno Dni 1747.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Jan Wiatrek pokazał rany na głowie y ręce lewey sine y krwią zaszłe zadane sobie przez Ucciwego Tomasza Rachonia o co tenże Wiatrek Solennie protestował się.
Sub Eodem Actu.
Przed tymże Urzędem stanąwszy Ucciwy Stanisław Zarobnik zeznał iż młócił żyto Sławetnego Antoniego Szulcińskiego razem z Jakubem Mazarcem w stodole u Macieia Latoszowicza a tego żyta było kopa y namłócili z niey półtora korca.
Sub Eodem Actu.
Przed tymże Urzędem stanąwszy Ucciwy Szymon Wolak protestował się przeciwko Ucciwemu Wawrzyńcowi Jazdzykowi iż mu bydłem swoim w pszenicy szkodę uczynił na półkopy.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Sanctissimae Trinitatis Proxima Anno Dni 1747.
Przed tymże Urzędem stanąwszy Sławetny Antoni Tokarczyk Solennie protestował się przeciwko Sławetnemu Tomaszowi Młynarczykowi o niesłuszne zatrzymanie gruntu y krzywdę.""",
        "kwoty_podatki": "półtora korca (żyto); półkopy (szkoda w pszenicy)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "187",
        "pagina": "92v",
        "data_rok": "1747 (29 V – 2 VI)",
        "osoby_i_podmioty": "Kazimierz Barankowicz [Kazimierz Młynarski] (Sławetny, aktor); Antoni Tokarczyk (Sławetny, pozwany); Jan Morel (świadek, wzm.); Melany Jakub Matczyński (Imć Ksiądz, Proboszcz Kraśnicki, aktor); Jakub Bielecki (pozwany); Jan Cielej (pozwany); Józef Troyczak (pozwany); Wojciech Troyczak (pozwany); Wawrzyniec Wróbel (ojciec pozwanego, wzm.)",
        "kategoria": "Wyrok o zdechłego wołu (20 zł) / Wypasienie łąki kościelnej za Groblą Grzebienną",
        "opis_sprawy": "Wyrok w sprawie K. Barankowicza przeciw A. Tokarczykowi o zdechłego wołu na dozimowaniu (sąd przysądza 20 zł, przy zdejmowaniu skóry był Jan Morel); początek sprawy ks. Proboszcza Kraśnickiego Melaniego Jakuba Matczyńskiego o wypasienie łąki kościelnej za Groblą Grzebienną przez Jakuba Bieleckiego, Jana Cieleja, Józefa Troyczaka, Wojciecha Troyczaka i syna Wawrzyńca Wróbla.",
        "transkrypcja": """92v.
W sprawie y Akcyi między Sławetnym Kazimierzem Barankowiczem Aktorem A Pozwanym Sławetnym Antonim Tokarczykiem oto ratione wołu na dozimowanie danego który to wół u Pozwanego zdechł a przy zdeymowaniu skóry był Ucciwy Jan Morel Sąd tedy między Stronami sprawę wyrozumiawszy nakazuie Pozwanemu ażeby za tegoż wołu oddał Aktorowi złotych dwadzieścia za niedziel trzy pod winami.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Corporis Christi Proxima Anno Dni 1747.
W sprawie y Akcyi między Przewielebnym IMcią Xiędzem Melanim Jakubem Matczyńskim Proboszczem Kraśnickim Aktorem A Pozwanymi Ucciwemi Jakubem Bieleckim, Janem Cieleiem, Józefem Troyczakiem, Woiciechem Troyczakiem y Synem Wawrzyńca Wróbla oto ratione wypasienia łąki kościelney za Groblą Grzebienną leżącey...""",
        "kwoty_podatki": "20 zł (za wołu)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "188",
        "pagina": "93",
        "data_rok": "1747 (2–9 VI)",
        "osoby_i_podmioty": "Melany Jakub Matczyński (Imć Ksiądz, Proboszcz Kraśnicki, aktor); Jakub Bielecki (pozwany); Jan Cielej (pozwany); Józef Troyczak (pozwany); Wojciech Troyczak (pozwany); Wawrzyniec Wróbel (ojciec pozwanego); Eliasz Moskowicz (Niewierny, winiarz, aktor); Necha Eliaszowa (żona Eliasza, aktorka); Stanisław Bałassa (pozwany); Matyasz Strazniczek (paser, wzm.)",
        "kategoria": "Wyrok za łąkę kościelną / Kradzież owsa w winiarni E. Moskowicza",
        "opis_sprawy": "Wyrok w sprawie ks. Proboszcza M. J. Matczyńskiego o łąkę kościelną za Groblą Grzebienną (po 4 grzywny i 12 zł czynszu, ks. Proboszcz darował więzienie i połowę grzywien); początek sprawy Niewiernego Eliasza Moskowicza i jego żony Nechy przeciw Stanisławowi Bałassie o kradzież owsa z winiarni (wzm. paser Matyasz Strazniczek).",
        "transkrypcja": """93.
Sąd tedy między Stronami sprawę wyrozumiawszy nakazuie Pozwanym aby każdy z nich zapłacił po grzywien cztery y czynszu złotych dwanaście a za wiolencyją więzienie odsiedział wszelako IMć Xiądz Proboszcz z miłosierdzia swego darował im więzienie y połowę grzywien tylko czynsz y drugą połowę oddać maią.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Octavam Corporis Christi Proxima Anno Dni 1747.
W sprawie y Akcyi między Niewiernym Eliaszem Moskowiczem y Nechą Małżonką iego Aktorem A Pozwanym Ucciwym Stanisławem Bałassą oto ratione kradzieży owsa z winiarni Aktorowey który to owies Pozwany kradł y nosił do Matyasza Strazniczka pasera...""",
        "kwoty_podatki": "4 grzywny (od każdego); 12 zł (czynsz)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "189",
        "pagina": "93v",
        "data_rok": "1747 (9 VI)",
        "osoby_i_podmioty": "Eliasz Moskowicz (Niewierny, aktor); Necha Eliaszowa (aktorka); Stanisław Bałassa (pozwany); Matyasz Strazniczek (paser, pozwany); Matyasz Brudniuk (świadek z córką, krzywoprzysięzca); Matyasz Latoszowicz (wzm.)",
        "kategoria": "Wyrok za kradzież owsa (30 zł + 8 grzywien) / Taksa rzeczy Bałassy",
        "opis_sprawy": "Dokończenie sprawy Eliasza i Nechy Moskowiczów przeciw Stanisławowi Bałassie i paserowi Matyaszowi Strazniczkowi (30 zł odszkodowania i 8 grzywien; wzmianka o fałszywym przysięganiu Matyasza Brudniuka z córką oraz Matyasza Latoszowicza); taksa rzeczy Bałassy: żupan (18 zł), jupka (18 zł), kożuch (7 zł), wieprzek (8 zł).",
        "transkrypcja": """93v.
Sąd tedy między Stronami sprawę zważywszy y inkwizycyje wysłuchawszy gdzie się pokazało fałszywe przysięganie Matyasza Brudniuka z córką także y Matyasza Latoszowicza nakazuie Pozwanemu Stanisławowi Bałassie aby Aktorom oddał za skradziony owies złotych trzydzieści a Sądowi grzywien ośm a na zapłacenie tegoż długu rzeczy Pozwanego przez Urząd otaxowane zostały to iest: Żupan za złotych ośmnaście, Jupka za złotych ośmnaście, Kożuch za złotych siedm, Wieprzek za złotych ośm.
Matyasz zaś Strazniczek iako paser ma być karany więzieniem y grzywnami.""",
        "kwoty_podatki": "30 zł (owies); 8 grzywien (sądowi); taksa: 18 zł + 18 zł + 7 zł + 8 zł = 51 zł",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "190",
        "pagina": "94",
        "data_rok": "1747 (10–14 VI)",
        "osoby_i_podmioty": "Tomasz Antoni Zamoyski (Jaśnie Wielmożny Ordynat Zamoyski, wystawca uniwersału); Konwent i Kościółek Ducha Przenayświętszego w Kraśniku (wzm.); Paweł Mularz (aktor); Michał Żołnierz (aktor); Jan Mularz (aktor); Jakub Cieśla (aktor); Grzegorz Pilaszkiewicz (pozwany); Antoni Pilaszkiewicz (brat Grzegorza, pozwany); Józef Radziwił (pozwany)",
        "kategoria": "Uniwersał Ordynata Zamoyskiego (murowanie Kościółka Ducha Św.) / Bójka z mularzami",
        "opis_sprawy": "Wpisanie Uniwersału Ordynata Tomasza Antoniego Zamoyskiego datowanego z Michałowa 10 VI 1747 r., wzywającego wsie parafii kraśnickiej do zwózki kamienia na murowanie nowego Kościółka Ducha Przenayświętszego w Kraśniku; początek sprawy mularzy (Pawła Mularza, Michała Żołnierza, Jana Mularza, Jakuba Cieśli) przeciw braciom Grzegorzowi i Antoniemu Pilaszkiewiczom oraz Józefowi Radziwiłowi o pobicie w gospodzie.",
        "transkrypcja": """94.
Uniwersał Jaśnie Wielmożnego IMci Pana Tomasza Antoniego Zamoyskiego Ordynata na Zamościu.
Tomasz Antoni na Zamościu Zamoyski Ordynat etc. Wszem wobec y każdemu z osobna komu o tym wiedzieć należy osobliwie zaś Poddanym Wszystkim Parafii Kraśnickiey wiadomo czynię iż gdy z woli Bożey na chwałę Imienia Jego Przenayświętszego nowy Kościółek pod tytułem Ducha Przenayświętszego w Mieście moim Kraśniku murować się zaczyna przeto rozkazuię ażeby wsie wszystkie do teyże parafii należące kamień na toż murowanie bez żadney wymówki zwoziły pod surową karą Zamkową. Dan w Michałowie Dnia 10 Junii Anno Domini 1747.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Dominicam Tertiam post Pentecosten Proxima Anno Dni 1747.
W sprawie y Akcyi między Ucciwemi Pawłem Mularzem, Michałem Żołnierzem, Janem Mularzem y Jakubem Cieślą Aktorami A Pozwanymi Ucciwemi Grzegorzem y Antonim Pilaszkiewiczami Bracią rodzonymi oraz Józefem Radziwiłem oto ratione pobicia w gospodzie y rozdarcia kiereie y rękawa...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "191",
        "pagina": "94v",
        "data_rok": "1747 (14 VI)",
        "osoby_i_podmioty": "Paweł Mularz (aktor); Michał Żołnierz (aktor); Jan Mularz (aktor); Jakub Cieśla (aktor); Grzegorz Pilaszkiewicz (pozwany); Antoni Pilaszkiewicz (pozwany); Józef Radziwił (pozwany); Antoni Okoń (świadek); Franciszek Barankowicz (świadek)",
        "kategoria": "Inkwizycje w sprawie bójki z mularzami",
        "opis_sprawy": "Ciąg dalszy sprawy bójki mularzy z braćmi Pilaszkiewiczami i J. Radziwiłem: przesłuchanie świadków Antoniego Okonia i Franciszka Barankowicza o okolicznościach zajścia w gospodzie oraz rozerwania kierei i rękawa.",
        "transkrypcja": """94v.
Inkwizycyja z Strony Aktorów Pawła Mularza y towarzyszy wysłuchana.
Pierwszy świadek Ucciwy Antoni Okoń przysięgły zeznał pod sumieniem iż był w gospodzie kiedy Grzegorz y Antoni Pilaszkiewiczowie z Józefem Radziwiłem wszczęli zwadę z Mularzami y widział iako Grzegorz Pilaszkiewicz porwał Pawła Mularza za kiereię y rękaw mu rozdarł a potym bili się aż ich ludzie rozbronili.
Drugi świadek Ucciwy Franciszek Barankowicz przysięgły zeznał pod sumieniem iż widział w teyże gospodzie kiedy Pozwani napadli na Mularzów y Cieślę y bez przyczyny ich szarpali y bili.""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "192",
        "pagina": "95",
        "data_rok": "1747 (14–19 VI)",
        "osoby_i_podmioty": "Paweł Mularz (aktor); Jan Mularz (aktor); Imć Pan Kolumbani (Architekt, wzm.); Grzegorz Pilaszkiewicz (pozwany); Antoni Pilaszkiewicz (pozwany); Józef Radziwił (pozwany); Jan Szubartowski (Sławetny, aktor); Wojciech Szubartowski (brat Jana, aktor); Tomasz Szubartowski (nieboszczyk brat, wzm.); Adam Szubartowski (brat, pozwany)",
        "kategoria": "Wyrok w bójce mularzy (odesłanie do architekta Kolumbaniego) / Spór spadkowy Szubartowskich",
        "opis_sprawy": "Wyrok w sprawie bójki mularzy z braćmi Pilaszkiewiczami i J. Radziwiłem (sprawę Jana Mularza sąd odsyła do IM Pana Kolumbaniego Architekta); początek procesu spadkowego Jana i Wojciecha Szubartowskich przeciw bratu Adamowi Szubartowskiemu o majątek po rodzicach i nieboszczyku bracie Tomaszu.",
        "transkrypcja": """95.
Sąd tedy między Stronami sprawę y inkwizycyje wyrozumiawszy nakazuie Pozwanym Grzegorzowi y Antoniemu Pilaszkiewiczom oraz Józefowi Radziwiłowi ażeby za rozdarcie kiereie y pobicie zapłacili Aktorom złotych dziesięć y Sądowi grzywien cztery, co zaś do osoby Jana Mularza tę sprawę Sąd odsyła do IMci Pana Kolumbaniego Architekta iako jego zwierzchności.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Quartam post Pentecosten Proxima Anno Dni 1747.
W sprawie y Akcyi między Sławetnemi Janem y Woiciechem Szubartowskiemi Bracią Aktorami A Pozwanym Sławetnym Adamem Szubartowskim Bratem ich rodzonym oto ratione działu maiątku po rodzicach y po nieboszczyku bracie Tomaszu Szubartowskim to iest chałupy, stodoły, chlewów, koni, krów, trzydziestu ulów pszczół y narzędzi żelaznych które to wszystko Pozwany sam trzyma y używa...""",
        "kwoty_podatki": "10 zł (nawiązka mularzom); 4 grzywny (sądowi); 30 ulów (majątek Szubartowskich)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "193",
        "pagina": "95v",
        "data_rok": "1747 (19–21 VI)",
        "osoby_i_podmioty": "Jan Szubartowski (Sławetny, aktor); Wojciech Szubartowski (Sławetny, aktor); Adam Szubartowski (Sławetny, pozwany, apelujący); Imć Pan Komisarz (wzm.); Marcin Pawlas (pracowity ze wsi Suchyni, rezygnujący); Wawrzyniec Wiatrek (wuj M. Pawlasa, nieboszczyk, wzm.); Paweł Bieniek (Uczciwy, nabywca); Jadwiga Bieńkowa (żona Pawła, nabywczyni)",
        "kategoria": "Wyrok spadkowy Szubartowskich (po 50 zł) / Rezygnacja ze spadku (Suchynia, 50 zł)",
        "opis_sprawy": "Dokończenie sprawy spadkowej Szubartowskich: wyliczenie 295 zł wydatków Adama Szubartowskiego, nakaz spłaty po 50 zł każdemu z braci (Janowi i Wojciechowi) po św. Kilianie (apelacja Adama do Komisarza); początek rezygnacji pracowitego Marcina Pawlasa ze wsi Suchyni za 50 zł ze spadku po wuju Wawrzyńcu Wiatrku na rzecz Pawła Bieńka i żony jego Jadwigi.",
        "transkrypcja": """95v.
Pozwany zaś Adam Szubartowski pokazał regestr wydatków swoich na dwieście dziewięćdziesiąt y pięć złotych Sąd tedy rachunki zważywszy nakazuie Pozwanemu ażeby każdemu z Braci swoich to iest Janowi y Woiciechowi oddał po złotych pięćdziesiąt po Świętym Kilianie pod winami Zamkowemi. Tym Dekretem Strona Pozwana nie kontentowała się ale appellowała do Wielmożnego IMci Pana Kommissarza.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sancti Joannis Baptistae Proxima Anno Dni 1747.
Przed tymże Urzędem Osobiscie stanąwszy Pracowity Marcin Pawlas ze wsi Suchyni zdrowy będąc na ciele y umyśle dobrowolnie zeznał iż za sumę złotych pięćdziesiąt wziętą y odebraną od Ucciwych Pawła Bieńka y Jadwigi Małżonków zrzeka się y rezygnuie wszelkiego prawa swego spadkowego po nieboszczyku wuiu swoim Wawrzyńcu Wiatrku...""",
        "kwoty_podatki": "295 zł (wydatki Adama); po 50 zł (spłata braci); 50 zł (rezygnacja Pawlasa)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "194",
        "pagina": "96",
        "data_rok": "1747 (21–26 VI)",
        "osoby_i_podmioty": "Marcin Pawlas (ze wsi Suchyni, podpis krzyżem); Paweł Bieniek (Uczciwy); Jadwiga Bieńkowa (żona Pawła); Bartłomiej Zdyb (kompromisujący); Marcin Zdyb (kompromisujący); Szymon Jerszowski (kompromisujący); Antoni Troyczak (kompromisujący)",
        "kategoria": "Dokończenie rezygnacji (znak krzyża) / Kompromis o kopaninę na lesie",
        "opis_sprawy": "Dokończenie rezygnacji Marcina Pawlasa na rzecz Pawła i Jadwigi Bieńków (podpis znakiem krzyża '+'); kompromis w sprawie kopaniny na lesie między Bartłomiejem i Marcinem Zdybiami a Szymonem Jerszowskim i Antonim Troyczakiem.",
        "transkrypcja": """96.
na wieczność pomienionym Pawłowi Bieńkowi y Jadwidze Małżonkom y ich sukcesorom, na co ponieważ pisać nie umie znak krzyża Świętego ręką własną położył + Marcin Pawlas.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Festum Sancti Joannis Baptistae Proxima Anno Dni 1747.
Komplanacyja y Kompromiss między Ucciwemi Bartłomieiem y Marcinem Zdybiami z iedney a Sławetnym Szymonem Jerszowskim y Antonim Troyczakiem z drugiey strony o kopaninę na lesie zawarty w ten sposób że Antoni Troyczak ma dać Bartłomiejowi Zdybiowi złotych cztery za jego koszt y fatygę a Marcin Zdyb ma swoię kwaterę spokojnie orać y zbierać pod zakładem dziesięciu grzywien.""",
        "kwoty_podatki": "4 zł (Troyczak Zdybiowi); 10 grzywien (zakład)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "195",
        "pagina": "96v",
        "data_rok": "1747 (26–28 VI)",
        "osoby_i_podmioty": "Sema Sapszynowa [Sema Sapszyna] (Niewierna, aktorka); Wawrzyniec Wróbel (pozwany); Pan Strzygowski (aktor); Katarzyna Kępina (pozwana); Piotrowa Potokowiczowa (córka jej wzm.); Józef Gęska (Uczciwy, poszkodowany); Bartłomiej Rzadkowski (parobek jego obwiniony); Antoni Pyrzyczek (obwiniony)",
        "kategoria": "Wyrok o 11 trąb drzewa / Spór o koraliki / Wizja 19 snopów owsa",
        "opis_sprawy": "Wyrok w sprawie Niewiernej Semy Sapszynowej przeciw Wawrzyńcowi Wróblowi o 11 trąb tartego drzewa; sprawa Pana Strzygowskiego przeciw Katarzynie Kępinie o koraliki córki kupione u córki Piotrowej Potokowiczowej; wizja 19 snopów owsa Józefa Gęski (szkoda przypisana parobkowi Bartłomieja Rzadkowskiego i Pyrzyczkowi).",
        "transkrypcja": """96v.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sancti Joannis Baptistae Proxima Anno Dni 1747.
W sprawie y Akcyi między Niewierną Semą Sapszynową Aktorką A Pozwanym Ucciwym Wawrzyńcem Wróblem oto ratione iedenastu trąb tartego drzewa Sąd nakazuie Pozwanemu aby za niedziel dwie to drzewo albo wartość iego Aktorce oddał.
Sub Eodem Actu.
W sprawie między Panem Strzygowskim Aktorem A Pozwaną Ucciwą Katarzyną Kępiną oto ratione koralików córki Aktorowey które to koraliki Pozwana kupiła u córki Piotrowey Potokowiczowey Sąd nakazuie Pozwaney aby te koraliki Panu Strzygowskiemu powróciła a swoiey szkody u Piotrowey Potokowiczowey dochodziła.
Sub Eodem Actu.
Wizya szkody w owsie Ucciwego Józefa Gęski na dziewiętnastu snopach przez Urząd uczyniona którą to szkodę uczynił parobek Ucciwego Bartłomieia Rzadkowskiego z Pyrzyczkiem.""",
        "kwoty_podatki": "11 trąb tartego drzewa; 19 snopów owsa",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "196",
        "pagina": "97",
        "data_rok": "1747 (30 VI)",
        "osoby_i_podmioty": "Józef Szymkowski (Imć Ksiądz, Kanonik Regularny Lateraneński, Przeor Konwentu Kraśnickiego, instygator); Icek Eliaszowicz (Niewierny, cerulik, obywatel kraśnicki, świadek); Lewek Szymonowicz (Niewierny, krawiec, obywatel kraśnicki, świadek); Szłama (Niewierny, syn Głuchego Żyda, obwiniony); Głuchy Żyd (ojciec Szłamy, wzm.); Wulw (Niewierny, krawiec, wzm.); Jan Wiatrek (Uczciwy, aktor); Tomasz Rachoń (Uczciwy, pozwany); Bartłomiej Zdyb (Uczciwy, aktor); Marcin Zdyb (Uczciwy, aktor); Szymon Jerszowski (Sławetny, pozwany); Antoni Troyczak (wzm.)",
        "kategoria": "Inkwizycja o kaftan z habitu sukiennego / Pretensje Wiatrka z Rachoniem / Złamana komplanacja Zdybów",
        "opis_sprawy": "Inkwizycja na instancję Przeora ks. J. Szymkowskiego w sprawie kaftana zrobionego z dobrego sukna falendyszowego (habitu sukiennego), który Szłama syn Głuchego Żyda kupił u krawca Wulwa (zeznania cerulika Icka Eliaszowicza i krawca Lewka Szymonowicza); nakaz spisania pretensji J. Wiatrka z T. Rachoniem przed dwoma ludźmi; początek sprawy B. i M. Zdybów przeciw Sz. Jerszowskiemu o niewykonanie komplanacji z A. Troyczakiem.",
        "transkrypcja": """97.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta in Crastino post Festum Sanctorum Petri et Pauli Apostolorum Proxima Anno Dni 1747.
Na Instancyą IMci Xsiędza Józefa Szymkowskiego Kanonika Regularnego Lateraneńskiego Przeora Konwentu Kraśnickiego Wysłuchana iest Inkwizycyja Aktorey Inkwizycyi sequitur tenor talis
Stanąwszy personaliter przed wyżey pomienionym Urzędem Niewierni Icek Eliaszowicz Cerulik y Lewek Szymonowicz Krawiec Obywatele Kraśniccy zeznali że o tym dobrze wiemy iako kupił kaftan zrobiony z habitu sukiennego Niewierny Szłama syn Głuchego Żyda y w nim dotychczas chodzi, któren kaftan przedał mu Wulw krawiec po wziąwszy z wyżey pomienionych dobrą relacyją ale dla lepszego dokumentu posłał Sąd po tegoż Szłamę y stanął na rozkaz Sądowy w tymże samym kaftanie któren był oglądany ze sukna dobrego falendyszowego y gatunku y powiedział tenże pomieniony Szłama że go kupił u Wulwa krawca.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Janem Wiatrkiem Aktorem sprawy A Pozwanym Ucciwym Tomaszem Rachoniem oto ratione rożnych pretensyi dość bić maiących których Sądowi na ich mowy wyrozumieć nie można. Zaczyn Sąd nakazuie Stronom aby sobie swoie pretensye do siebie maiące każwali sobie piśmem wyterminować y na te opisane pretensye aby wzięli sobie po dwóch Ludzi przed któremi Ludźmi aby te pretensye do wyrozumienia podali którzy ludzie maią tę moc miedź aby ich w tychże pretensyach uspokoili, a inquantum by zaś niedoszły konte Strony przyjacielską komplanacyą, maią Strony wolne prawo z sobą w Sądzie.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwemi Bartłomiejem y Marcinem Zdybiami Aktorami sprawy A Pozwanym Sławetnym Szymonem Jerszowskim oto ratione nieuczynienia zadość według komplanacyi w którey iest nakazano aby Pozwany dał z Antonim Troyczakiem Złotych cztery Bartłomiejowi Zdybiowi za iego koszta niewinne do których go niewinnie przyprowadzili przez to że mu kopaninę poładaną połomną gwałtownym sposobem bez iego wiadomości wydarli y swoią tatarkę zasiali, co iusz Antoni Troyczak...""",
        "kwoty_podatki": "4 zł (Zdybowi)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "197",
        "pagina": "97v",
        "data_rok": "1747 (30 VI)",
        "osoby_i_podmioty": "Antoni Troyczak (wzm.); Bartłomiej Zdyb (aktor); Marcin Zdyb (aktor); Szymon Jerszowski (Sławetny, pozwany); Franciszek Kosidło (Sławetny, aktor); Kazimierz Pilaszkiewicz (Uczciwy, pozwany i syn jego)",
        "kategoria": "Wyrok o kopaninę i wiolencję / Sprawa o młot i szynę żelaza (Kosidło vs Pilaszkiewicz)",
        "opis_sprawy": "Dokończenie wyroku między B. i M. Zdybiami a Sz. Jerszowskim (pozwany ma dać 2 zł i 3 racy albo z Troyczakiem 4 zł, sądowi grzywna jedna za wiolencję, a Marcin Zdyb ma odorać swoje stajko na kwaterze Jerszowskiego); wyrok w sprawie F. Kosidły przeciw K. Pilaszkiewiczowi i jego synowi o zabranie młota i szyny żelaza za 20 gr (więzienie i grzywna synowi, 1 zł zwrotu przez aktora za konszachty z młodymi).",
        "transkrypcja": """97v.
komplanacyi uspokoił a Pozwany uspokoić nie chce tym się ekskuzuiąc że tylko iedną kwaterę zasiał a Antoni Troyczak zasiał kwater trzy. Także inkategoria zaszła od Pozwanego do Sądu że on półtrzeciey kwatery poorał y miał y z tych półtrzecich kwater iednę kwaterę wysypał tylko zasiać. A że tenże Pozwany przed Sądem powiedział że to za pozwoleniem Marcina Zdybia poorał czego Marcin Zdyb nieprzyznaie mówiąc iżem kto o przytomnych powiedział alem mu nie kazał swego pola orać Sąd między stronami sprawy wyrozumiawszy nakazuie stosuiąc się do komplanacyi w którey nakazano dać Zdybiom Zło: 4 z Troyczakiem więc ażeby dał Pozwany Zło: 2 y trzy racy choć lubo Troyczak więcey tey kopaniny zasiał ale że Pozwany był motorem do siania y odebrania teyże kopaniny za wiolencyą że się ważył bez Urzędnego pozwolenia odbierać za to ma dać Sądowi Grzywnę iednę. Marcinowi zaś Zdybiowi Sąd nakazuie lubo by się nie kazało odorywać ale unikaiąc obrazy Pana Boga ażeby odorał Marcin Zdyb troie staiek kwaterowych na kwaterze Szymona Jerszowskiego.
Sub Eodem Actu.
W sprawie y Akcyi między Sławetnym Franciszkiem Kosidłem Aktorem A Pozwanym Ucciwym Kazimierzem Pilaszkiewiczem oto ratione którego krowy wziął Aktor od syna Pozwanego na proso którym prosięciem nie kontentuiąc się gdyże mu ociec nie pozwolił dla szkody ludzkiey y dla chatału, według powieści tegoż syna Pozwanego że iakoby się miał upominać Aktorowi o złoty a Aktor mu nie chciał oddać ieszcze go beśtał. Zaczyn bez rozkazu Oycowskiego poszedłszy syn Pozwanego do Chałupy Aktorowie złodzieyskim sposobem wziął młot a Aktor sobie zakłada 20 gr w ten czas y szynę żelaza wziął Sąd między stronami sprawy wyrozumiawszy uważaiąc Aktorową w tym wielką krzywdę y szkodę że przez niemały czas nie miał czym robić za którą szkodę ma więzienie zasiąść Syn Pozwanego za wiolencyą ma dać Sądowi grzywnę iednę. Ten zaś złoty Aktor ma oddać Pozwanego Synowi za to że niepowinien konszachtów czynić z ludźmi młodemi bez wiadomości Oycowskiey a że zaś z Inkwizycyi pokazało się że syn Pozwanego na ten czas tylko w koszuli był y nie niósł nic tylko młot ieden na ramieniu zaczyn wolny od napaści tey szyny.""",
        "kwoty_podatki": "2 zł (Jerszowski); 1 grzywna (sądowi); 20 gr / 1 zł (Kosidło/Pilaszkiewicz); 1 grzywna (sądowi)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "198",
        "pagina": "98",
        "data_rok": "1747 (3–7 VII)",
        "osoby_i_podmioty": "Józef Szymkowski (Imć Ksiądz, Kanonik Regularny Lateraneński, Przeor Konwentu Kraśnickiego, prezentujący); Pisarz Miejski (Szlachetny, wzm.); Surowiak (pracowity na Piasku, wzm.); Szymon Mayzałek (Sławetny, Wójt Kraśnicki, świadek); Pan Dąbrowski (kupiec józefowski, wzm.); Pan Ziobrowski (kupiec józefowski, wzm.); Antoni (zacnie Sławetny, Wójt Józefowski, wzm.); Józef Gęska (Uczciwy, aktor); Antoni Pyrzyczek (parobek Bartłomieja Rzadkowskiego, pozwany); Bartłomiej Rzadkowski (Uczciwy, gospodarz pozwanego, wzm.); Stanisław Mleczko (pracowity ze wsi Jędrzychowa, kupiec z obrusami); Jakub Matecki (pracowity ze wsi Jędrzychowa, kupiec z obrusami); Józef Matecki (pracowity ze wsi Jędrzychowa, kupiec z obrusami); Pan Czerny (Jaśnie Wielmożny Imć, Kasztelan Wojnicki, wzm.)",
        "kategoria": "Prezentacja dwóch wieprzów (Józefów) / Wypasienie trawy (Gęska vs Pyrzyczek) / Kupcy z obrusami z Jędrzychowa",
        "opis_sprawy": "Prezentacja przez Przeora ks. J. Szymkowskiego dwóch wieprzów kupionych u Pisarza Miejskiego (19 zł) i Surowiaka na Piasku (21 zł 15 gr) w związku z przepędzonymi wieprzami i oświadczenie w Józefowie przed wójtem Antonim oraz kupcami Dąbrowskim i Ziobrowskim (w asyście wójta kraśnickiego Sz. Mayzałka); wyrok J. Gęski przeciw A. Pyrzyczkowi parobkowi B. Rzadkowskiego o wypasienie trawy w dole (przysięga aktora i grzywna); początek relacji kupców z obrusami z Jędrzychowa (S. Mleczko, J. Matecki, J. Matecki) poddanych Kasztelana Wojnickiego P. Czernego.",
        "transkrypcja": """98.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda in Crastino post Festum Visitationis Gloriosissimae Mariae Virginis Proxima Anno Dni 1747.
Przed tymże Urzędem personaliter stanąwszy IMć Xiądz Józef Szymkowski Kanonik Regularny Lateraneński Przeor Konwentu Kraśnickiego prezentował Wieprzów dwóch iednego siwego a drugiego pstrożółtego które kupne są w Mieście Kraśniku ieden u Slachetnego Pisarza Mieyskiego za Złotych Dziewiętnaście a drugi na Piasku u pracowitego Surowiaka za Złotych Dwadzieścia ieden y groszy pietnaście które to kupne wzięte są za przeięte kilkuset wieprzów zimy przepędzonych odebrane przeięte na co pomieniony IMć Xiądz Przeor umyślnie poiechawszy do Miasta Józefowa z Sławetnym Szymonem Mayzałkiem Woytem Kraśnickim oświadczył się przed tymże dwiema kupcami sprawiedliwości z Panów Dąbrowskiego y Ziobrowskiego kupców Józefowskich u zacnie Sławetnego Antoniego Woyta Józefowskiego.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Visitationis Beatissimae Mariae Virginis Proxima Anno Dni 1747.
W sprawie y Akcyi między Ucciwym Józefem Gęską Aktorem A Pozwanym Antonim Pyrzyczkiem Parobkiem Ucciwego Bartłomieia Rzadkowskiego ratione wypasienia trawy w dole u Gęski któremu wypasieniu dwie... Aktor Pozwanemu y zabiera się Aktor sumieniem poprawić iako nie kto inny tego iest uczynił tylko Pozwany a ponieważ Pozwany do tego wypasienia nie chce się przyznać y zapiera a do tego że świadka takowego nie ma aby przed Sądem zeznał dla informacyi Zaczyn Sąd nakazuie Aktorowi aby się z Sumieniem dobrze pomiarkował a pomiarkowawszy się w piątek przyszły do Juramentu stawał tak że Pozwanemu Sąd nakazuie aby poszedł na wieśnienie z którego nie wyjdzie póki się nie zaręczy iako powinien będzie tę szkodę zapłacić na co Aktor przysięże także y Sądowi grzywnę iednę za porwanie się do łba.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Visitationis Beatissimae Mariae Virginis Proxima Anno Dni 1747.
Przed tymże Urzędem personaliter stanąwszy pracowici Stanisław Mleczko, Jakub Matecki, Józef Matecki ze Wsi Jendrychowa JW IMci Pana Czernego Kasztelana Woynickiego, kupcy z obrusami którzy zastawszy...""",
        "kwoty_podatki": "19 zł i 21 zł 15 gr (dwa wieprze); 1 grzywna (sądowi)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "199",
        "pagina": "98v",
        "data_rok": "1747 (7–10 VII)",
        "osoby_i_podmioty": "Stanisław Mleczko (kupiec z Jędrzychowa); Jakub Matecki (kupiec z Jędrzychowa); Józef Matecki (kupiec z Jędrzychowa); Jakub Stachowicz (pracowity ze wsi Jędrzychowa, kupiec z obrusami); Kazimierz Barankowicz (Sławetny); Antoni Pilaszkiewicz (Sławetny); Józef Sadowski (świadek, wzm.); Bąbiński (quondam, wzm.); Franciszek Pikulski (Imć Ksiądz, Proboszcz Kościoła Ducha Przenayświętszego w Urzędowie, protestant); Bartłomiej Chudy (Sławetny, Urzędnik Miasta Urzędowa, protestant); Walenty Gruchalski (Sławetny, Urzędnik Miasta Urzędowa, protestant); Bartłomiej Kozaczek (syn Starego Kozaczka ze wsi Blinowa, obwiniony); Stary Kozaczek (ze wsi Blinowa, ojciec Bartłomieja, wzm.)",
        "kategoria": "Odbiór towaru płóciennego (Jędrzychów) / Dylacja o ogród Bąbińskiego / Tumult w Blinowie (ks. Pikulski i Urzędnicy Urzędowscy)",
        "opis_sprawy": "Dokończenie relacji kupców z Jędrzychowa o odebraniu w Kraśniku od Jakuba Stachowicza powierzonego mu towaru (125 łokci szerokich ręczników, 114 łokci wąskich, 39 łokci serwet przeworskich, 14 łokci swojej roboty, 52 łokci ćwielichu przeworskiego, 30,5 łokcia obrusów lepszych, 1 fałszywy czerwony złoty, stary obrusek); dylacja K. Barankowicza z A. Pilaszkiewiczem o ogród Bąbińskiego (do powrotu J. Sadowskiego); początek protestacji ks. Franciszka Pikulskiego Proboszcza z Urzędowa oraz urzędników urzędowskich Bartłomieja Chudego i Walentego Gruchalskiego przeciw Bartłomiejowi synowi Starego Kozaczka ze wsi Blinowa z pomocnikami o ciężkie pobicie kijmi.",
        "transkrypcja": """98v.
w Mieście Kraśniku z teyże Wsi Jendrychowa pracowitego Jakuba Stachowicza kupca z obrusami który poszedł z towarem od Niedziel kilkudziesiąt z towarem tak z Pańskim iako Ludzkim y swoim przy nim zastali y każdą sztukę przemierzali Szerokich ręczników łokci Sto dwadzieścia pięć, Wąskich ręczników Sto Czternaście łokci, Przeworskich serwet łokci Trzydzieści dziewięć, Swoiey roboty serwet łokci Czternaście, Ćwielichu Przeworskiego łokci Pięćdziesiąt dwa, Obrusów lepszych łokci Trzydzieści y pół łokcia, Pieniędzy Czerwony Złoty ieden ale fałsz w nim, Obrusek stary co w ten towar uwinięto. Te wyżey wyrażone Towary odebrali wyżey wyrażeni Kupcy z Jendrychowa.
Sub Eodem Actu.
Między Sławetnemi Kazimierzem Barankowiczem y Antonim Pilaszkiewiczem daie Sąd dylacyją do Piątku przyszłego ratione Ogrodu quondam Bąbińskiego o którym naylepiey wie Józef Sadowski który za powrotem swoim powinien będzie zeznać.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sanctae Margarithae Virginis et Martyris Proxima Anno Dni 1747.
Przed tymże Urzędem y Aktami Ninieyszemi Wy. Z. Przysięgłemi Kraśnickiemi Osobiscie stanąwszy IMć Xiądz Franciszek Pikulski Proboszcz Kościoła Ducha Przenayświętszego w Mieście Urzędowie y Sławetni Bartłomiej Chudy y Walenty Gruchalski Urzędnicy Miasta Urzędowa Solennie z Wielkim żalem protestowali się przeciw Pracowitemu ze Wsi Blinowa Syn Starego Kozaczka Imieniem nazwany Bartłomiey z pomocnikami swemi który naypierwszy był motorem do bicia o to że bez dania okazyi ciężkie pobicie kijmi y poranienie otrzymali, których to pomienionych Panów Urzędnych Miasta Urzędowa takowa Obdukcyja: Naprzód Pan Bartłomiej Chudy pokazał takowe rany Oko lewe sine y krwią zaszłe y na plecach usilnie że kijmi stłuczony, Pan Walenty Gruchalski pokazał takowe rany...""",
        "kwoty_podatki": "125 + 114 + 39 + 14 + 52 + 30,5 łokcia płócien/obrusów; 1 fałszywy czerwony złoty",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "200",
        "pagina": "99",
        "data_rok": "1747 (10–12 VII)",
        "osoby_i_podmioty": "Walenty Gruchalski (Urzędnik Miasta Urzędowa, obdukowany); Bartłomiej Chudy (Urzędnik Miasta Urzędowa, wzm.); Piotr Kowalowski (parobek Bartłomieja Chudego, obdukowany); Franciszek Pikulski (Imć Ksiądz, Proboszcz Kościoła Ducha Św. w Urzędowie, obdukowany); Jan Przechurski (Uczciwy, manifestant); Mikołaj Okoń (Sławetny, Deputat Trybunału Zamoyskiego, obwiniony); Sobołczyńska (Szlachetna żona M. Okonia, wzm.); Posoniakowie (wzm.)",
        "kategoria": "Obdukcja pobicia ks. Pikulskiego i mieszczan urzędowskich / Manifestacja J. Przechurskiego przeciw M. Okoniowi",
        "opis_sprawy": "Dokończenie obdukcji ran Walentego Gruchalskiego, parobka Piotra Kowalowskiego oraz ks. Franciszka Pikulskiego (szarpanego i bitego kijem po plecach, gdy bronił mieszczan urzędowskich, ku zgorszeniu nacji chrześcijańskiej i żydowskiej); manifestacja Uczciwego Jana Przechurskiego przeciw Sławetnemu Mikołajowi Okoniowi Deputatowi Trybunału Zamoyskiego o zadanie mu złodziejstwa czerwonych złotych i groźbę aresztu rzemiosła szewskiego; początek wpisu z 12 VII 1747 r.",
        "transkrypcja": """99.
na wierzchu głowy rana na członek długa, na iagodzie lewey raz siny y krwią zaszły na półtora członka, na policzku y pod policzkiem drapanie, na plecach razów pięć sinych y krwią zaszłych, między piersiami y ręką prawą spuchnięcie w palce cztery sine napuchłe y krwią zaszłe. Piotrowi Kowalowskiemu Parobkowi Sławetnego Bartłomieja Chudego są takowe razy zadane y prezentowane przed Sądem: Oko prawe sine y krwią zaszłe, na nosie drap, na łopatkach y plecach razów pięć sinych y krwią zaszłych. Przy którym tumulcie broniący IMć Xiądz Pikulski perswadował tymże ludziom dla Boga ażeby niewinnym Panom Mieszczanom dali pokóy y ich nie poniewierali którzy partyzancy nie tylko nie słuchali ale y owszem nie respektuiąc na Charakter y Powagę Kapłańską tegoż IMci Xiędza Pikulskiego Proboszcza Świętego Ducha Urzędowskiego szarpali y kijem mu się czyli pałką dostało po plecach razy kilka iak bronił Panów Mieszczan Urzędowskich. Które pobicie y poniewieranie tak IMci Xiędza Pikulskiego iako y Panów Mieszczan Urzędowskich z Wielkim zgorszeniem tak Wielu Ludzi Nacyi Chrześcijańskiey iak y Żydowskiey widziało. O co iterum atque iterum pomienieni Ich MM Panowie Protestani protestuią się.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Tertia ante Festum Sanctae Margarithae Virginis et Martyris Proxima Anno Dni 1747.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Jan Przechurski Solennie z Wielkim żalem Manifestował się przeciw Sławetnemu Mikołajowi Okoniowi Deputatowi Trybunału Zamoyskiego który Manifestantowi zadał złodzieystwo o Czerwone Złote że pokradł y Małżonce swoiey Szlachetney Sobołczyńskiey y to mówił Małżonce Manifestantowey a Córce swoiey że iakom cię wniwecz obrócił z Posoniakami tak y teraz powtórnie wniwecz obrócę. Na co Manifestant ma świadectwo iako nie w iednym mieyscu mówił o które zadanie cały kunszt Szewskiego chce Manifestantowi rzemiosło zaaresztować y grad zabrać dotąd póki z tego się nie oczyści.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sanctae Margarithae Virginis et Martyris Proxima Anno Dni 1747.
Przed tymże Urzędem y Aktami Ninieyszemi Wy. Z. Przysięgłemi Kraśni...""",
        "kwoty_podatki": "Czerwone złote (rzekoma kradzież)",
        "link_swa": SWA_LINK
    }
]

all_records = part7_records + part8_records
with open("/home/ubuntu/workspace/Gen/main_data_j32_part8.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j32_part8.json: {len(all_records)} rekordów (part7={len(part7_records)}, part8={len(part8_records)})")
