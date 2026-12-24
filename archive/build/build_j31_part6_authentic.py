#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 6 Jednostki 31 (skany 126-150 z 497, pag. 61-73, rok 1740).
Łączy rekordy Partii 1-5 (#1-#125) z nowymi rekordami (#126-#150) do main_data_j31_part6.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part5.json", "r", encoding="utf-8") as f:
    part5 = json.load(f)

records_part6 = [
    {
        "nr_skanu": "126",
        "pagina": "pag. 61",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Stanisław Bałassa (Uczciwy, świadek); Grzegorz Janczorek (Uczciwy, świadek); "
            "Paweł Czapliński (Uczciwy, aktor); Marcin Latosiewicz (Uczciwy, pozwany)"
        ),
        "kategoria": "Inkwizycja / Dekret o pobicie",
        "opis_sprawy": "Dwa wpisy z 27 maja 1740 r.: 1) dokończenie inkwizycji na instancję Pawła Czaplińskiego — dokończenie zeznań Stanisława Bałassy oraz zeznanie 2. świadka Grzegorza Janczorka o pobiciu Czaplińskiego przez Marcina Latosiewicza i groźbie ('zabiję y dam Zło: 100 za niego'); 2) początek dekretu w sprawie Pawła Czaplińskiego przeciw Marcinowi Latosiewiczowi — pozwany ma dać aktorowi 3 zł za ból i koszta, sądowi 2 grzywny, a z grożonych 100 zł za zabicie ma dać grzywnę do Kaplicy Matki Najświętszej Różańcowej i siedzieć w więzieniu do przeproszenia (dokończenie na pag. 61v).",
        "kwoty_i_podatki": "3 zł dla P. Czaplińskiego; 2 grzywny sądowi; 1 grzywna do Kaplicy Różańcowej",
        "transkrypcja": (
            "61.\n"
            "...mówił żem widział kiedym przybiegł Czaplińskiego już poranionego a przy nim się braciami wycinali tego nie wiem czy się któremu co dostało, potym przybiegłszy do nich wyłączyłem Marcinowi Latosowiczowi bronę y nie dałem się im bić, tom słyszał od Latosowicza że mówił na Czaplińskiego że go zabiję y dam Zło: 100 za niego.\n"
            "2dus Testis Uczciwy Grzegorz Janczorek tacto pectore recognovit żeśmy siedzieli obadwa z Czaplińskim na kłodzie wozowey przybiegł Marcin Latoszewicz y do niego rzekł nawet nie włożył drew pod pieczywo, na to mu odpowiedział że już wczora nie iadłem y dziś mało aby mnie nie widzisz ani mi dasz w tym przyskoczywszy do niego dał mu w gębę y za czuprynę pochwyciwszy o ziemię uderzył y kołaczem ku ziemi począł bić, iano skoczywszy zerwałem go za niego, potym Czapliński uciekł do izby a Marcin za nim pobiegł co się tam w izbie działo tegom nie widział, y nie poszedłem więcey bronić gdyż mnie Marcin począł ciężko konfundować y szkalować.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwym Pawłem Czaplińskim Aktorem Sprawy a Pozwanym Uczciwym Marcinem Latosiewiczem ato ratione pobicia Aktora iako się z Obdukcyj Aktorowey Urzędnie widzianey pokazało tudzież y z świadectwa Inkwizycyi wysłuchaney. Sąd między Stronami tey Sprawy przesłuchawszy y z Inkwizycyi wyrozumiawszy ponieważ się pokazało na Pozwanego że Aktora niewinnego bił nie dawszy okazyi żadney pozwanemu, więc za tę winę ma dać Aktorowi y za ból iego y koszta Złotych trzy, Sądowi Grzywien dwie a że się z tym słowem pozwany wymówił iako się z Inkwizycyi pokazało że Aktora zabiję y dam Zło: 100 za niego więc z tych Zło 100 ma dać Grzywnę..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "127",
        "pagina": "pag. 61v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Paweł Czapliński (aktor); Marcin Latosiewicz (pozwany); "
            "Paweł Kudrela [Paweł Kudrelka] (oskarżony o kradzieże); Paweł Biegay (Uczciwy, aktor); M. Potąpowa [M. Kołompa?] (wspomniana); "
            "Mikołaj Biegay (Sławetny, aktor); Sebastian Kozaczek (Uczciwy, aktor)"
        ),
        "kategoria": "Dekret / Proces o kradzież nocną",
        "opis_sprawy": "Trzy wpisy z przełomu maja i czerwca 1740 r.: 1) dokończenie dekretu Czapliński vs Latosiewicz; 2) skargi z 30 maja 1740 r. (poniedziałek przed Zielonymi Świątkami) trzech okradzionych gospodarzy przeciw Pawłowi Kudreli o nocne kradzieże: Paweł Biegay (1 korzec żyta, 2 korce owsa, 2 korce jęczmienia, ze stodoły M. Potąpowej 1 korzec żyta), Sławetny Mikołaj Biegay (4 kopy i 12 snopów żyta, żelazną kosę, 3 ćwierci żyta, pszczoły — wziął 9 zł 25 gr) oraz Sebastian Kozaczek (2 korce owsa, 3 koszul nowych, krzesełko i stalnicę); 3) wyrok przeciw Pawłowi Kudreli — choć zasłużył na śmierć, darowano mu życie, sąd nakazuje po 4 grzywny do Kaplicy Różańcowej, sądowi i Pawłowi Biegajowi, zwrot korca żyta oraz więzienie do soboty i leżenie przez 3 dni podczas rannej mszy (dokończenie na pag. 62).",
        "kwoty_i_podatki": "9 zł 25 gr (od Kudreli); 4 grzywny Kaplicy Różańcowej, 4 grzywny sądowi, 4 grzywny P. Biegajowi + 1 korzec żyta",
        "transkrypcja": (
            "61v\n"
            "...dwie do Kaplice Matki Najświętszey Różańcowej gdyż się takiemi słowy przeciw nikomu mówić nie godzi gdyż duszę nikogo nie ułożył aby ią miał wygnać. Więzienie ma zaś się zakończyć póki się nie zaręczy aż to wszystko według dekretu uspokoi z więzienia wyszedłszy aby Aktora przeprosił przy ludziach.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Pentecostes pxa 1740 Anno\n"
            "Przed tymże Urzędem osobiście stanąwszy niżey wyrażeni swe krzywdy wnosząc które mieli od Pawła Kudrela który nocnym sposobem kradł:\n"
            "1mus Uczciwy Paweł Biegay pretenduje szkody w życie ontowonym korzec 1 owsa ontowonego niewianego z plewami korcy 2, jęczmienia niewianego korc... jęczmienia w snopach tego nie wie co zabrał, żyta w snopach z zapola dwa razy wyniósł któremuż wzięto z stodoły M. Potąpowey żyta korzec 1.\n"
            "2dus Sławetny Mikołay Biegay wniósł skargę że mu tenże Kudrel zabrał żyta w snopach kop 4 sno: 12 na co świadectwo miał iako on zabrał, nadto wziął od tegoż Kudrela żyta ćwierci 3. Złodziey wie żelazną kosę y stalnicę, co inney szkody miewał tego nie mógł wspomnieć, pszczoły także pniach zepsował za które wziął od Kudrela zło: 9 gr 25.\n"
            "3tius Uczciwy Sebastyjan Kozaczek wniósł skargę że mu zabrano z stodoły owsa korcy 2 koszul nowych 3 krzesełko y stalnicę, tego nie wie kto zabrał gdyż lica nie doszedł.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między wyżey wyrażonemi Aktorami a między obwinionym Pawłem Kudrelem ratione pokradzionych rzeczy iako to zboża rożnego y pszczoł popsowania a nie tylko tymże pomienionym Aktorom ale y innym tak wiele szkod poczynił, o które szkody już był nie raz sądzony iako dekreta świadczą. Więc za te poczynione szkody lubo zasłużył według świętey sprawiedliwości ażeby był śmiercią karany, ale że pomienieni Aktorowie na to nie instygują y owszem chociaż winowajcy swemu darują. Jednakże zabiegając ażeby się mógł powściągnąć ażeby któremu Sąd nakazuie ażeby dał grzywien do Kaplice Matki Najświętszey 4, Aktorowi 4, Sądowi 4, Pawłowi Biegajowi grzywien 4 za koszta y omieszkanie y żyta korzec aby temu oddał temuż Kudrelowi Sąd admonicyą daie ażeby tych rze-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "128",
        "pagina": "pag. 62",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Paweł Kudrela (skazany); "
            "Dawid Izraelowicz (Starozakonny, obywatel zaklikowski, manifestant); Oszyja Moskowicz (Starozakonny, obywatel kraśnicki, pozwany / remanifestant)"
        ),
        "kategoria": "Dekret karny / Manifestacja i Remanifestacja",
        "opis_sprawy": "Trzy wpisy z czerwca 1740 r.: 1) dokończenie wyroku na Pawła Kudrelę (ma siedzieć w więzieniu do soboty i leżeć przez 3 dni podczas rannej mszy z powrozem w rękach); 2) manifestacja z 10 czerwca 1740 r. (piątek przed Trójcą Św.) Starozakonnego Dawida Izraelowicza obywatela zaklikowskiego przeciw Starozakonnemu Oszyi Moskowiczowi obywatelowi kraśnickiemu o niewykonanie dekretu komisarskiego Zamku Zamoyskiego z 8 czerwca 1740 r. na 800 zł żydowskich ślaznej; 3) remanifestacja Oszyi Moskowicza, że nie z kontrawencji dekretowi się opierał, lecz prosił o 1 tydzień na zwołanie kupców z Lublina i deklaruje wypłatę na św. Jan.",
        "kwoty_i_podatki": "800 zł żydowskich ślaznej (wg dekretu komisarskiego)",
        "transkrypcja": (
            "62.\n"
            "...czy więcey nie czynił gdyż za pierwszą okazyą ażeby się na niego pokazało będzie na życiu karany; więzienie ma siedzieć do przyszłey soboty w świątki ażeby przez trzy dni krzyżem leżał podczas ranney mszy świętey worek w rękach trzymając.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta ante Festum Sanctissimae Trinitatis pxa 1740 Anno\n"
            "Przed tymże Urzędem y Aktami Ninieyszemi Woytowskiemi przysięgłemi Krasnickiemi osobiście stanąwszy Starozakonny Dawid Izraelowicz Obywatel Zaklikowski solennie się manifestował przeciw Starozakonnemu Oszyi Moskowiczowi Obywatelowi Krasnickiemu. Iż Manifestant stanął w Kraśniku na termin naznaczony to iest na dzień środni 8my miesiąca czerwca w roku ninieyszym według dekretu kommissarskiego Zamku Zamoyskiego który dekret ferowany Sub Actu Feria 5ta post Dominicam Rogationum proxima Anno 1740 w którym dekrecie iest nakazano Oszyi ażeby manifestantowi wyliczył summy osiemset złotych polskich ślazney, na którą summę miał manifestant jurament wykonać. Tenże Oszyja Moskowicz dekretowi kontrawencyą uczynił gdyż manifestanta do juramentu przypuścić nie chciał ani summy z dekretu nakazaney nie oddał o co manifestant iterum atque iterum manifestuje się co iest do akt ninieyszych zapisano.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Oszyia Moskowicz Obywatel Krasnicki remanifestował się przeciw Dawidowi Izraelowiczowi Obywatelowi Zaklikowskiemu iako żadney kontrawencyi dekretowi kommissarskiemu Zamku Zamoyskiego nie uczynił, tylko się upraszał o oczekiwanie Dawidowi do tygodnia a po skończonym tygodniu dni czternastu pieniędzy na kontrakt a choć bym się chciał był zapożyczyć u kogo to ich niepodobna było do jutra gdyż nie tylko mnie ciężko ale prawie niemal w całym mieście łaskawy mający dostać kiedyś mię mało takich kupców abyśmy kontrakt z Aktorami mieli upoważniać tę summę na Święty Jan oddawać y to deklarowałem iak prędko z jarmarków będą miał pieniądze y tenże..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "129",
        "pagina": "pag. 62v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Kazimierz Barankowicz (Sławetny, mieszczanin kraśnicki, kwitujący); Berek (wspomniany); Maryanka (niewiastka, kwitowana); "
            "Ezra Liberman (Niewierny, obywatel kraśnicki, manifestant); Mortko Abramowicz (Niewierny, obywatel kraśnicki, pozwany z synem); "
            "Sędzia Duchowny (wspomniany)"
        ),
        "kategoria": "Kwitacja / Manifestacja w sprawie komportacji",
        "opis_sprawy": "Trzy wpisy z czerwca 1740 r.: 1) kwitacja Sławetnego Kazimierza Barankowicza mieszczanina kraśnickiego na rzecz Berka i niewiastki Maryanki w sprawie spódnicy grubryzowej, o którą skarżył w sądach komisarskich Zamku Zamoyskiego (podpisano znakiem krzyża); 2) manifestacja Niewiernego Ezry Libermana przeciw Mortkowi Abramowiczowi (i synowi jego, zięciowi?) o niewydanie skrzyni z 7 sztukami rzeczy do sądu duchownego w dniach 9–10 czerwca mimo dekretu komisarskiego Zamku Zamoyskiego; 3) nagłówek sesji z 13 czerwca 1740 r. (poniedziałek po Trójcy Św., ciąg dalszy na pag. 63).",
        "kwoty_i_podatki": "Spódnica grubryzowa; 7 sztuk rzeczy w skrzyni do komportacji",
        "transkrypcja": (
            "62v\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Sław: Kazimierz Barankowicz Mieszczanin Kras. zdrowy będąc na ciele y umyśle jaśnie jawnie y wyrazliwie wyznał iż ia niemaiąc pretensyi do tey Berkowey a niewiastki żydowskiey Maryanki o spodnicę grubryzową o którą spodnicę pozywałem się z nią w Sądach Naywyższych Kommissarskich Zamku Zamoyskiego. Którą iey ustępuię y one nie wprowadzając w większe koszta y siebie dobrowolnie z nią się zgodziłem za tę summę spodnicę już mi zadosyć od niey stało się którą kwituię y iey sukcesorow iako już nie powinienem ich turbować w żadnych sądach na co iako pisać nieumiejący swą ręką własną kładę znak krzyża świętego:\n"
            "Kazimierz Barankowicz +\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Ezra Liberman Obywatel Krasnicki solennie się manifestował przeciw Niewiernemu Mortkowi Abramowiczowi Obywatelowi Krasnickiemu y synowi swemu którzy byli z innemi w dekrecie kommissarskim Zamku Zamoyskiego zadosyć w którym dekrecie iest nakazano ażeby z pierwoszego tygodnia rzeczy zabrane od Ezry do Sądu Duchownego komportowane były, a syn Ezrow małą różnicą z akusami odłaczał blisko do trzech niedziel, na który Sędzia Duchowny zasiadłszy dnia 9 Junij przed wieczorem y te rzeczy leżą w skrzyni przed Sądem. Ale dla nastąpienia wieczora nie mogli skończyć y oddali tę skrzynię z rzeczami znowu do rąk Mortka Abramowicza. Ciż Duchowni powtornie zasiedli na Sąd w dzień piątkowy 10 Junij y chcieli te rzeczy komportowane mieć y zakończyć ten interes. Ale Mortko żadną żywą miarą tey skrzyni z rzeczami nie chciał dać do Sądu, chociaż duchowni posyłali kilka razy do niego nawet y pod klątwą nakazując a on upornym był gdzie publice kontrował naprzeciw dekretom kommissarskim Zamku Zamoyskiego o co manifestant przed Urzędem Wóytowskim Krasnickim iterum atque iterum manifestował się co iest do akt ninieyszych zapisano.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda post Festum Sanctissimae Trinitatis pxa 1740 Anno"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "130",
        "pagina": "pag. 63",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Franciszek Wietrzycki (Sławetny, kotlarz, protestant / instygator); Jakub Wojciechowski (Uczciwy, ślusarz, pozwany); "
            "Szymon Marszałek (Sławetny, deputat Najwyższych Sądów Trybunału Zamoyskiego, świadek); "
            "Oszyja Moskowicz (wspomniany); Kazimierz Cieśla (wspomniany z żoną)"
        ),
        "kategoria": "Protestacja / Inkwizycja",
        "opis_sprawy": "Dwa wpisy z czerwca 1740 r.: 1) protestacja z 13 czerwca 1740 r. Sławetnego Franciszka Wietrzyckiego przeciw Uczciwemu Jakubowi Wojciechowskiemu o napaść, wyzwiska i duszenie za szyję; 2) inkwizycja z 14 czerwca 1740 r. (wtorek przed Bożym Ciałem) na instancję Franciszka Wietrzyckiego — świadek Sławetny Szymon Marszałek deputat Trybunału Zamoyskiego zeznaje o kłótni u Oszyi między Kazimierzem Cieślą (z żoną), Franciszkiem kotlarzem [Wietrzyckim] a ślusarzem [Jakubem Wojciechowskim] o okucie koła za 20 gr (dokończenie na pag. 63v).",
        "kwoty_i_podatki": "20 gr za okucie koła",
        "transkrypcja": (
            "63.\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Franciszek Wietrzycki Solennie się protestował przeciw Uczciwemu Jakubowi Wojciechowskiemu który protestantowi siedzącemu na podcieniu dał napaść y słowy nieuczciwemi zbeształ a potym wziął protestanta za szyję y począł dusić aż ludzie ledwo go od protestanta oddarli na co protestant ma świadectwo.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia ante Festum Corporis Christi pxa 1740\n"
            "Na Instancyą Sław: Franciszka Wietrzyckiego wysłuchana iest Inkwizycyą:\n"
            "1mus Testis Sławetny Szymon Marszałek Deputat Naywyższych Sądow Trybunału Zamoyskiego iako iurata persona zeznał te słowa iż ia siedząc u Oszyi na podcieniu przyszedł do mnie ślusarz y siadł wedle mnie potym przyszedł Kazimierz Cieśla z żoną, potym przyszedł z drugiey Franciszek Kotlarz y rzekł Kazimierz Cieśla do ślusarza by ten tam u Waszej z kołami żebyś mi kuskę ukowat albo Wasz nie czas stał musiałem zanieść do Franciszka kowala a ślusarz odpowiedział ia takich kołow nie kuję tylko tarcze co od nich po dwa szóstaki albo po gr: 20 wezmę, a Fran: Kotlarz z żartami rzekł ślusarz żeś wziął od Tatara od kowania kołow gro: 20, na co rzekł kotlarz przecież też oddałeś go albo y Żydkow nie ubogo będziesz tam z sobą żartowali mowami y zły rzekł kotlarz do ślusarza zeszło się was dwóch Żyd z Tatarzynem obadwa Panu Bogu niepotrzebni w tym się ślusarz zerwał do niego grzecznie do niego czegoż chcesz czego mnie napastujesz on mu odpowiedział siedźcie w miecie a żadnego pożytku nie czynicie w tym się za barki porwali potym żaden nikogo Panowie traktują w sobie bo się siedząc na podcieniu nie wadzić w tym sobie dali pokój tylko się słowami przymawiali..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "131",
        "pagina": "pag. 63v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Szymon Marszałek (świadek); Franciszek Wietrzycki (Sławetny, kotlarz, aktor); Jakub Wojciechowski (Uczciwy, ślusarz, pozwany); "
            "Wojciech Szłapa (pracowity, ze wsi Ponikw, obdukowany); Piotr Rogala (pracowity, ze wsi Ponikw, obdukowany)"
        ),
        "kategoria": "Inkwizycja / Dekret cechowy / Obdukcja",
        "opis_sprawy": "Trzy wpisy z czerwca 1740 r.: 1) dokończenie zeznań Szymona Marszałka (ślusarz trzymał kotlarza za gardło i bił żelazem); 2) wyrok z 14 czerwca 1740 r. w sprawie Sławetnego Franciszka Wietrzyckiego przeciw Uczciwemu Jakubowi Wojciechowskiemu — pozwany ma dać aktorowi 2 grzywny, do cechu 2 funty wosku, siedzieć dzień w więzieniu i przeprosić przy braciach cechowych; 3) początek obdukcji z 17 czerwca 1740 r. (piątek po Bożym Ciele) pracowitych ze wsi Ponikw Wojciecha Szłapy i Piotra Rogali (pobitych po ramionach, rękach i łopatkach, oko lewe sine, stłuczony palec serdeczny, dokończenie na pag. 64).",
        "kwoty_i_podatki": "2 grzywny dla F. Wietrzyckiego; 2 funty wosku do cechu",
        "transkrypcja": (
            "63v\n"
            "...potym znowu się powtornie zerwali się z sobą za piersi y wropili się z sobą do sieni tam się tarmosili ia siedząc na podcieniu słyszę że drzwiami tarmoszą się poszedłem do nich rozwadzać tom widział że kotlarza ślusarz trzymał za gardło y bił nim o żelazo a kotlarz go trzymał za piersi mówiąc za co mi suknię drzesz a on mu nie darł tylko ogonową dziurę wlazła laska y rozdarła trochę sukni.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Sławetnym Franciszkiem Wietrzyckim Aktorem sprawy a Pozwanym Uczciwym Jakubem Wojciechowskim ato ratione powadzenia się między sobą a iako się z Inkwizycyi pokazało że nie było się o co wadzić z którego powadzenia się bitwa wszczęła do którey bitwy był Aktor naprzód powodem gdyż się pierwey porwał do niego y dusił za gardło Aktora y bił o żelazne Sąd między Stronami Sprawy Wyrozumiawszy y Inkwizycyi przesłuchawszy a ponieważ się pokazało na pozwanego że się pierwey porwał do bitwy y bił Aktora o drzwi żelazne oraz y za gardło dusił za które pobicie pozwanemu Sąd nakazuie aby dał Aktorowi grzywien dwie, do cechu funtow dwa wosku y więzienia dzień dobrowolnie aby siedział a po zejściu z więzienia aby się przy braci cechowych przeprosił.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta post Festum Corporis Christi pxa 1740 Anno\n"
            "Obductio pracowitych ze wsi Ponikw Woyciecha Szłapy y Piotra Rogali którzy takowe razy pokazali: Naprzód u Woyciecha Szłapy razów zbitych po ramionach rękach y łopatkach oko lewe sine y na jagodzie rana na paznogieć na tymże policzku lewym drap na członek, u lewey ręki palca głównego nogieć palca uroszony drugi palec serdeczny stłuczony tenże utyskował. Piotr Rogala pokazał takowe razy po łopatkach plecach..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "132",
        "pagina": "pag. 64",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Wojciech Szłapa (ze wsi Ponikw, obdukowany); Piotr Rogala (ze wsi Ponikw, obdukowany); "
            "Kubakowie czterej (ze wsi Ponikw, sprawcy pobicia); Kozioł piąty (ze wsi Ponikw, sprawca pobicia); Jakub Matyusik (pobity); "
            "Wojciech Szachnowski (młodzian, towarzysz kunsztu tkackiego, pozwany); Maryanna Garczona (ze wsi Stróży, pozwana)"
        ),
        "kategoria": "Obdukcja / Wyrok obyczajowy",
        "opis_sprawy": "Trzy wpisy z czerwca 1740 r.: 1) dokończenie obdukcji Wojciecha Szłapy i Piotra Rogali z Ponikw (oskarżają czterech Kubaków i piątego Kozła; zbity też został Jakub Matyusik); 2) wyrok z 21 czerwca 1740 r. (wtorek przed oktawą Bożego Ciała) w sprawie grzechu cielesności między Wojciechem Szachnowskim młodzianem towarzyszem tkackim a Maryanną Garczoną ze wsi Stróży — Szachnowski ma dać 3 grzywny do Kaplicy Różańcowej, 4 grzywny sądowi, 4 zł z tytułu grochu i leżeć w kapie przed Wielkim Ołtarzem przez trzy święta, a Maryanna ma otrzymać 30 plag rózgami na publicznym miejscu (oraz po 100 plag we dwoje w razie ponownego zejścia się); 3) nagłówek sesji z 23 czerwca 1740 r. (wigilia św. Jana Chrzciciela, ciąg dalszy na pag. 64v).",
        "kwoty_i_podatki": "3 grzywny do Kaplicy Różańcowej, 4 grzywny sądowi, 4 zł; 30 plag rózgami (po 100 w razie recydywy)",
        "transkrypcja": (
            "64.\n"
            "...y rękach kawiaków sześć między któremi siniakami ieden na lewey ręce szeroki na chromą piędź, u lewey ręki trzeci palec tłuczony y usiny obadwa we dwóch mieyscach z skóry zbite któremu pobiciu daią winę Kubakom czterem y Kozłowi piątemu Ciż Obduktanci utyskują y powiadają że się tym po kilkadziesiąt razów dostało ale że razy poprysychały ledwo co żywego do tych czas ma te razy które są wyżej opisane Jakub Matyusik w tymże razie był zbity.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia ante Octavam Corporis Christi pxa 1740 Anno\n"
            "W sprawie y Akcyj między Woyciechem Szachnowskim Młodzianem Kunsztu Tkackiego towarzyszem y Maryanną Garczoną ze wsi Stróży już powtornie o złą którzy się dopuścili grzechu cielesności za który popełniony występek naprzód ma dać do Kaplice Matki Najświętszey Różańcowej grzywien trzy Sądowi cztery, tenże z którey się dopuścił grzechu ma dać iak ią Pan Bóg rozwiąże zło: 4, w kapie ma leżeć trzy święta przed Wielkim Ołtarzem. Jey zaś ponieważ się sama dobrowolnie przyznała że za pierwszy uczynek plag żadnych nie brała więc teraz za powtorny ma wziąć plag rózgami we dwoje 30 na publicznym miejscu dla tychże samych zakłada się plag rózgami po sto we dwoje wziąć inquantum by się mieli z sobą schodzić y grzech pełnić.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi in Vigilia Sancti Joannis Baptistae pxa Anno Dni 1740"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "133",
        "pagina": "pag. 64v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Icek Oszyjowicz (Starozakonny, manifestant); Leybuś Ayzykowicz (Starozakonny, pozwany); "
            "Oszyja Moskowicz (Starozakonny, manifestant); Antoni Zayczyk [?] (Uczciwy, świadek); Wojciech Czelera (Uczciwy, świadek); "
            "Bartoszkowa (wdowa, oczyszczona z zarzutu); "
            "Kazimierz Rachoń (Uczciwy, z żoną i córką, protestant); Jakubowa Młynarka Grzebienna (Uczciwa, pozwana)"
        ),
        "kategoria": "Manifestacje (dekret zamkowy) / Protestacja",
        "opis_sprawy": "Trzy wpisy z czerwca 1740 r.: 1) manifestacja z 23 czerwca 1740 r. Starozakonnego Icka Oszyjowicza przeciw Leybusiowi Ayzykowiczowi o niewypłacenie pierwszej raty (350 zł) z 700 zł nakazanych dekretem komisarskim Zamku Zamoyskiego na św. Jana i św. Michała; 2) manifestacja Oszyi Moskowicza przeciw Leybusiowi Ayzykowiczowi o niewypłacenie 250 zł na św. Jana (z zeznaniem świadków Antoniego Zayczyka i Wojciecha Czelery o drodze i niewinności wdowy Bartoszkowej w sprawie płotu); 3) początek protestacji z 27 czerwca 1740 r. (poniedziałek przed śś. Piotrem i Pawłem) Kazimierza Rachonia z małżonką przeciw Jakubowej Młynarce Grzebiennej o publiczne lżenie córki na rynku i przy sobótce oraz uderzenie głownią (dokończenie na pag. 65).",
        "kwoty_i_podatki": "700 zł długu (2 raty po 350 zł); 250 zł",
        "transkrypcja": (
            "64v\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Icek Oszyjowicz solennie się manifestował przeciw Starozakonnemu Leybusiowi Ayzykowiczowi. O to iż manifestant mający dług u Leybusia złotych 700 między któremiż wyżey wyrażonemi stanął dekret kommissarski Zamku Zamoyskiego ażeby pomieniony Leybuś Ayzykowicz wyżey wyrażoną summę zł 700 dwiema ratami po złotych 350 rzetelnie oddawał pierwsza rata na Święto Świętego Jana Chrzciciela, druga rata na Święto Świętego Michała w roku ninieyszym 1740. O co manifestant iterum atque iterum manifestuje się że pomieniony Leybuś Ayzykowicz będąc niesforny żadney manifestantowi ażeby pierwszą ratę wyliczył dekretowi naznaczony temuż manifestantowi Leybuś Ayzykowicz takową replikę dał iż ia pieniędzy nie mam tey raty oddać ale według dekretu naznaczonego wolno czynić manifestantowi.\n"
            "Sub Eodem Actu\n"
            "Manifestował się Starozakonny Oszyia Moskowicz przeciwko Leybusiowi Ayzykowiczowi iż według dekretu naznaczonego nie wyliczył mu na Św. Jan zło 250 mówiąc że pieniędzy nie mam.\n"
            "Zeznał Uczciwy Antoni Zayczyk y Woyciech Czelera którzy zeznali że drogą przestrzegał obywatel iako się y teraz znał y to zeznali że niewinnie tey Bartoszkowey wdowie płot młyna grzebienny podciął.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda ante Festum Sanctorum Petri et Pauli Apostolorum pxa 1740 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Kazimierz Rachoń z małżonką swoją solennie się z wielkim żalem protestował przeciw Uczciwey Jakubowey Młynarce Grzebienney iż ona córkę protestantow publicznemi słowy na rynku zbeształa po trzy razy taż y czwarty raz przy sobótce zpublikowała..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "134",
        "pagina": "pag. 65",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Kazimierz Rachoń (protestant / instygator); Jakubowa Młynarka Grzebienna (pozwana); "
            "Maciej Kidacz (Uczciwy, protestant); Stanisław Kidacz (Sławetny, syn Macieja, protestant / pozwany); "
            "Michał Sołoniak (Uczciwy, pozwany / reprotestant); Adam Sołoniak (Sławetny, brat Michała, pozwany / reprotestant); "
            "Tomasz Rachoń (Uczciwy, świadek)"
        ),
        "kategoria": "Protestacje i Reprotestacja / Inkwizycja",
        "opis_sprawy": "Cztery wpisy z czerwca 1740 r.: 1) dokończenie protestacji Kazimierza Rachonia ('y głownią uderzyła'); 2) protestacja Macieja Kidacza z synem Stanisławem przeciw braciom Michałowi i Adamowi Sołoniakom o wyzwiska pod adresem syna (bękarstwo, złodziejstwo, kurewnictwo); 3) reprotestacja Michała i Adama Sołoniaków przeciw Stanisławowi Kidaczowi o spoliczkowanie Michała na gospodzie; 4) początek inkwizycji z 28 czerwca 1740 r. (wigilia śś. Piotra i Pawła) na instancję Kazimierza Rachonia — świadek Tomasz Rachoń zeznaje o kłótni przy paleniu sobótki między młynarką a bratanką (dokończenie na pag. 65v).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "65.\n"
            "...y głownią uderzyła na co protestantowie świadectwo mają.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciey Kidacz z Stanisławem synem swoim solennie się z wielkim żalem protestowali przeciw Uczciwemu Michałowi y Sław: Adamowi Sołoniakom braci rodzonym iż oni protestantowemu synowi zadali bękarstwo złodzieystwo y kurewnictwo o co się ociec zalił że y przy sądzie to opowiedział że ia ociec iemu iestem y wiem żem dobrze go spłodził z żoną ślubną.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Michał z Sław: Adamem z bratem swoim Sołoniakowie solennie się reprotestowali przeciw Sławetnemu Stanisławowi Kidaczowi iż on protestantowi Michałowi Sołoniakowi dał policzek na gospodzie przy ludziach wiary godnych bez dania okazyi.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria III in Vigilia Sanctorum Petri et Pauli Apo: pxa 1740 Anno\n"
            "Na Instancyą Uczciwego Kazimierza Rachonia wysłuchana iest Inkwizycyą którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Tomasz Rachoń tacto pectore zeznał iż podczas palenia sobótki przyszedłem blisko konie pasąc y stanąłem potym przyszła moia bratanka do mnie zaliła się przedemną na młynarkę że ią szkalowała na rynku, młynarka usłyszała że się tuliła przedemną na nią y wstała do niey młynarka poczęła ią besztać słowy nieuczciwemi ty bestyo kurwo publiczna do sasów twoia rzecz odbieżąc że mogą iey gadać tego wołania było po dwa razy, potym się bratanka wymówiła że ty sama możesz kurwą być za którym słowem porwała młynarka głownię y chciała ią głownią uderzyć tylko skorzema po-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "135",
        "pagina": "pag. 65v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Tomasz Rachoń (świadek); Kazimierz Rachoń (aktor z żoną i córką); Jakub Bielecki (Uczciwy, pozwany z żoną); "
            "Michał Dzięgielewski (Pan, żołnierz, świadek); Jakubowa Młynarka Grzebienna (instygatorka); Stanisławowa Kiliankowa (Uczciwa, świadek)"
        ),
        "kategoria": "Inkwizycje / Dekret dylacyjny",
        "opis_sprawy": "Cztery wpisy z 28 czerwca 1740 r.: 1) dokończenie zeznań Tomasza Rachonia; 2) dylacja w sprawie Kazimierza Rachonia z małżonką przeciw Jakubowi Bieleckiemu z małżonką do piątku bliskiego (pozwany zajęty rwaniem wody); 3) zeznanie 2. świadka Pana Michała Dzięgielewskiego żołnierza na instancję Rachoniów o wyzywaniu na Rachońkę podczas szarwarku; 4) początek inkwizycji na instancję Jakubowej Młynarki Grzebiennej — świadek Uczciwa Stanisławowa Kiliankowa (dokończenie na pag. 66).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "65v\n"
            "...to y fartuch iey naprzód nie usmażony ia widząc że się do bicia porywa uchwyciłem ią za ręce y począłem iey rozmawiać że to źle szpecić ma ona oyca y matkę jeżeli co winna to się na nich żalić y wymawiała młynarka żeśmy was chlebem nabawili urzędem moim że z naszą instancyą siedzicie w domu.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwym Kazimierzem Rachoniem y Małżonką iego Aktorami a Pozwanym Uczciwym Jakubem Bieleckim y Małżonką iego ato ratione zpublikowania córki Aktorow ponieważ pozwana strona świadków nie stawiła których w domu nie masz tudzież y mąż pozwaney czasu wolnego nie ma dla rwania wody więc w tey sprawie daie Sąd dylacyą do Piątku blisko przyszłego ażeby pozwana strona świadectwo stawiła y sami pozwani pod temi terminami aby bez pozwu stawali.\n"
            "Sub Eodem Actu\n"
            "2dus Testis P. Michał Dzięgielewski Żołnierz na Instancyą Rachoniow Małżonków zeznał iż będąc ia przy szarwarku tom widział że kłótnia toczyła córka młynarzyna y nazwała Rachoniowna tam do boku poszedłszy od szarwarku alem słyszał że tey Rachoniownie nic nie mówiła tylko ona taż córka przed matką nabrała, od młynarki słyszałem te słowa że mówiła na Rachońkową ta kurwa zaszła do miasta iey rzecz nie zaglądać.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwey Jakubowey Młynarki Grzebienney wysłuchana iest Inkwizycya:\n"
            "1mus Testis Uczciwa Stanisławowa Kiliankowa zeznała że widziała będąc w mieście z mężem swoim iż przyszedłszy młynarz grzebienny do Rachoniowey która siedziała za obawarzanłami y począł na niektóre przedmieście Rachoniowna rzekła do niego że Wasza rzecz do młyna..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "136",
        "pagina": "pag. 66",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Stanisławowa Kiliankowa (świadek); Grzegorz Sadowski (Sławetny, sprzedający z żoną Heleną); "
            "Bracia Starsi do Mogiłek Żydowskich (nabywcy); Maciej Latosiewicz (sąsiad); "
            "Benedykt Strzałkowski (burmistrz); Franciszek Rosidło (burmistrz); Adam Sołoniak (burmistrz); "
            "Jan Morel (ławnik); Józef Latosiewicz (ławnik); Andrzej Sadowski (pisarz); Andrzej Gawlik (Opatrzny, sługa miejski); "
            "Paweł Świetliński (Uczciwy, pozwany z żoną)"
        ),
        "kategoria": "Inkwizycja / Intromisja ogrodu przy Mogiłkach Żydowskich / Manifestacja",
        "opis_sprawy": "Trzy wpisy z przełomu czerwca i lipca 1740 r.: 1) dokończenie zeznań Stanisławowej Kiliankowej; 2) intromisja z 30 czerwca 1740 r. (czwartek po śś. Piotrze i Pawle) ogródka Łokowskiego z kilkunastoma śliwkami, położonego między mogiłkami żydowskimi a ogrodem Macieja Latosiewicza, sprzedanego za 34 zł przez Sławetnego Grzegorza Sadowskiego z żoną Heleną na rzecz Braci Starszych do Mogiłek Żydowskich (wwiązanie pod zieloną rózgą przez burmistrzów Benedykta Strzałkowskiego, Franciszka Rosidłę, Adama Sołoniaka, ławników Jana Morela, Józefa Latosiewicza, pisarza Andrzeja Sadowskiego i sługę miejskiego Andrzeja Gawlika); 3) początek manifestacji z 1 lipca 1740 r. (wigilia Nawiedzenia NMP) Macieja Latosiewicza przeciw Pawłowi Świetlińskiemu z żoną (ciąg dalszy na pag. 66v).",
        "kwoty_i_podatki": "34 zł za ogródek ze śliwkami przy Mogiłkach Żydowskich",
        "transkrypcja": (
            "66.\n"
            "...albo do otrąb za co się począł z nią przemawiać potym sama pozostała y przyszła do niey mówiąc do niey te słowa ty bestyo kurwo twoia rzecz do Dzierzkowic powinnaś ty każdemu być pannienka podnoszącym ręce Rachoniowa odpowiedziała że mi się nie chce ale stary zadnemi nieprzystojnemi nie bita młynarka.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta post Festum Sanctorum Petri et Pauli Apostolorum pxa 1740 Anno\n"
            "Intromissya Ogrodka Łokowskiego między miedzami z iedney Mogiłek Żydowskich z drugą stronę ogródka y sadku Uczciwego Macieja Latosiewicza wedle drogi ku Słodowidzkiego któren ogrodek y z kilkunastu śliwkami do tego ogrodka należącemi przedali za summę zło: 34 y tłok szarpi przekazaną Sławetni Grzegorz Sadowski z Heleną małżonką swoją Bratom Starszym do Mogiłek Żydowskich na ten czas należącym którego ogródka mocni będą ciż Starsi do Bractwa Mogiłek należących y na potym będący zażywać dać przedać y na swój pożytek iako naylepiey obracać na której Intromissyi byli Sławetni Mężowie Benedykt Strzałkowski, Franciszek Rosidło, Adam Sołoniak Burmistrze, Jan Morel, Jozef Latosiewicz Ławnicy, przydawca Andrzey Sadowski Pisarz którzy według prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Andrzeja Gawlika Sługę Mieyskiego pod zieloną rózgą oddali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi in Vigilia Visitationis Beatissimae Mariae Virginis pxa Anno Dni 1740\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Maciey Latosiewicz solennie się manifestował przeciw Uczciwemu Pawłowi Świetlińskiemu y małżonce iego o cztery punkta..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "137",
        "pagina": "pag. 66v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Maciej Latosiewicz (manifestant); Paweł Świetliński (pozwany z żoną); "
            "Stanisław Kidacz (Sławetny, instygator); Szymonowa Marszałkowa (Sławetna, świadek); Michał Sołoniak (wspomniany); "
            "Jan Tysior [Jan Tisior] (Uczciwy, świadek); Franciszek Potokowicz (Sławetny, świadek); Adam Sołoniak (wspomniany)"
        ),
        "kategoria": "Manifestacja / Inkwizycja cechowa",
        "opis_sprawy": "Dwa wpisy z 1 lipca 1740 r.: 1) dokończenie manifestacji Macieja Latosiewicza przeciw Pawłowi Świetlińskiemu (spasienie owsa w Turobinie/Ponikwach, 3 policzki, sprzedaż gęsi/jarki w Turobinie, wyzwiska); 2) inkwizycja na instancję Sławetnego Stanisława Kidacza w sprawie zajścia w cechu z Michałem Sołoniakiem — zeznania 1. świadka Sławetnej Szymonowej Marszałkowej, 2. świadka Jana Tysiora oraz 3. świadka Sławetnego Franciszka Potokowicza ('oddaj mi gr 40 od garbarski', 'chciał być cechmistrzem', ciąg dalszy na pag. 67).",
        "kwoty_i_podatki": "40 gr od garbarski (z zeznań cechowych)",
        "transkrypcja": (
            "66v\n"
            "...pierwszy o wzięcie owsa w Turobinie a w Ponikwach ten owies oddany ale trzy części tego owsa spaśli, drugi punkt o trzy razy w policzek danie, trzeci punkt że szalbiersko manifestant jarki w Turobinie poprzedał do korony, 4ty punkt o słowa nieuczciwe wywoływania na manifestanta ty kpie fleyłuchu gnoju ten patrzy mi mieszczanin pokaż mi metrykę ty winiarski synku co po dymie na co manifestant świadectwo ma.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sław: Stanisława Kidacza wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Sławetna Szymonowa Marszałkowa zeznała żem słyszała od Michała Sołoniaka że mówił Stanisławowi Kidaczowi że my wiemy coś ty iest cyt nie mów nic Stanisław Kidacz skoczywszy do Michała Sołoniaka dał mu w gębę za to.\n"
            "2dus Testis Uczciwy Jan Tysior zeznał że ia będąc przy tym kiedy się wadzili z sobą Michał Sołoniak z Stanisławem Kidaczem alem tych słów nie uważał y nie wiem o co ale tom widział że Stanisław Kidacz dał policzek Michałowi Sołoniakowi.\n"
            "3tius Testis Sławetny Franciszek Potokowicz zeznał żem był przy tym kiedy się wadzili Stanisław Kidacz naypierwey z Adamem Sołoniakiem o różne rzeczy przeszło ale sobie potym dali pokój w tym się Michał Sołoniak ujął za bratem do Stanisława Kidacza podobno byś chciał być cechmistrzem ale nie będziesz bo byś wszystkich braci powygnał w tym przyskoczywszy Stanisław Kidacz do Michała Sołoniaka poszepnął go aż upadł z ławy na ziemię potym podniósłszy się rzekł mi oddaj mi gr 40 od garbarski czegoś nie dał worku do cechu tylko wotory jedno by ci ich w pysk wetknąć potym mu dał w gębę Stanisław Kidacz za które uderzenie Michał Sołoniak odezwał się y rzekł Kidaczowi za co mnie bijesz ty kurewski synu inne słowa były między niemi ty taki tyś sam taki."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "138",
        "pagina": "pag. 67",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Wawrzyniec Sołoniak (świadek); Michał Sołoniak (brat Wawrzyńca); Stanisław Kidacz (instygator); "
            "Kazimierz Rachoń (Uczciwy, instygator / aktor z żoną i córką); Stanisław Kilianek (Uczciwy, świadek); "
            "Jakub Bielecki (Uczciwy, pozwany z żoną)"
        ),
        "kategoria": "Inkwizycja / Dekret o zniewagę",
        "opis_sprawy": "Trzy wpisy z 1 lipca 1740 r.: 1) dokończenie inkwizycji na instancję Stanisława Kidacza — zeznanie 4. świadka Wawrzyńca Sołoniaka; 2) zeznanie świadka Stanisława Kilianka na instancję Kazimierza Rachonia; 3) wyrok w sprawie Kazimierza Rachonia z małżonką przeciw Jakubowi Bieleckiemu z małżonką o publiczne znieważanie córki aktorów przez żonę pozwanego — pozwany za swą małżonkę ma dać aktorom koszta i mieszkanie, sądowi 2 grzywny, siedzieć 3 dni w więzieniu i przeprosić przy sąsiadach w ich domu (dokończenie na pag. 67v).",
        "kwoty_i_podatki": "Koszta prawne + 2 grzywny sądowi",
        "transkrypcja": (
            "67.\n"
            "4tus Testis Wawrzyniec Sołoniak zeznał że różne hałasy były między Michałem bratem moim y Stanisławem Kidaczem iednak to według prawdy zeznaię że móy brat zadał rzekł Kidaczowi coś ty iest usaf, on w tym razie dał policzek Michałowi po którym uderzeniu rzekł Michał na Kidacza ty kurewniku złodzieiu tyś liny kradł bękarcie nazaiutrz w dzień niedzielny przed Kędrową kamienicą Michał brat móy mówił Kidaczowi że ty żonę wyganiasz od siebie a inszą sobie trzymasz w chałupie.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Kazimierza Rachonia wysłuchana iest Inkwizycyą: Uczciwy Stanisław Kilianek zeznał toż samo co y małżonka iego.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwym Kazimierzem Rachoniem y Małżonką iego Aktorami Sprawy a Pozwanym Uczciwym Jakubem Bieleckim y Małżonką iego ato ratione publicznych słów wołania na córkę Aktorow iako się z Inkwizycyi pokazało do którey publiki Aktorow córka okazyi żadney nie dała. Sąd między Stronami Sprawy przesłuchawszy y z Inkwizycyi wyrozumiawszy ponieważ się pokazało na małżonkę pozwanego że bez dania okazyi zpublikowała córkę Aktorow za które publikowanie ma pozwany za swą małżonkę ma dać Aktorom za ich koszta y omieszkanie y publikę niewinną grzywnę dwoje Sądowi grzywien dwie y więzienia trzy dni aby zasiadł po przeczytanym dekrecie z którego nie wynidzie póki strony Aktorowey y Sądu nie uspokoi po wyjściu z więzienia aby przy sąsiadach Aktorow przeprosiła w domu ich. Ponieważ się zaś pokazało z Inkwizycyi na córkę Aktorow że pozwanego małżonce mówiła że ty sama możesz być kurwą za które słowa wymówione przeciw pozwaney nakazuie Sąd aby Aktor..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "139",
        "pagina": "pag. 67v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Kazimierz Rachoń (aktor); Jakub Bielecki (pozwany); "
            "Paweł Świetliński (Uczciwy, reprotestant); Maciej Latosiewicz (Uczciwy, pozwany); "
            "Stanisław Kidacz (wspomniany); Michał Sołoniak (wspomniany); "
            "Jan Jakóbowicz [Jan Jakubowicz?] (Uczciwy, aktor); Jan Kurzyk (Uczciwy, pozwany)"
        ),
        "kategoria": "Reprotestacja / Dylacja / Dekret o policzek",
        "opis_sprawy": "Cztery wpisy z lipca/sierpnia 1740 r.: 1) dokończenie dekretu Rachoń vs Bielecki; 2) reprotestacja Pawła Świetlińskiego przeciw Maciejowi Latosiewiczowi o wyzywanie w karczmie i uderzenie w gębę; 3) dylacja między Stanisławem Kidaczem a Michałem Sołoniakiem do środy przyszłej; 4) dekret z 1 sierpnia 1740 r. (poniedziałek po 7. niedzieli po Zesłaniu Ducha Św.) w sprawie Jana Jakóbowicza przeciw Janowi Kurzykowi o uderzenie w policzek bez przyczyny — pozwany ma dać aktorowi 3 grzywny, sądowi 1 grzywnę, siedzieć 2 dni w więzieniu i przeprosić aktora, vadium 10 grzywien.",
        "kwoty_i_podatki": "3 grzywny dla J. Jakóbowicza, 1 grzywna sądowi, vadium 10 grzywien",
        "transkrypcja": (
            "67v\n"
            "...przy tych ludziach którzy będą przeprosinach y przy pozwanych o córkę swoię ukarali gdyż takich słów nie powinna wołać albo odmawiać na żadną małżonkę ale gdy by co złego zadawać powinna oświadczyć y komu się będzie należało swą publikę y od kogo oznaymić.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Paweł Świetliński solennie się reprotestował przeciw Uczciwemu Maciejowi Latosiewiczowi o to iż pomieniony Maciey Latosiewicz przyiachał do karczmy do tey do którey pierwey reprotestant stał y był tenże zaraz na reprotestanta powstał słowy mówiąc żeś mogł garści zganić Żydów y począł iakie Aktorowi przeklęstwa reprotestant sprzeciwił się y uderzył go w gębę za które uderzenie na odwrót oddał y inne słowa przeciw reprotestantowi mówił ty gnoiu wierzbo fleyłuchu chursu twoia rzecz do gliniany żadek wypisnak.\n"
            "Sub Eodem Actu\n"
            "Między Stanisławem Kidaczem y Michałem Sołoniakiem stanęła dylacya do Środy przyszłey pod któremi terminami aby strona pozwana stawiła bez pozwu.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda post Dominicam Septimam post Pentecostes pxa 1740 Anno\n"
            "W sprawie y Akcyj między Uczciwym Janem Jakóbowiczem Aktorem Sprawy a Pozwanym Uczciwym Janem Kurzykiem ato ratione dania w policzek Aktorowi iako się z Inkwizycyi pokazało. Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby pozwany dał Aktorowi grzywien trzy Sądowi iednę ponieważ się pokazało na pozwanego że niewinnie Aktorowi dał policzek nie dawszy okazyi żadney pozwanemu do gniewu y więzienia dwa dni aby siedział z którego nie wynidzie póki Aktora y Sądu nie uspokoi z więzienia zleczenia aby się przeprosili. Vadium między stronami zakłada się grzywien 10 która by strona miała się wadzić albo bić które grzywny ma oddać per medium parti et Iudicio."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "140",
        "pagina": "pag. 68",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Stanisław Kilianek (Uczciwy, aktor); Bartłomiej Zdyb (Uczciwy, pozwany z córką); "
            "Majer Ezerowicz (pozwany); Ezra Liberman (instygator); "
            "Mośko Wotkowicz [Mośko Wolkowicz?] (Starozakonny, obdukowany); Szymon Szmulowicz (kramarz, współprotestant); "
            "chłopi z Wilkołaza (wspomniani)"
        ),
        "kategoria": "Dekret / Publikata / Protestacja i obdukcja",
        "opis_sprawy": "Trzy wpisy z lipca 1740 r.: 1) dekret Stanisław Kilianek vs Bartłomiej Zdyb o odejście córki pozwanego ze służby i pozostawienie bydła w szkodzie sąsiedzkiej — pozwany ma oddać córkę na służbę i wynagrodzić szkodę sąsiadowi; 2) publikata na Majera Ezerowicza we wtorek przed św. Serwacym za kontrawencję dekretom komisarskim Zamku Zamoyskiego na instancję Ezry Libermana; 3) początek protestacji i obdukcji z 15 lipca 1740 r. (piątek przed 5. niedzielą po Zesłaniu Ducha Św.) Starozakonnego Mośka Wotkowicza i kramarza Szymona Szmulowicza — rany na łopatce prawej, biodrze prawym i nodze lewej, oraz oskarżenie o zrabowanie 8 czerwonych złotych i 30 tynfów (dokończenie na pag. 68v).",
        "kwoty_i_podatki": "8 czerwonych złotych i 30 tynfów (zrabowane)",
        "transkrypcja": (
            "68.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Uczciwym Stanisławem Kiliankiem Aktorem a Pozwanym Bartłomiejem Zdybem ato ratione odejścia córki pozwanego od Aktora bez opowiedzi iego jeszcze bydło zostawiwszy w szkodzie sąsiedzkiey. Sąd między Stronami Sprawy Wyrozumiawszy nakazuie aby pozwany córkę na służbę do Aktora oddał y ażeby iey przykazał aby Aktorow słuchała także y Aktorowi Sąd przykazuie aby krzywdy nie czynił teyże służebnicy teraz szkodę którą bydło Aktorowe uczyniło sąsiadowi ma ią Aktorowi nagrodzić bez żadnego wytrącenia tey służebnicy ani wymówki.\n"
            "Stanęła publicata na Maiera Ezerowicza w dzień wtorkowy przed Świętym Serwacym za kontrawencyą Dekretow Kommissarskich Zamku Zamoyskiego na Instancyą Ezry Libermana.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria 6ta ante Dominicam Quintam post Pentecostes pxa Anno Dni 1740\n"
            "Przed tymże Urzędem y Aktami Ninieyszemi Woytowskiemi y Ławniczemi przysięgłemi Krasnickiemi personaliter stanąwszy Starozakonny Mośko Wotkowicz y Szymon Szmulowicz Kramarz solennie się z wielkim żalem protestowali oraz y swe rany pokazał pomieniony Mośko Wotkowicz na łopatce prawey razów trzy sinich y krwią zaszłych, drugie trzy razy targańmi na dwa członki szerokich a trzeci na trzy członki szeroki, a na chromą pięść długie, na prawym biodrze razów kilka sini y dużo krwią zaszłych wzdłuż na trzy członki, a szeroki na dwa członki, na lewey nodze nad kostką raz co pies ukąsił długi na członek temuż Mośkowi Wot-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "141",
        "pagina": "pag. 68v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Mośko Wotkowicz (Starozakonny, obdukowany / instygator); chłopi z Wilkołaza (pozwani); "
            "Tomasz Jastrzębski (pracowity, parobek, świadek); "
            "Łukaszowa Woycikowa (Uczciwa, wdowa z synem, protestantka); Andrzej Rymarczyk (Uczciwy, pozwany)"
        ),
        "kategoria": "Obdukcja / Inkwizycja / Protestacja",
        "opis_sprawy": "Trzy wpisy z lipca 1740 r.: 1) dokończenie obdukcji Mośka Wotkowicza (wyrwane 8 czerwonych złotych i 30 tynfów, poszarpany kaftan i spodnie; oskarża chłopów z Wilkołaza); 2) inkwizycja na instancję Mośka Wotkowicza — świadek pracowity Tomasz Jastrzębski parobek zeznaje o spotkaniu dwóch chłopów za karczmą i bójce z Żydem, ale nie widział wyrywania pieniędzy; 3) protestacja Uczciwej Łukaszowej Woycikowej wdowy z synem swym przeciw Andrzejowi Rymarczykowi o spasienie zboża wołami i uderzenie w głowę przy wyganianiu bydła ze szkody.",
        "kwoty_i_podatki": "8 czerwonych złotych i 30 tynfów (z relacji obdukowanego)",
        "transkrypcja": (
            "68v\n"
            "...kowiczowi z kieszeni wzięto z kieszeni wybuchnione według powieści iego że iakem od bicia mdlał którego przez Żyda moie brane anim bił to wyrwano mi z mieszków czerwonych złotych ośm y tynfow 30, kaftan porozrywany prezentował y spodnie porozrywane któremu pobiciu dał winę Chłopom z Wilkołaza przy którym pobiciu z strony tego Mośka Wotkowicza nie było nikogo na świadectwo gdyż się to w polu działo za karczmą która Piekło nazywa, tylko tego ma na świadectwo który go powoził.\n"
            "Na Instancyą Starozakonnego Mośka Wotkowicza wysłuchana iest Inkwizycyą którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis pracowity Tomasz Jastrzębski Parobek Sub Juramento zeznał żeśmy już za karczmę wyjechali y chłopaków dwóch za nami od kościoła biegło także chłop z pola którzy nam drogę zabiegli potym pomiędzy tych chłopów ieden zaraz uzdy rwał z koni y mnie chciał bić iem się mu prosił mówiąc że bój się Boga com ci winien to nie moie konie y sieć ciągnął potym ten chłop pochwycił sztukę żerdzi y chciał Żyda nią uderzyć Żyd za żerdź uchwycił ręką a ci drudzy kijmi go bili y szarpali między sobą tom widział że mu suknię wyrwali z kieszeni co zaś o pieniądze tego świadczyć nie mogę gdyżem nie widział kiedy mu ich wyrywano.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwa Łukaszowa Woycikowa Wdowa z synem swym solennie się protestowali przeciw Uczciwemu Andrzejowi Rymarczykowi iż on w zbożu protestantów pasł woły y protestant wygnał ze zboża y gnał ich na wygon z szkody za co protestanta kijem dwa razy uderzył w głowę y w rękę."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "142",
        "pagina": "pag. 69",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Szymon Seresiński [Szymon Teresiński?] (Uczciwy, z żoną); Józef Okrasiński (Uczciwy, kramarz z żoną); "
            "Antoni Czarnecki [Antoni Czernecki] (Sławetny, cechmistrz szewski janowski, instygator); "
            "Matyasz Michotek (pracowity, ze wsi Stróży, świadek); Maciej Kamiński (JMć Pan, administrator stróski); "
            "Kazimierz Krolik (Sławetny, mieszczanin janowski)"
        ),
        "kategoria": "Ugoda sądowa / Inkwizycja",
        "opis_sprawy": "Dwa wpisy z lipca 1740 r.: 1) zgoda między Uczciwym Szymonem Seresińskim [Teresińskim?] a kramarzem Józefem Okrasińskim i jego żoną w sprawie oskarżenia żony Seresińskiego o zabranie podwiki — Okrasińscy przeprosili przy sądzie, vadium 10 grzywien; 2) początek inkwizycji na instancję Sławetnego Antoniego Czarneckiego — 1. świadek pracowity Matyasz Michotek ze wsi Stróży zeznaje, że z rozkazu JMci Pana Macieja Kamińskiego administratora stróskiego miał odebrać pieniądze za sól od Kazimierza Krolika mieszczanina janowskiego lub go przyaresztować w Kraśniku, a Czarnecki na rynku żądał od Krolika 4 zł i uderzył go w gębę (dokończenie na pag. 69v).",
        "kwoty_i_podatki": "Vadium 10 grzywien; 4 zł (spór między Czarneckim a Krolikiem)",
        "transkrypcja": (
            "69.\n"
            "Sub Eodem Actu\n"
            "Stała się Zgoda między Uczciwym Szymonem Seresińskim z iedney a między Uczciwym Jozefem Okrasińskim Kramarzem z drugiey strony, ato ratione zadania sobie iako by miała wziąć kradzionym sposobem małżonka Szymona Seresińskiego podwikę Jozefowey małżonce Okrasińskiey którego przypozwawszy przed Sąd nasz sami dobrowolnie przy Sądzie przeprosili ekskuzując z tego Jozef Okrasiński z małżonką swoją Szymona Seresińskiego że mogł kto inny wziąć tę podwikę. Między temi wyżey wyrażonemi osobami założyła się grzywien 10 nieodpuszczonych inquantum by miała infestować strony tey podwiki Szymona Seresińskiego lub iego małżonkę te grzywny powinni będą te 10 grzywien oddać per medium parti et Iudicio.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Die Sabbathi\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sławetnego Antoniego Czarneckiego wysłuchana iest Inkwizycyą którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Pracowity ze wsi Stróży Matyasz Michotek to zeznał iż ia maiąc przykaz od JMci Pana Macieja Kamińskiego Administratora Stróskiego abym odebrał pieniądze za sól od Sławetnego Kazimierza Krolika Mieszczanina Janowskiego lub go przyaresztował w Mieście Kraśniku inquantum by pie-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "143",
        "pagina": "pag. 69v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Matyasz Michotek (świadek); Matyasz Kowalski (pracowity, ze wsi Stróży, świadek); Kazimierz Kowalski (pracowity, ze wsi Stróży, świadek); "
            "Antoni Czarnecki [Antoni Czernecki] (cechmistrz szewski, mieszczanin janowski, protestant); Kazimierz Krolik (Sławetny, pozwany); "
            "Wojciech Borecki (Uczciwy, mieszczanin janowski, instygator); Jakub Latoszewicz (Uczciwy, świadek)"
        ),
        "kategoria": "Inkwizycja / Protestacja (mieszczanie janowscy)",
        "opis_sprawy": "Trzy wpisy z lipca 1740 r.: 1) dokończenie inkwizycji Antoniego Czarneckiego — zeznania 2. i 3. świadka Matyasza i Kazimierza Kowalskich ze Stróży; 2) protestacja Antoniego Czerneckiego cechmistrza kunsztu szewskiego mieszczanina janowskiego przeciw Sławetnemu Kazimierzowi Krolikowi o publiczne wyzwanie na rynku podczas jarmarku ('ty chłopie, fleyłuchu') i uderzenie w policzek; 3) początek inkwizycji z 16 lipca 1740 r. (sobota po 5. niedzieli po Zesłaniu Ducha Św.) na instancję Wojciecha Boreckiego mieszczanina janowskiego — 1. świadek Jakub Latoszewicz (dokończenie na pag. 70).",
        "kwoty_i_podatki": "4 zł (żądane przez A. Czarneckiego)",
        "transkrypcja": (
            "69v\n"
            "...niędzy nie oddał iam według rozkazu Pańskiego uczynił upomniawszy Kazimierzowi Krolikowi który rzekł do mnie podź ze mną do Pana Wójta to co mam to ci dam a kwit mi na to dasz, idąc my do P. Wójta spotkał się z Antonim Czerneckim przyszedł do niego Kazimierz Krolik odday mi chłopcze złotych cztery ty fleyłuchu coś przede mną przysiągł za mego rzędu a na mnie nie przysiągł potym przyskoczywszy do niego dał mu w gębę na rynku w którym mieyscu na tymże mieyscu czapkę zostawił a do Pana Wójta poszedł na oświadczenie.\n"
            "2 et 3 Testes Pracowici ze wsi Stróży Matyasz y Kazimierz Kowalscy bracia rodzeni similia recognoverunt.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem y Aktami Ninieyszemi Woytowskiemi y Ławniczemi przysięgłemi Krasnickiemi personaliter stanąwszy Sławetny Antoni Czernecki Cechmistrz Kunsztu Szewskiego Mieszczanin Janowski Solennie się z wielkim żalem protestował przeciw Sławetnemu Kazimierzowi Krolikowi który zapomniawszy bojaźni Bożey y miłości bliźniego protestanta publice na Rynku podczas jarmarku słowy nieuczciwemi zbeształ mówiąc ty chłopie fleyłuchu coś przysiągł a na mnie nie przysiągł potym przyskoczywszy do protestanta dał mu policzek na które słowa słyszące y policzek dany protestant świadectwo stawił.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Die Sabbathi post Dominicam 5tam post Pentecostes pxa Anno Dni 1740\n"
            "Na Instancyą Uczciwego Wojciecha Boreckiego Mieszczanina Janowskiego wysłuchana iest Inkwizycyą którey Inkwizycyi sequitur tenor talis:\n"
            "1mus Testis Uczciwy Jakub Latoszewicz tacto pectore recognovit..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "144",
        "pagina": "pag. 70",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Jakub Latoszewicz (świadek); Wojciech Borecki (Uczciwy, protestant); Antoni Czarnecki [Antoni Czernecki] (cechmistrz szewski janowski, pozwany / aktor); "
            "Andrzej Piasecki (cechmistrz szewski janowski, aktor); Adam Sołoniak (Sławetny, cechmistrz szewski kraśnicki, pozwany); "
            "Antoni Szulciński (Uczciwy, wspomniany); Szymon Peres [?] (wspomniany)"
        ),
        "kategoria": "Inkwizycja / Protestacja / Proces cechów szewskich",
        "opis_sprawy": "Trzy wpisy z 16 lipca 1740 r.: 1) dokończenie zeznań Jakuba Latoszewicza (Antoni Czarnecki uchwycił Wojciecha Boreckiego za czuprynę); 2) protestacja Wojciecha Boreckiego przeciw Antoniemu Czarneckiemu o targanie za czuprynę; 3) początek wyroku w sprawie Sławetnych Antoniego Czerneckiego i Andrzeja Piaseckiego cechmistrzów kunsztu szewskiego mieszczan janowskich przeciw Sławetnemu Adamowi Sołoniakowi cechmistrzowi kunsztu szewskiego miasta Kraśnika o zabranie skóry na rynku w dzień św. Serwacego i znieważenie braci z cechu janowskiego (pozwany twierdzi, że skórę pierwszy targował Antoni Szulciński, a podkupił go Andrzej Piasecki, dokończenie na pag. 70v).",
        "kwoty_i_podatki": "Skóra (przedmiot sporu cechów)",
        "transkrypcja": (
            "70.\n"
            "...żem z początku tey okazyi nie uważał alem te słowa słyszał że mówił Woyciech Borecki, Antoniemu Czarneckiemu żeś mię aż nie tu w Kraśniku cechmistrzem obrali y nie tu cię będziemy słuchali za które uchwycił go za czuprynę ia w tym skoczywszy do nich rozwadzałem ich więcey nie widziałem.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem Oboym przysięgłym Krasnickim personaliter stanąwszy Uczciwy Woyciech Borecki solennie się z wielkim żalem solennie protestował przeciw Sławetnemu Antoniemu Czarneckiemu który zapomniawszy bojaźni Bożey y miłości bliźniego protestanta za czuprynę targał bez dania okazyi na co protestant ma świadectwo.\n"
            "Sub Eodem Actu\n"
            "Między w sprawie y Akcyj między Sławetnemi Antonim Czerneckim y Andrzejem Piaseckim Cechmistrzami Kunsztu Szewskiego Mieszczanami Janowskiemi Aktorami sprawy a Pozwanym Sławetnym Adamem Sołoniakiem Cechmistrzem Kunsztu Szewskiego Miasta Kraśnika ato ratione skóry zabrania Aktorowi w dzień Świętego Serwacego y słowy na rynku tegoż Aktora y drugiego y innych braci z Cechu Janowskiego pokonfundowania iako się z Inkwizycyi w mieście Janowie wysłuchaney pokazało. Na co pozwany przy sądzie takową replikę daie o zabranie skóry że tę skórę kazał zabrać ponieważ to ią pierwey targował Uczciwy Antoni Szulciński y w tey skórze podkupił go Andrzey Piasecki y ta skóra iest za podkupienie iest zabrana. O zadanie zaś temu słowy pozwany wymawia się biorąc się do juramentu żem nie tak mówił y nie w ten sens aby Szymon Peres za chawłę nie wart był alem to mówił że nasze słowa które gadamy nie warte za tę chawłę, ratione zaś wymówienia się ażeby..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "145",
        "pagina": "pag. 70v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Antoni Czernecki (aktor); Andrzej Piasecki (aktor); Adam Sołoniak (cechmistrz kraśnicki, pozwany); Antoni Szulciński (Uczciwy); "
            "Stanisław Kidacz (Sławetny, protestant); Mikołaj Okuń (Sławetny, pozwany)"
        ),
        "kategoria": "Dekret cechowy i apelacja / Protestacja",
        "opis_sprawy": "Dwa wpisy z lipca 1740 r.: 1) dokończenie wyroku w sprawie cechmistrzów janowskich Antoniego Czerneckiego i Andrzeja Piaseckiego przeciw Adamowi Sołoniakowi — sąd nakazuje pozwanemu dać aktorom 4 grzywny za zniewagę i koszta, sądowi 2 grzywny, przeprosić publicznie przy sądzie, siedzieć 2 dni w więzieniu i wydać skórę, a Antoni Szulciński ma przysiąc w piątek, że pierwszy ją targował; pozwany apeluje do Najwyższych Sądów Trybunału Zamoyskiego na kadencję św. Bartłomieja; 2) protestacja z 19 lipca 1740 r. (wtorek przed św. Małgorzatą) Sławetnego Stanisława Kidacza przeciw Sławetnemu Mikołajowi Okuniowi o uderzenie w policzek publicznie w cechu przy kongregacji wszystkich braci.",
        "kwoty_i_podatki": "4 grzywny dla aktorów, 2 grzywny sądowi; apelacja do Trybunału Zamoyskiego",
        "transkrypcja": (
            "70v\n"
            "...pozwanemu ażeby 12 braci z Cechu Janowskiego stanęło przed nim to dopiero miał za nimi mówić którey postpozycyi braci Sąd gani gdyż nie tylko w jurysdykcyi braci swych maiących nie godzi się postporować a dalekosz bardziey obcych, Sąd między Stronami Sprawy przesłuchawszy y z Inkwizycyi wyrozumiawszy nakazuie ażeby pozwany dał Aktorom za postpozycyą omieszkanie y koszta prawne grzywien cztery Sądowi grzywien dwie y publice przy Sądzie aby Aktorów przeprosił po oddaniu eo instanti grzywien tak Aktorom tudzież y Sądowi za postpozycyą pozwany dwa dni więzienia siedzieć. Antoni zaś Szulciński ma jurament wykonać w przyszły Piątek iako tę skórę pierwey targował niż Andrzey Piasecki tę zaś skórę aby eo instanti pozwany kazał wydać Aktorom. Co się zaś tycze dawnych zapisów które Aktorowie prezentowali ponieważ Sąd nie uznał aby takowe praeiudicatum uczynić mieli tutejsi Cechmistrze z Bracią swemi więc moc wolnemi ich czyni tym sądem Aktorowa strona kontentowała się strona zaś pozwana appellowała do Naywyższych Sądow Trybunału Zamoyskiego na kadencyą Świętego Bartłomieja.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia ante Festum Sanctae Margarithae pxa 1740 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Stanisław Kidacz solennie z wielkim żalem protestował przeciw Sławetnemu Mikołajowi Okuniowi iż on zapomniawszy bojaźni Bożey y miłości bliźniego dał protestantowi policzek bez dania okazyi publice w cechu przy kongregacyi wszystkich braci których protestant będzie miał na świadectwo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "146",
        "pagina": "pag. 71",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Lewkowa Eliaszowiczowa (Niewierna, aktorka); Józefowa Wilkowa (Uczciwa, wdowa, pozwana); "
            "Gitla Jakubowa (Niewierna, córka Jakubowa, obywatelka lubartowska, manifestantka); "
            "Gierszon (Niewierny, obywatel kraśnicki, współmanifestant); Franciszek Potokowicz (Sławetny, pozwany)"
        ),
        "kategoria": "Dekret o dług / Manifestacja lubartowska",
        "opis_sprawy": "Dwa wpisy z 19 lipca 1740 r.: 1) wyrok w sprawie Niewiernej Lewkowej Eliaszowiczowej przeciw wdowie Józefowej Wilkowej o koszulę i 4 zł — pozwana odebrała chustkę za 28 gr, więc sąd nakazuje jej oddać aktorce w przyszłą niedzielę 2 zł, a spór o drugą koszulę rozstrzygnie się po zeznaniu Maryi; 2) manifestacja Niewiernej Gitli córki Jakubowej obywatelki lubartowskiej wraz z Niewiernym Gierszonem obywatelem kraśnickim przeciw Sławetnemu Franciszkowi Potokowiczowi o pożyczony przed 5 laty 1 czerwony złoty (z którego wg testimonium z Lubartowa wzięto tylko 8 zł) — żądają zwrotu czerwonego złotego z prowizją za 5 lat.",
        "kwoty_i_podatki": "4 zł (chustka za 28 gr, nakaz 2 zł); 1 czerwony złoty z prowizją za 5 lat (odebrane 8 zł)",
        "transkrypcja": (
            "71.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyj między Niewierną Lewkową Eliaszowiczową Aktorką a Pozwaną Uczciwą Jozefową Wilkową Wdową ato ratione koszuli y święcenia za którą koszulę Aktorowa sobie pretenduje złotych cztery. Sąd między Stronami Sprawy Wyrozumiawszy iako się z mowy samey od pozwaney pokazało że odebrała chustę za złotych 2 gr 8 a nie oddała tylko 2 gr więc Sąd tego pozwaney nakazał bez obrazy Pana Boga że stron aby dała Aktorce złotych dwa w przyszłą da Bóg niedzielę ratione zaś drugiey koszuli którą pretenduje Aktorka u pozwaney która się odwołuje na świadectwo Maryi że ią ona miała stoczyć więc ta powołana ma się za tą kobietą względem rozchodzić co Sąd zważywszy kto będzie winien tey koszuli to ią będzie płacić powinien.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem y Aktami Ninieyszemi przysięgłemi teraz osobiście stanąwszy Niewierna Gitla Córka Jakubowa Obywatelka Lubartowska wespół z Niewiernym Gierszonem Obywatelem Kras: którzy się manifestowali przeciw Sławetnemu Franciszkowi Potokowiczowi który pomienioney Gitli pożyczonym sposobem wziął czerwony złoty y miał w prędkim czasie oddać za który czerwony złoty zostawił na czynsz nie wiedzieć siła gdyż do zeznania pomienionego Franciszka Potokowicza nie masz za to zaś należało pomienioney Gitli według Testimonium z Lubartowa nie wzięto tylko złotych 8. Więc to pomienione manifestantki iterum manifestują się ażeby według affektacyi swey była oddana czerwony złoty z prowizyą za lat 5."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "147",
        "pagina": "pag. 71v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Wojciech Potokowicz (Uczciwy, protestant); Matyasz Fruga [Maciej Fruga?] (Uczciwy, pozwany); Mikołaj Grzymek (pozwany); "
            "Grzegorz Pryciński (Pan, instygator); Gierszyn (Niewierny, zięć Mośka Eliaszowicza); Mosiek Eliaszowicz (teść Gierszyna); "
            "Benedykt Strzałkowski (burmistrz); Szymon Marszałek (deputat); Andrzej Sadowski (pisarz); Andrzej Boguta (Uczciwy, taksator); "
            "Kazimierz Biegaj (pracowity, ze wsi Stróży, skazany); Katarzyna Szydłówna (córka Józefa Szydła, siostra żony Biegaja, skazana); Józef Szydło (ojciec Katarzyny)"
        ),
        "kategoria": "Protestacja / Wizja szkody / Wyrok obyczajowy",
        "opis_sprawy": "Trzy wpisy z lipca 1740 r.: 1) protestacja z 22 lipca 1740 r. (piątek po śś. Małgorzacie i Marii) Wojciecha Potokowicza przeciw Matyaszowi Frudze i Mikołajowi Grzymkowi o wszczęcie kłótni w cechu szewskim i uderzenie w oko; 2) wizja z 18 lipca 1740 r. (poniedziałek przed św. Marią Magdaleną) na afektację Pana Grzegorza Prycińskiego szkody w owsie (na kopę dawnego pojęcia zjedzonego przez konie Niewiernego Gierszyna zięcia Mośka Eliaszowicza) dokonana przez burmistrza Benedykta Strzałkowskiego, deputata Szymona Marszałka, pisarza Andrzeja Sadowskiego i Andrzeja Bogutę; 3) początek wyroku z 21 lipca 1740 r. w sprawie ciężkiego grzechu cielesności pracowitego ze wsi Stróży Kazimierza Biegaja z Katarzyną córką Józefa Szydła (siostrą rodzoną swej żony, dokończenie na pag. 72).",
        "kwoty_i_podatki": "Kopa szkody w owsie",
        "transkrypcja": (
            "71v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta post Festum San: Margarethae Vir: et Mar: proxima 1740 Anno\n"
            "Przed tymże Urzędem stanąwszy personaliter Uczciwy Woyciech Potokowicz solennie się protestował przeciw Uczciwemu Matyaszowi Frugie iż będąc w cechu z M. Frugą y z Mikołaiem Grzymkiem w dzień poniedziałkowy począł mi okazyą dawać iam mu rzekł po coś do mnie day mi pokój w tym widzę co ma iest y iakiego rodu a on mi odpowiedział ugodziwszy się ku mnie pierwey a potem na twarz rzucił na czelne oko a quo manifestantur.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda ante Festum Sanctae Mariae Magdalenae pxa 1740 Anno\n"
            "Na Affektacyą Pana Grzegorza Prycińskiego wyjechała Urzędowa Wizya do szkody w owsie którey szkody uznali niżej pomienieni na kopę dawnego pojęcia zarówno tak y świeżego którego pojedzenia świeżego iest znaczna szkoda od koni Niewiernego Gierszyna zięcia Mośka Eliaszowicza na którey wizyi byli Sławetni Mężowie Benedykt Strzałkowski Bur: Kras:, Szymon Marszałek Deputat, Andrzey Sadowski Pisarz y Uczciwy Andrzey Boguta.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quinta ante Festum Sanctae Mariae Magdalenae pxa Anno Dni 1740\n"
            "W sprawie popełnioney pracowitego ze wsi Stróży Kazimierza Biegaja [przekreślone: Bienika] z Katarzyną Jozefa Szydła córką [nadpisane: a do tego córką siostry rodzonej żony] także Kazimierz Biegaj maiąc żonę swą własną grzech cielesności płodził przez czas niemały iako się widomie ten grzech wyiawił gdyż żoną obciążoną Sąd zważywszy tak ciężki występek prze-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "148",
        "pagina": "pag. 72",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Kazimierz Biegaj (skazany); Katarzyna Szydłówna (skazana); "
            "Iwan Bazylowicz (pracowity, Rusin, krawiec z miasta Sokoła spod Lublina, obdukowany); "
            "Matyasz Łata (pracowity, ze wsi Blinowa / Suligostowa?, pozwany z pomocnikami)"
        ),
        "kategoria": "Wyrok karny (kazirodztwo) / Obdukcja rany",
        "opis_sprawy": "Dwa wpisy z lipca 1740 r.: 1) dokończenie wyroku w sprawie Kazimierza Biegaja i Katarzyny Szydłówny — za grzech z rodzoną siostrą żony oboje skazani na plagami rózgami w mieście przez pięć piątków i na Stróży cztery razy po sto rózg (w miarę powrotu do zdrowia); 2) obdukcja z 27 lipca 1740 r. (środa po św. Annie) pracowitego Iwana syna Bazylego Rusina krawca z miasta Sokoła spod Lublina (rana na lewej skroni głowy, za uchem na 2 członki, kijem lipowym po prawej i lewej łopatce, pod lewą łopatką 3 razy krwią zaszłe), który oskarża pracowitego Matyasza Łatę i jego pomocników ze wsi Blinowa [Suligostowa?] o pobicie za miastem blisko domu Księży Kraśnickich w wąwozie na Gościńcu Sandomierskim.",
        "kwoty_i_podatki": "Kara chłosty (po sto rózg)",
        "transkrypcja": (
            "72.\n"
            "...ciw przykazaniu Bożemu że własną maiąc żonę y też wiedząc że własną siostrę rodzoną żony swey iako się z Inkwizycyi pokazało grzech cielesności płodził a swey żony własney za nic miał. Więc za ten popełniony występek Sąd nakazuie aby mieczem karany tey zaś na dworze tutejszym karę takową ażeby po popędzeniu iak przyjdzie do zdrowia była karana rózgami przez pięć piątków w mieście raz a na Stróży razy cztery a każdym razem ażeby po sto rózg wzięła.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta post Festum Sanctae Annae pxa Anno Dni 1740\n"
            "Obdukcyja pracowitego Iwana Syna Bazylego Rusina Krawca z Miasta Sokoła spod Lublina który takowe pokazał rany na głowie lewey stronie głowy iedną ranę nad skroniem wzdłuż trzy razy na trzy członki, drugą ranę pokazał blisko tegoż razu za uchem trzecią na dwa członki dwa razy bitych kijem lipowym obie dwie rany aż do kości, na prawey łopatce raz sini krwią zaszły na piędź dobrą, na lewey ręce łopatce raz sini także na piędź y na boku lewym pod łopatką razów trzy ieden wedle drugiego y krwią zaszłych na trzy członki któremu pobiciu y okaliczeniu dał winę pracowitemu ze wsi Blinowa [nadpisane: Suligostowa] Matyaszowi Łacie y iego pomocnikom ze wsi Blinowa to okaliczenie y pobicie stało się za miastem blisko domu Ich Mościów Księży Krasnickich w wąwozie na Gościńcu Sandomierskim."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "149",
        "pagina": "pag. 72v",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Iwan Bazylowicz (krawiec z miasta Sokoła spod Lublina, instygator); "
            "Jan Tysior (Uczciwy, kotlarz, mieszczanin kraśnicki, świadek); Matyasz Łata (pozwany); "
            "Antoni Płaszczewicz (Sławetnie Urodzony, młodzian, świadek)"
        ),
        "kategoria": "Inkwizycja o pobicie",
        "opis_sprawy": "Inkwizycja z 28 lipca 1740 r. (czwartek po św. Annie) na instancję Uczciwego Iwana Bazylowicza z miasta Sokoła spod Lublina: 1. świadek Jan Tysior kotlarz mieszczanin kraśnicki zeznaje o bójce między Rusinami a Łatą za Bramą Sandomierską, po czym Łata sprowadził z wozów 3 lub 4 chłopów; 2. świadek Sławetnie Urodzony Antoni Płaszczewicz młodzian zaczyna zeznanie o przyprowadzeniu chłopów przez Łatę (dokończenie na pag. 73).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "72v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta post Festum Sanctae Annae pxa Anno Dni 1740\n"
            "Na Instancyą Uczciwego Iwana Bazylowicza z Miasta Sokoła spod Lublina wysłuchana iest Inkwizycyą którey Inkwizycyi sequitur tenor talis:\n"
            "1mus Testis Uczciwy Jan Tysior Kotlarz Mieszczanin Krasnicki Sub Juramento pectorali zeznał że ia trafunkiem wyszedłem za Bramę Sandomierską tegom nie widział ani słyszał z czego się hałas między Rusinami y między Łatą stanoł tylko widziałem że się już wszyscy trzech za czupryny wodzili y w tey bitwie wodząc się za czupryny wszyscy 3 upadli potym z ziemi powstawszy bili się pięściami, potym Łata odszedł od Rusinow y do Miasta poszedł tego nie mogę dowodnie pamiętać siłę z sobą przyprowadził ludzi czyli trzech czyli czterech y za bramy w dni połamał kię z płotów a Łata ułomał kiy na wozie którym wozie wiózł żyd do Szewcowa należący, jeszcze ia rzekłem temu Rusinowi nim był okaliczony że przy nas stój nie bój się a ten Rusin od nas poszedł y począł uciekać chciał za płot na ogrod uciec ale był dużo pijany nie mógł przez płot przelazł tenże Łata z temi swemi pomocnikami bili y poranili tegom nie mógł uważać który z nich tego Rusina okaliczył.\n"
            "2dus Testis Sławetnie Urodzony Antoni Płaszczewicz Młodzian Sub Juramento pectorali zeznał że początku tego hałasu nie wiem alem to wi-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "150",
        "pagina": "pag. 73",
        "data_rok": "1740",
        "osoby_i_podmioty": (
            "Antoni Płaszczewicz (świadek); Matyasz Łata (pozwany); Iwan Bazylowicz (poszkodowany Rusin); "
            "Franciszek Janczyk (Uczciwy, szewczyk, młodzianek, świadek); "
            "Jan Politański (Szlachetnie Urodzony Pan, manifestant); Franciszek Rosidło (Sławetny, rezydent kraśnicki, pozwany)"
        ),
        "kategoria": "Inkwizycja / Manifestacja szlachecka",
        "opis_sprawy": "Dwa wpisy z lipca 1740 r.: 1) dokończenie inkwizycji Iwana Bazylowicza — zakończenie zeznań Antoniego Płaszczewicza (jak Łata z 4 chłopami gonił pijanego Rusina przez ogrody i dwa razy uderzył go kijem w głowę aż krew wytrysnęła) oraz zeznanie 3. świadka Uczciwego Franciszka Janczyka szewczyka młodzianka (jak Łata ułamał kija z wozu lisowego i tym kijem ranił Rusina); 2) początek manifestacji z 29 lipca 1740 r. (piątek po św. Annie) Szlachetnie Urodzonego Pana Jana Politańskiego przeciw Sławetnemu Franciszkowi Rosidle rezydentowi kraśnickiemu (ciąg dalszy na pag. 73v).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "73.\n"
            "...dział że Łata przyprowadził chłopów z sobą czterech a sam był piąty ten Rusin przy nas stał w bramie gdyż był deszcz duży potym ten Rusin zobaczywszy chłopów poszedł ku swoim wozom ci chłopi y Łata za nim poszli ten Rusin przez ogrody uciekał my wołali na niego do nas nie uciekay ale nie mógł uciekać gdyż był pijany ci chłopi dogoniwszy bili iako się im podobało co widząc my wielkie zabijanie jeszcze ia na postrach wyrwałem kłonicę alem nią nikogo nie uderzył y odegnaliśmy tych chłopów od Rusina my się zostali na pagorku a Rusin przed nami poszedł a Łata za nim tak prędko wdarł Rusin w dół iak zaraz Łata dwa razy w głowę kijem uderzył Rusina a za każdym razem krew wybryzgała y Pan Bóg wie gdyby my go byli nie obronili to by go bez mała y nie zabili byli.\n"
            "3tius Testis Uczciwy Franciszek Janczyk Szewczyk Młodzianek Sub Juramento pectorali zeznał że idąc do kossarta Łata przyszedłszy do wozu ułamał sztukę lisowego kija y tym kijem uranił iego co zaś inne pobite razy to otrzymał od tych chłopów.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria 6ta post Festum Sanctae Annae pxa 1740 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Szlachetnie Urodzony Pan Jan Politański Solennie się manifestował przeciw Sławetnemu Franciszkowi Rosidłowi Rezydentowi na ten czas Krasnickiemu iż on zapomniawszy bojaźni..."
        ),
        "link_swa": LINK_SWA,
    },
]

combined = part5 + records_part6

with open("/home/ubuntu/workspace/Gen/main_data_j31_part6.json", "w", encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j31_part6.json: {len(combined)} rekordów (skany 1-{len(combined)}).")
