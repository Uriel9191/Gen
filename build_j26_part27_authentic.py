#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 27 (skany #651-#675) — Pełna transkrypcja dyplomatyczna Jednostki 26
(fol. 318v-330v, lata 1734-1736).
Tworzy main_data_j26_part27.json na bazie main_data_j26_part26.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part26.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 650, f"Oczekiwano 650 skanów, jest {len(main_data)}"

part27_scans = [
    {
        "nr_skanu": 651,
        "pagina": "fol. 318v",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Mikołaj Okuń / Okuniowi], [Michał Grymuza / Aktorowi], [Adam Posoniacki / Adah Posoniacki?], [Szymon Iwanicki / Iwanickiego], [Stanisław Pyzik / Pyzika]",
        "kategoria": "Dekret / Inkwizycja",
        "opis_pozycji": "Dokończenie wyroku w sprawie rozliczeń cechu szewskiego przeciwko Mikołajowi Okuniowi (grzywny, wosk do kościołów św. Anny i Ducha Świętego, skarga Adama Posoniackiego o grabież); poniżej inkwizycja z instancji Szymona Iwanickiego (zeznanie Stanisława Pyzika o wywozie zboża ze młyna).",
        "kwoty": "2 grzywny, 1 grzywna, 20 grzywien (wadium), 1 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Braci bez dokumentow iako mu zadano Aktorowi ma\n"
            "tesz dac Aktorowi Grzywny. Na zadanie zas Aktora\n"
            "po smierci ze zaukaszwa y skur rznienia ktore słowas pozwa\n"
            "zadał Aktorowi a tego niedokazał zato ma dac per dium\n"
            "parti et Juditio grzywien dwie Ma Wosku funt ieden do S[w.]\n"
            "Anny a Ołtarza tegosz Cechu. Adah [Adam?] Posoniacki za\n"
            "ma dac grzywne Stronie iedney Aktorowi II Sądowi I zo\n"
            "wazył grabic bez pozwu dania ani zadnego rozsądku ia[k]\n"
            "w Cechu zate – gu Urzędni. A ponieważ się pokazało ze\n"
            "Winni Panowie bracia Staw. Cechmistrzowi Okuniowi za I[ch]\n"
            "Cechmistrzostwa Wosk do Cechu nalezący Więc sobie tych br[a]\n"
            "ci niech wykonnotuie aby zapłacili lub tez albo co mu za\n"
            "no ktore Grzywny ydeprekacyą Aktorowi aby uczyniony by[ł]\n"
            "pod Vadiami Wyższemi dwoch Niedziel niedziel y było d\n"
            "w Grzywien dania ratione zas przeniesienia Skrzynki\n"
            "alias Skarbu Braterskiego wtyms się do dalszego Czasu\n"
            "rezerwuje gdzie Braci Cechowy do tegosz konfr[y] przenic\n"
            "będzie wedle Tych Dekretow Contentowałasię Strona iako Akto\n"
            "rowa tako y Pozwana excepto inny do Strony Są w Dekrecie\n"
            "rażonemi y Pozwany Staw. Mikołay Okun deklarował według [De]\n"
            "kretu Aktorowi oddac na co się swą ręką podpisał\n\n"
            "Sub Eodem Actu\n"
            "Na instancyą Pana Szymona Iwanickiego wysłuchana i[est]\n"
            "Inkwizycyia Sub Juramento recognovit Staw. Stanisław Pyzik z[e]\n"
            "Cłowickiego [Cłowieckiego?] Obcym [sien?] Zarobna [stą?] iyli Workow Zboża pię[c]\n"
            "szusty prozny w Dzień Wtorkowy z tam tąd tak powie\n"
            "dział zem przywiozł Workow Mąki z Otrębami sied[m]\n"
            "tam te Worki wziąwszy na ręce z Krasnika tośmy podoła\n"
            "lebelio aiak ze Młyna to Nas dwoch ledwo mąte[w?]\n"
            "zdeymowali napakowane y to zeznaię zem przy tym [był?]"
        ),
    },
    {
        "nr_skanu": 652,
        "pagina": "fol. 319r",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Rubinkowy Syn / Symon?], [Wojciech Nowiński / Woyciech Nowinski], [Ignacy Stefanowski / organista], [Andrzej Zdybiowicz / Zdyb], [Sebastyan Bartoszek / Bartoszkowi]",
        "kategoria": "Inkwizycja / Protestacja",
        "opis_pozycji": "Dokończenie zeznania o wywozie zboża ze młyna (651); następnie inkwizycja z instancji Żyda Rubinkowego Syna (zeznania Wojciecha Nowińskiego i organisty Ignacego Stefanowskiego o pakowaniu zmoczonej pszenicy do młyna); protestacja sławetnego Andrzeja Zdybiowicza przeciw Sebastyanowi Bartoszkowi o publiczne znieważenie.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "że niebył kiedy mellt iako Zyta tak pszenice y inne[go]\n"
            "żadnego Zboża [s.?] miał Mąki był przywołany do psze[ni]\n"
            "cy wooru ktorey niemogłem rękami ustrząsnąc az mo po[m]\n"
            "Siekury powycie y toporzyskiem z Breloną pszenice z[a]\n"
            "ra nabierałem we Cwiert na dwoiałem\n\n"
            "Actum Crasnicy Coram Officio Advocatiali et Scabi\n"
            "nali Jurato Crasnicensi Feria 4ta post Festum Con\n"
            "versionis S. Pauli 1734 Ano\n"
            "Na instancyą Niewiernego Syna Rubinkowego wysłuchana iest\n"
            "Inkwizycyia Pan Woyciech Nowinski Zeznał Słowy Ale Jura\n"
            "mentu nie wykonał ze widział co pszenice do Młyna pogann\n"
            "iał Ktorey pszenice y Zyta było Korcy szesc y to zeznał ze\n"
            "to Zboże pakowane było suke y to zeznał ze to Zboże było\n"
            "czyli w Pięciu czyli w Więcey Workow y ton widział ze dwadw[a]\n"
            "ten z sobą prozne wziął w ktore wziąwszy Kobiałkę Zleguminą na\n"
            "to com zeznał y więcey swiadkow stawic iest\n\n"
            "Sub Eodem Actu\n"
            "2dus Testis Pan Ignacy Stefanowski organista Sub Juramento pectorali\n"
            "Zeznał zem Widział pszenice co pakował Rubinkow Syn iesczem y sam\n"
            "pomagał fasowac duzo Skropioną ze aż Woda na podłogze\n"
            "pod Workiem co zas sile mogło byc tey pszenice tego niewiem\n"
            "y sile Workow Zboża było y sile zawiozł do Młyna y ze Młyna\n"
            "przywiozł\n\n"
            "Actum Crasnicy Coram Officio Advocatiali et Scabi\n"
            "nali Feria 2da ante Festum Sancti Mathaei Apo\n"
            "stoli proxima 1734 Anno\n"
            "Przed tymze Urzędem personaliter Stanąwszy Sławetny\n"
            "Andrzey Zdybiowicz z Wielkim Zalem protestował się\n"
            "przeciw Sobestyanowi Bartoszkowi ktory protestanta"
        ),
    },
    {
        "nr_skanu": 653,
        "pagina": "fol. 319v",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Andrzej Zdybiowicz / Zdyb], [Sebastyan Bartoszek / Sobestyan Bartoszek], [Grzymkowa wdowa / Grzymkowa], [Czostkowicz / Czosnkowiczowa?], [Grzymek szafarz / Grzymek]",
        "kategoria": "Protestacja / Dylacja / Inkwizycja",
        "opis_pozycji": "Ciąg dalszy protestacji Andrzeja Zdybiowicza przeciw Sebastyanowi Bartoszkowi o klątwy ('300 diabłow') i awanturę przy rezydencji; dylacja sądu złożonego z nakazem stawienia świadków pod zakładem 10 grzywien; zeznanie świadka Jana [?] o kłótni w domu Grzymkowej wdowy na półgarncu piwa (wzmianka o szafarzu i wójcie Piaskowym).",
        "kwoty": "10 grzywien (zakład)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "niewinnie znieważył przy tak Wielu Ludzi na co protestant ma Swia\n"
            "dectwo protestantowi bez dania Okazyi tak prędko wszedłszy do\n"
            "Izby kazał ziesc Nro 300 diabłow czego ty na Gospodzie opienię\n"
            "dze upominasz się ty sobie twoia rzecz na Rezydencyi siedziec\n"
            "co nie tylko raz ale kilka razy łupał y beształ\n\n"
            "Actum Crasnicy Coram Officio Composito Jurato Crasni\n"
            "censi Feria 6ta post Festum Sancti Mathaei Aposto\n"
            "li Proxima 1734to Anno\n"
            "W sprawie y Akcyi między Sławetnym Andrzeiem Zdybiowiczem\n"
            "Aktorem a Pozwanym Ucciwy Sobestyanem Bartoszkiem\n"
            "ato ratione według protestacyi y Kazania Aktorowi zies[c]\n"
            "Nro 300 diabłow w tey Sprawie daie się dyllacya do Soboty na\n"
            "zaiutrz po Akcie dzisieyszym y Aby Obiedwie Strony Swia\n"
            "dectwo stawili aby bez pozwow pod temi terminami Stawali\n"
            "pod zakładom Grzywien Nro 10 per medium parti et Ju\n"
            "dicio ktora by Strona niestanęła\n\n"
            "Actum Coram Officio Composito Jurato Crasnicensi Die\n"
            "Sabbathi Proxima 1734to Anno\n"
            "Na instancyą Sławetnego Andrzeia Zdybiowicza wysłuchana iest Inkw[i]\n"
            "zycyia ze Zdybiowicza prosiła Grzymkowa Wdowa y mnie Czosnkowiczo[wą?]\n"
            "wą na pulgarca piwa y tam mowił Grzymkowey aby się starała o 21\n"
            "tych Nro 10 co słyszał Bartoszek y Wyszedłszy przyszedł z Grzym\n"
            "kiem Szafarzem Grzymek rzekł do Zdybiowicza co Waszec masz\n"
            "do Matki moiey ze się iey upominasz na Gospodzie opieniądze co\n"
            "odpowiedział ze ia twoiey Matce niechcę krzywdy tylko w dobry sposo[b]\n"
            "iey mowiłem Potym prosił Grzymka Zdybiowicz ktoc ci to dał\n"
            "znac gdysz cię tu niebyło kiedym z Matką twoią mowił tak\n"
            "Grzymek odpowiedział ze mi Wuyt Piaskowy dał znac ia[k]\n"
            "by miałes Waszec publikowac y kazałes iey pieniądze liczy[c]\n"
            "na to odpowiedział Zdybiowicz aby ten co powiedział aby ziadł"
        ),
    },
    {
        "nr_skanu": 654,
        "pagina": "fol. 320r",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Andrzej Zdybiowicz / Zdyb], [Sebastyan Bartoszek / Bartoszkowi], [Piotr Poskowicz / Piort Poskowicz], [Grzymkowa / Grzymkowa Stara]",
        "kategoria": "Inkwizycja / Dekret",
        "opis_pozycji": "Dokończenie zeznań (świadek Jan/Grzymkowa oraz 2. świadek Piotr Poskowicz o prośbie Zdybiowicza: 'day mi pokoy człowiecze' i odpowiedzi Bartoszka 'bij mnie ty chocies Burmistrz') oraz wyrok: za obrazę burmistrza Bartoszek skazany na po 2 grzywny do kaplicy Matki Bożej Różańcowej, dworowi, aktorowi, stronie i sądowi oraz tydzień więzienia o chlebie i wodzie z przeprosinami.",
        "kwoty": "po 2 grzywny (kaplicy, dworowi, aktorowi, stronie, sądowi = 10 grzywien)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "10 diabłow Bartoszek kazał na Odwrot ziesc Zdybiowiczowi ktocie\n"
            "Burmistrza publikowali ty Zarowno tom widziała ze Bartoszkowi\n"
            "uderzył trzy razy laseczką wgłowę więcey niesłyszałam gdysz Odesz\n"
            "łam\n\n"
            "2dus Testis Ucciwy Piotr Poskowicz tacto pectore zeznał ze się An\n"
            "drzey Zdybiowicz prosił y uchodził mowiąc ze zmiłuy się com ci\n"
            "winien żegnał się przed Bartoszkie[m] y mowił day mi pokoy człowie\n"
            "cze a On ręką kiwał biy mnie ty chocies Burmistrz ia się ciebie nie\n"
            "boię\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Andrzeiem Zdybiowiczem\n"
            "Aktorem a Pozwanym Ucciwy Sobestyanem Bartoszkiem ato ra\n"
            "tione Zpublikowania na Gospodzie bez dania Okazyi Aktora zniewo\n"
            "zasiadawszy tylko z Grzymkową Starą na pulgarcu piwa siedząc iako\n"
            "się z Inkwizycyi pokazało ze Ubeształ y kazał ziesc nieraz nie\n"
            "dziesięc po kilka dziesiąt diabłow y w Ocży lał Aktorowi y bic\n"
            "kazał się bic co Aktor lubo niemogąc zcierpiec swey niewinney\n"
            "Konfuzyi uderzył Aktor pozwanego laseczką trzy razy wgłowę Sąd\n"
            "ninieyszy Sprawy między Stronami zwazywszy nakazuie aby pozwa\n"
            "ny za Aktorowę publikę bez dania Okazyi dał luboby był więcey\n"
            "zasłużył gdyby był iego nieuderzył Aktor więc ma dac do kapli\n"
            "ce Matki Nayswiętszey Rożańcowy Grzywien dwie Dworowi Grzy\n"
            "wien dwie Stronie za koszta prawne y Omieszkania także y publi\n"
            "kę dwie Sądowi dwie y więzienia tydzień założony siedziec\n"
            "z ktorego niewynidzie dotąd poko się niezgodzi albo nie odda\n"
            "grzywien iako są naznaczone po wysciu zas z Więzienia aby de\n"
            "prekacyą Aktorowi Godnemi ludzmi uczynił w domu Jego y Sądowi\n"
            "gdyż to iest Całego Sądu Konfuzya Burmistrza konfundowac bez\n"
            "dania Okazyi"
        ),
    },
    {
        "nr_skanu": 655,
        "pagina": "fol. 320v",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Kazimierz Stachowicz / Kazimirz Stachowicz], [Jan Małborski / Jan Malborski], [Szymon Dudek / Dudka], [Mikołaj Okuń / Mikołay Okun], [Michał Grymuza / u Grymuzy]",
        "kategoria": "Inkwizycja",
        "opis_pozycji": "Inkwizycja z instancji Kazimierza Stachowicza: zeznanie 1. świadka Jana Małborskiego o bójce wywołanej po pijanemu u Mikołaja Okunia w obecności Szymona Dudka na tle rozliczeń superaty cechu szewskiego (20 zł u Grymuzy) i o wygonieniu z chatupy obcasem.",
        "kwoty": "20 zł, 1 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Advocatiali et Scabi\n"
            "nali Jurato Crasnicensi Feria 6ta ipso Festo Sancti\n"
            "Gregorii Papae Proxima 1734 Anno\n"
            "Na Instancyą Ucciw[e]go Kazimirza Stachowicza wysłuchana iest\n"
            "Inkwizycyia\n"
            "1mus Testis Ucciwy Jan Malborski tacto pectore recognovit że\n"
            "przyszedłszy Kazimirz Stachowicz z Szymonem Dudkiem w dom\n"
            "Sław. Mikołaia Okunia z iakiey racyi tego niewiem z sobą przy\n"
            "szli podpili mowa między niemi była taka ze Superata iest\n"
            "u Grymuzy Zło: Nro 20 a Stachowicz to odpowiedział czemuż\n"
            "u ciebie niemasz iakąsz ia mam miec superatę kiedym niewziął\n"
            "tylko Złoty ieden. W tym się przemawiając między sobą o pul\n"
            "złotego aby był Kazimirz Stachowicz dał co ich niemiał 200 [?]\n"
            "raz Oddac a Mikołay Okun co instanci kazał mu ich dac\n"
            "z tego zwadka poszła zes mi naszedł na Chałupę y Uderzy[ł]\n"
            "Kazimirza Stachowicza Obcasem przez barki co mu Swiadeko[w?]\n"
            "darł y Kazimirza prosił aby z Izby wyszedł Kazimirz nie\n"
            "chciał wynisc tam się mu dostało wgębę raz a wadząc się\n"
            "między sobą niemychowałem sile mu się dostało tom widział\n"
            "ze Okunia powalił w kąd y uderzył go pięscią. Juz prawie\n"
            "wypchnąwszy Kazimirza z Izby na Dwor niewiem gdzie się\n"
            "podział Okun wyszedł za nim na Dworze się bili z Izby\n"
            "wyszedłszy w ręce y tam ich rozwadzałem wydzierałem pachoł\n"
            "ka Kazimirzowi y wydartem był potym mnie znowu Ka\n"
            "zimirz wydarszy tegosz pachołka uderzył nim Okunia w rę\n"
            "kę y tom widział ze Kazimirza Syn Mikołaiow pazyterem\n"
            "z tyłu bił potym wziąwszy ia temu pachołka poszedłem\n"
            "do Domu Więcey niewiadomy iestem y tom widział że\n"
            "z nosa krew cedził"
        ),
    },
    {
        "nr_skanu": 656,
        "pagina": "fol. 321r",
        "data_rok": "1734",
        "osoby_i_podmioty": "[Sebastyan Stachowicz / Sebastyian Stachowicz], [Michał Grymuza / Michał Grymuza], [Stanisław Kidacki / Stanisław Kidacki], [Kazimierz Stachowicz / Kazimirz Stachowicz], [Mikołaj Okuń / Mikołay Okun], [Maryasz Kruga / Maryasz Fruga?]",
        "kategoria": "Inkwizycja / Dekret",
        "opis_pozycji": "Dalszy ciąg zeznań świadków (1. świadek oraz 2. świadek Maryasz Kruga/Fruga?) w sprawie bójki w cechu szewskim z udziałem Sebastyana i Kazimierza Stachowiczów, Michała Grymuzy, Stanisława Kidackiego i starszego cechmistrza Mikołaja Okunia; poniżej wyrok sądu na Mikołaja Okunia.",
        "kwoty": "brak (w części pierwszej)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "wysłuchana iest Inkwizycyia ktory Inkwizycyi iest tenor takowy iż po\n"
            "słali Cechmistrzowie posłali po Sebastyana Stachowicza do Cechu ktory przy\n"
            "szedłszy duzo podpity y mowili mu Cechmistrze aby zadosyc uczynił Braci\n"
            "mowiąc mu ze albo się do Cechu day albo za Towarzysza rob. Na ktory to\n"
            "Sebastyanem Stachowiczem ujął się Grymuza y mowił do Cechmistrzow zama\n"
            "ony wielo trunku z braciakami między siebie obracacie co nas w tym wielo\n"
            "krzywdzicie z tego poczęli się wadzic Cechmistrze z Grymuzą y tom widział\n"
            "ze Czapką Grymuza Okunia i mowili sobie z Stanisławem Kidackim Grymu\n"
            "ty łupie ty łupie Kazimirz Stachowicz wyskoczył z zastoła na Izbę tam\n"
            "niewiem ktory go z nich uderzył az upadł o ziemie tylkom to widział\n"
            "ze Cechmistrz Starszy skoczył do Grymuzy y dał mu wgębę po tym obicia\n"
            "poszli więcey się nie chałasowali\n\n"
            "2dus Testis Ucciwy Maryasz Fruga [lub Kruga?] Zeznał ze się Okazyia im urosła z Wyroczkowe\n"
            "go a druga z Szarwarkowych pieniędzy ktorych Cechmistrze niedali na pocztę\n"
            "tom widział ze Mikołay Okun czyli razy dwa czyli więcey w gębę uderzył a\n"
            "Kazimirz Stachowicz wyskoczył z stoła y wmieszał się między nich y po\n"
            "tym trasnął go alem nie widział gdzie tylko o ziemię upadł bo był podpity\n"
            "Michał Grymuza wadząc się z Kidackim ty łupie ty łupie potym przyszedłszy\n"
            "Okun do Grymuzy y uderzył go raz wgębę na co Grymuza uderzony odpowie\n"
            "dział tak że Panowie Cechmistrze do Cechu chodzic posiłki co ich daiecie\n"
            "na co Grymuzie Cechmistrze odpowiedzieli ze wam tak potrzeba robic bo macie\n"
            "Izby wielkie y naprawa a kiedy co do Cechu dac to niemacie\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Michałem Grymuzą y Ucciwym Kazimi\n"
            "rzem Stachowiczem Aktorami a Pozwanym Sław. Mikołaiem Okuniem\n"
            "Cechmistrzem Konszu Szewskiego ato ratione pobicia Aktorow w do\n"
            "mu swoim iako Obductia y Inkwizycyia swiadczą ze pozwany Akto\n"
            "row pobił lubo się z Inkwizycyi pokazało ze się Aktorowie wadzili\n"
            "z Sławetnym Stanisławem Kidackim ale się do bicia żadnego niepobira\n"
            "li y Owszem iako prędko pobici zostali tak zaraz prawie iakoby podzię\n"
            "kowawszy rozeszli się Sąd między Stronami Sprawy wyrozumi[a]\n"
            "wszy nakazuie Pozwanemu ponieważ się z Inkwizycyi pokazało\n"
            "ze trzech pobił dwoch Aktorow y Sebastyana Stachowicza co Sąd"
        ),
    },
    {
        "nr_skanu": 657,
        "pagina": "fol. 321v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Kazimierz Stachowicz / Kazimirz Stachowicz], [Michał Grymuza / Michał Grymuza], [Mikołaj Okuń / Okunia], [Jakub Gorajski / Jakub Gorayski], [Szymon Dudek / Szymon Dudek]",
        "kategoria": "Dekret / Apelacja",
        "opis_pozycji": "Dokończenie dekretu przeciwko Mikołajowi Okuniowi (grzywny dla Kazimierza Stachowicza i Michała Grymuzy, dwa dni więzienia, apelacja pozwanego do Trybunału Zamojskiego); poniżej wyrok z 1736 r. w sprawie Jakuba Gorajskiego przeciw Szymonowi Dudkowi o dług 22 zł 10 gr (zasądzono 18 zł w trzech ratach i zwrot skóry końskiej) oraz początek sprawy Izraela Srugi przeciw Piotrowi Poskowiczowi.",
        "kwoty": "1 grzywna, 2 grzywny, 22 zł 10 gr, 18 zł (3 raty po 6 zł), 6 zł 10 gr",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "w tym naganę daie ze innym sposobem powinni był karac z Cechu niebi[c]\n"
            "winili albo prosic o Sąd nanich za to ze się ważył bic iescze podczas\n"
            "Swiąt Chwalebnych co Aktor musiał chodzic po Sądach Obelgę odbic ma\n"
            "y do tych czas sam sobie sprawiedliwosc ręką uczynił za co ma dac\n"
            "Aktorowi naprzod Kazimirzowi Stachowiczowi lubo żadnego razu sinie\n"
            "go niepokazał ale iednak ze był Uderzony az o ziemię upadł Grzywnę ie\n"
            "dnę drugiemu Aktorowi Michałowi Grymuzie ma dac Grzywien dwie\n"
            "za koszta prawne bul y wstyd chodząc z Okiem podbitym przez Swięta\n"
            "Więzienia dwa dni dobrowolnego siedziec aby się napotym niewa\n"
            "żył sam sobie Sprawiedliwosci nieczynił Odprawiwszy Więzienie y Grzy\n"
            "wny Oddawszy według Dekretu naznaczonego ma Aktorow przepro\n"
            "sic przy Kongregacyi Braci Tym Dekretem Strona Pozwana niekontento\n"
            "wała się ale sobie Appellowała do Naywyższych Sądow Trybunału Zamoyskie\n"
            "go na Kadencyą Nawrocenia Swiętego Pawła\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria Sexta ante\n"
            "Dominicam Novi Anni Proxima 1736 Anno\n"
            "W sprawie y Akcyi między Niewiernym Jakubem Gorayskim Aktorem a Po\n"
            "zwanym Szymonem Dudkiem ato ratione długu przyznanego Złotych\n"
            "Nro 22 y gr 10 na ktore Złotych 22 y gr 10 wziął Aktor pozwanemu\n"
            "Skurę końską przez co według mowy pozwanego iako się żalił zebym\n"
            "był tą Skurą mogł zarobic y do tych czas długu co Oddac Sąd między\n"
            "Stronami Sprawy wyrozumiawszy nakazuie aby pozwany Oddawał\n"
            "ratkami Złotych Osimnascie a za Skurę wytrąca Sąd Złotych Cztery\n"
            "pierwszą ratkę na Nawrocenie Swiętego Pawła w Roku Ninieyszym 1736 Zło\n"
            "tych 6 gr 10 Drugą ratkę na Swiątki Złotych 6 Trzecią ratkę na\n"
            "Swięty Serwacy Złotych 6 Ktore ratki aby pozwany punktualnie\n"
            "Oddawał według Czasow naznaczonych to się Ninieyszym Dekretem\n"
            "nakazuie pod Grzywnami 6cią per medium Stronie y Sądowi y Wiezie\n"
            "nia za ktorą Tydzień siedziec gdyby niemiał według Czasu na\n"
            "znaczonego ktorey kolwiek ratki Oddac Salua się Zostawia iednak po\n"
            "zwanego ze bron Boże iakiego upadku na niego albo iakiey prze\n"
            "szkody od Zołnierzow\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Izraelem Srugą Aktorem\n"
            "a Pozwanym Ucciwym Piotrem Poskowiczem ato ratione Skur dwie"
        ),
    },
    {
        "nr_skanu": 658,
        "pagina": "fol. 322r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Izrael Sruga / Izrael Sruga], [Piotr Poskowicz / Piotr Poskowicz], [Tomasz Giziński / Tomasz Gizinski], [Agnieszka Stachowiczowa / Agnieszka Stachowiczowa], [Antoni Szulciński / Antoni Szulcinski], [Wojciech Czostkowicz / Wojciech Czostkowicz], [Walenty Rogulski / Walenty Rogulski], [Jakubowa Młynarka Grzebienna / Jakubowa Młynarka]",
        "kategoria": "Dekret",
        "opis_pozycji": "Dokończenie dekretu w sprawie Izraela Srugi z Piotrem Poskowiczem o dwie skóry (2 zł 15 gr); wyrok w sprawie Tomasza Gizińskiego i Agnieszki Stachowiczowej przeciw Antoniemu Szulcińskiemu o 3 skóry wołowe i spódniczkę zastawioną (wzmianka o Wojciechu Czostkowiczu i 20 zł u miasta za wołu); początek sprawy Walentego Rogulskiego winiarza przeciw Jakubowej Młynarce Grzebiennej o wydanie słodu z kosza.",
        "kwoty": "13 zł 15 gr (półczternasta), 2 zł 15 gr, 10 zł, 5 zł, 20 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "wziętych od Aktora w złotych pulczternastu według powiesci Aktora\n"
            "Według zas powiesci pozwanego ze tylko wziął w pułtrzynastu Zło\n"
            "tych przy ktorym Targu niebyło między niemi nikogo dla zechamowania\n"
            "się pomiędzy sobą zgodzili Sąd między Stronami Sprawy wyrozu\n"
            "miawszy nakazuie aby pozwany Oddał Aktorowi co instanci Złotych\n"
            "dwa y gr 15 nie kaige Obrazy Bozkiey gdyż by był powinien Oddac\n"
            "według Ugody ale ze się z Inkwizycyi pokazało ze te Skury popalone\n"
            "były przez co pozwany lubo miał szkodę krowy szkodzic sam sobiewi\n"
            "nien ze Stai wyprawiwszy nie Oddał Aktorowi ani wyrabiac ich by\n"
            "ło widząc ze będzie miał utratę nanich Co się powtornie przykazuie\n"
            "aby te Złotych dwa y gr 15 co instanci Oddał bez dalszey turbacyi\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria 3tia ante Festum\n"
            "Purificationis Beatissimae Mariae Virginis Proxima 1736to\n"
            "W sprawie y Akcyi między Tomaszem Gizinskim y Agnieszką Stachowiczową\n"
            "Panią Aktorami A Pozwanym Ucciwym Antonim Szulcinskim ato\n"
            "ratione Skur trzech ktore Skury takowym sposobem pokupione były na\n"
            "przód na iednę Skurę zastawił Spodniczkę pozwany Aktorowi Item Skur dwie\n"
            "kupionych za pieniądze ktore od wołu zostały za ktore Skury dano Zło\n"
            "tych Nro 10 Sąd między Sprawy Wyrozumiawszy nakazuie aby pozwany Spo\n"
            "dniczkę wykupił swym Kosztem ktorą zastawił y za drugą Skurę aby\n"
            "dał złotych pięc tę Spodniczkę aby co instanci wykupił y za Skurę dał\n"
            "Złotych pięc za Stranę zas Ucciwemu Woyciechowi Czostkowiczowi po\n"
            "nieważ się pokazało ze iest spasione tymisz wołmi y krową więc ma byc\n"
            "zapłacona z tych pieniędzy ktore maią iescze u Miasta za Woła to iest\n"
            "Złotych dwadzieścia\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria Sexta ante\n"
            "Dominicam Quinquagesima Proxima 1736 Anno\n"
            "W sprawie y Akcyi między Walentym Rogulskim Winiarzem Aktorem a\n"
            "Pozwaną Ucciwą Jakubową Młynarką Grzebienną ato ratione\n"
            "wydania Słodu z Kosza y niedania Słodu mieć z czego poswar stanął się\n"
            "między pomienioną y Zadanie Aktorowi Oskardnia ko ukradł Sąd\n"
            "między Stronami Sprawy Wyrozumiawszy nakazuie ponieważ się zarowno słowy nie\n"
            "ucciwenii besztali aby się publice przy Urzędzie przeprosili ratione zas\n"
            "Oskardku ukradzinia co zadała pozwana Aktorowi a z Inkwizycyi"
        ),
    },
    {
        "nr_skanu": 659,
        "pagina": "fol. 322v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Kazimierz Tolarz / Kazimirz Tolarz?], [Jadwiga Młynarczykówna / Jadwiga Młynarczykowna], [Wojciech Żakowski / Woyciech Zakowski], [Anna Bieńkówna / Anna Bienkowna], [Andrzej Zdybiowicz / Zdybiowicz], [Franciszek Kosiołta / Franciszek Kosiolto], [Józef Latoszowicz / Jozef Latoszowicz], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Gawlik / Andrzey Gawlik], [Maryasz Michon / Maryasz Michon], [Mikołaj Grzymek / Mikołay Grzymek], [Wojciech Krawczyk / Woyciech Krawczyk]",
        "kategoria": "Intromisja / Dekret",
        "opis_pozycji": "Dokończenie wyroku w sprawie o słód i oskard; intromisja niwki Kopcowskiej na Podlesiu sprzedanej przez Kazimierza Tolarza i Jadwigę Młynarczykównę małżonkom Wojciechowi i Annie z Bieńków Żakowskim za 100 zł; poniżej skarga Maryasza Michonia ze wsi Stróży przeciw Mikołajowi Grzymkowi (parobkowi Wojciecha Krawczyka) o wydanie 2 zł 15 gr za sukmanę i pobicie parobka na Podlesiu/Piaskach.",
        "kwoty": "100 zł, 2 zł 15 gr",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "pokazało się na kogo innego za tę parę ma kosztow prawne spendować ktore\n"
            "ma Aktor a ten co ukradł Oskard ma tych kosztow rekonpensowac po[d]\n"
            "ratione Słodu zas ieżeli by była iaka szkoda winno za to będzie po[zwana]\n"
            "pozwana sprawic się z swemi swiadkami przed tymze czyi Słod iest\n"
            "tego będzie pretendował\n\n"
            "Actum Crasnicy Coram Officio Composito Jurato\n"
            "Crasnicensi Feria Secunda post Dominicam Remi\n"
            "niscere Proxima 1736 Anno\n"
            "Intromissya Niwki nazwaney Kopcowskiey leżącey na Podlesiu mi[ę]\n"
            "dzy Miedzami z iedney Strony Niwki Pustowiney a z drugiey\n"
            "niwki Słomkowskiey ciągnącey się Swoymi Staiami od drogi przez Po[d]\n"
            "lesie idącey do scieszki przez Niwki Ktora antiquitus bywała y\n"
            "tych Czas iest Ktorą to Niwkę przedali Ucciwy Kazimirz Tolarz [lub Tokarz?]\n"
            "y Jadwiga de genere Młynarczykowna Małżonkowie Ucciwemu Woyciecho\n"
            "wi Zakowskiemu y Annie de gente Bienkownie Małżonkom y\n"
            "Sukcessorom teraz y napotym będącym za Summę Złotych Polskich\n"
            "Sto y z Kosztami daiąc daruiąc y wiecznemi Czasy rezygnuiąc na\n"
            "ktorey Intromissyey byli Sławetni Mężowie Andrzey Zdybiowicz\n"
            "Burmistrz Krasn. Franciszek Kosiołto Jozef Latoszowicz Ławnik\n"
            "Andrzey Sadowski Pisarz Ktorzy według Prawa Maydeburskiego\n"
            "po trzy kroć Obwoławszy przez Opatrznego Andrzeia Gawlika\n"
            "Sługę Mieyskiego pod Zieloną ruzgą Oddali\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria\n"
            "Quarta ante Dominicam Oculi Proxima 1736\n"
            "Przed tenże Urząd personaliter Stanąwszy Pracowity Maryasz Michon\n"
            "będący ze Wsi Struży żalił się Outradzienio alias o zdjęcie z iego\n"
            "dwoch skut iednego przedniego y posledniego Co się pokazało z Inkw[i]\n"
            "zyi na Parobka Mikołaia Grzymka Imieniem Woyciecha Krawczyka\n"
            "ze On pozdeymował Dowiedziawszy się Urząd zema tenże pomienio\n"
            "ny Krawczyk za Sukmanę pieniądze u Mikołaia Grzymka ktorem[u]\n"
            "nakazał dać Urząd aby dał z tych pieniędzy pomienionemu Micho\n"
            "niowi za Jego pracę omieszkania konfuzyą co iego parobka pobita n[a]\n"
            "wsi albo w Piaskach ktory był potwarzył o koła tudziesz Koszta Jego\n"
            "Złotych Dwa y gr piętnascie Ktoremu to Parobkowi za powrot go\n"
            "Jego zostawuie się Saluę aby się tym ludziom upominał ktorzy\n"
            "do tego przywiedli lub z nim ligę mieli a nie dali znac"
        ),
    },
    {
        "nr_skanu": 660,
        "pagina": "fol. 323r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Paweł Chrzanowski / Paweł Chrzanowski], [Reina Koziolanka / Reina Koziolanka?], [Wojciech Wilczyński / Woyciech Wilczynski], [Franciszek Kosiołta / Franciszek Kosiolto], [Wawrzyniec Posoniak / Wawrzyniec Posoniak], [Reszczyna wdowa / Reszczyna], [Mikołaj Okuń / Mikołay Okun]",
        "kategoria": "Inwentarz / Zeznanie",
        "opis_pozycji": "Inwentarz chatupy niegdy zmarłych Pawła Chrzanowskiego i Reiny Koziolanki (trzech małoletnich synów) oddanej w mieszkanie Wojciechowi Wilczyńskiemu (szczegółowy opis drzwi na biegunie drewnianym, kuchenki, komory, pieca kaflowego i chlebowego, okien); poniżej zeznanie Franciszka Kosiołty o ugodzie Wawrzyńca Posoniaka z Reszczyną wdową (naprawa pieca kaflowego 1 zł 10 gr, wylepienie ścian 15 gr, reszta od wieprzka 4 zł 15 gr oraz sprawa kradzionych chust).",
        "kwoty": "1 zł 10 gr, 15 gr, 4 zł 15 gr",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Sub Eodem Actu\n"
            "Inwentarz Chałupy niegdy zmarłych Pawła Chrzanowskiego y Reiny de gente Ko\n"
            "ziolanki [lub Koziotanki?] Małżonkow po ktorych zostało małoletnich trzech Synow Ktorą Chałupę Urząd daie\n"
            "na mieszkanie do Czasu pewnego Ucciwemu Woyciechowi Wilczynskiemu dla\n"
            "tey Chałupie wchodząc Drzwi na biegunie drewnianym z Klamką drewnianą\n"
            "w sieni Kuchenka mała do gotowania iest tamże w sieni Komorka ze drzwiami\n"
            "na biegunie z wrzeciądzem Zelaznym y dwiema skoblami y zasuwą drewnianą tamże\n"
            "w sieni dwoie drzwi iedne do komory z sieni a drugie drzwi na Ogrodek Oboie na\n"
            "biegunach drewnianych wchodząc do Izby drzwi na Zawiasach Krutkich\n"
            "ha... chaczykiem z Izby w Izbie Piec Kaflowy y Chlebowy z Kominem Obadwa\n"
            "piece reparacyi potrzebuią Okien dwoie wiednym tylko iedna szybka zła\n"
            "inne całe w drugim Oknie tylko szyb pięc całych z Izby do Komory drzwi\n"
            "na biegunie drewnianym w komorze Okienko o iedney szybie tamże w komorze\n"
            "słupem belk podparty poszycie nad tą Chałupą Stare duzo zgniłe ie\n"
            "dnak nigdzie dziury wydartey w poszyciu niebyło\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria Secunda\n"
            "post Dominicam Oculi Proxima 1736 Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Sławetny Franciszek Kosi\n"
            "ołto Zeznał iż ia będąc proszonym na Ugodę w pretensyi Ucciwego Wa\n"
            "wrzynca Posoniaka ktorą miał do Reszczyny wdowy na ktorey Ugo\n"
            "dzie bylismy z Sławetnym Mikołaiem Okuniem Cosmy zwazywszy\n"
            "przyznaliśmy Reszczyny Od pieca Kaflowego reparacyi Złoty 1 gr 10 Od lepie\n"
            "nia scian gr 15 reszty winna Zostaje Reszczyna od Wieprzka Wawrzyncowi Posso\n"
            "niakowi Złotych 4 gr 15 Ktore powinna Oddac w tymże Tygodniu\n"
            "ratione zas Chust żydowskich ktore Złodzieie pokradli a tych Złodziejow taż Re\n"
            "szczyna na mieszkanie przyjęła ieżeli się będą Zydzi o te Chusty upomi\n"
            "nali ażeby Reszczyna w tych Chustach Odpowiadała a nie Małżonka\n"
            "Wawrzynca Posoniaka gdysz Ona lubo w swoiey Chałupie mieszkała ale bę\n"
            "dąc Małoletnią prawie w niczym niewolną była"
        ),
    },
    {
        "nr_skanu": 661,
        "pagina": "fol. 323v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Augustyn Zdyb / Augustyn Zdym?], [Maryanna Kozakówna / Maryanna Kozakowna], [Wojciech Wilczyński / Woyciech Wilczynski], [Anna Tokarzówna / Anna Tokarzowna], [Szymon Szankiewicz / Szymon Szankiewicz], [Szymon Marszałek / Szymon Marszałek], [Andrzej Zdybiowicz / Andrzey Zdybiowicz], [Franciszek Wietrzycki / Franciszek Wietrzycki], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Gawlik / Andrzey Gawlik], [Tomasz Tyrawski / Thomasz Tyrawski], [Agnieszka Tyrawska / Agnieszka], [Helena Tyrawczanka / Helena Tyrawczanka]",
        "kategoria": "Taksa targowa / Intromisja",
        "opis_pozycji": "Notowanie cen zboża na targu śródpostnym 1736 r. miary lubelskiej (pszenica ozima 12 zł, jara 10 zł, żyto ozime i jare 10 zł, jęczmień i tatarka 8 zł, owies 6 zł, grochu nie było); intromisja chałupy i ogrodów sprzedanych przez Augustyna Zdyba/Zdyma i Maryannę Kozakównę małżonkom Wojciechowi Wilczyńskiemu i Annie Tokarzównie za 110 zł (przy ogrodach Panien Zakonnych Kraśnickich); początek intromisji połowy sadu Tyrawskiego sprzedanej przez Tomasza i Agnieszkę Tyrawskich Andrzejowi Sadowskiemu i Helenie Tyrawczance.",
        "kwoty": "12 zł, 10 zł, 8 zł, 6 zł (ceny zboża); 110 zł (sprzedaż chałupy)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Consulari Feria\n"
            "Secunda post Dominicam Laetare Proxima 1736 An[no]\n"
            "Targ Srodopostny Każdego in genere Zboża w iakiey Cenie było Ko\n"
            "rzec ieden Miarą Lubelską Pszenica Ozimia bardzo piękna\n"
            "po Złotych Dwanascie Jara Pszenica po Złotych Dziesięc Zy\n"
            "to Ozime po Złotych Dziesięc w Jedney Cenie z Jarym Żyte[m]\n"
            "Jęczmień y Tatarka w iedney że Cenie po Złotych Osm Owie[s]\n"
            "po Złotych Szesc. Groch z Pszenicą Ozimią w Jednym Targu\n\n"
            "Sub Eodem Actu\n"
            "Intromissya Chałupy y Ogroda Quondam Banałkowskiego y Grymuzi[n]\n"
            "skiego Nazwanych Między Miedzami leżących wedle drogi ze dwoch\n"
            "Stron Na szerokosc te Ogrody Są od drogi az do miedze Ogrodow na\n"
            "zwanych Maiowskiego y Fokowskiego na Wzdłusz Od drogi drugiey\n"
            "do Ogroda Piluszkiewiczowskiego należącego do Panien Zakonnych\n"
            "Kraśnickich Ktore Ogrody y Chałupę przedali Ucciwy Augustyn\n"
            "Zdym [Zdyb?] y Maryanna Kozakowna de gente Małżonkowie Ucci\n"
            "wemu Woyciechowi Wilczynskiemu y Annie Tokarzownie Ma[ł]\n"
            "żonkom y Ich Sukcessorom Czasy Wiecznemi Za Summę Zło\n"
            "tych Polskich Sto Dziesięc. Ciż wyżey pomienioni Małżonko\n"
            "wie przedali dali darowali y Wiecznemi Czasy rezygnowali na kto\n"
            "rey Intromissyey byli Sławetni Mężowie Szymon Szankie\n"
            "wicz Szymon Marszałek Andrzey Zdybiowicz Burmistrze\n"
            "Franciszek Wietrzycki Ławnik Andrzey Sadowski Pi\n"
            "sarz ktorzy Według Prawa Maydeburskiego po Trzy\n"
            "Obwoławszy przez Opatrznego Andrzeia Gawlika Sługę Miey\n"
            "skiego pod Zieloną ruzgą Oddali\n\n"
            "Actum Crasnicy Coram Officio Consulari Jurato Cra\n"
            "snicensi Feria Quarta post Dominicam Laetare\n"
            "Proxima 1736 Anno\n"
            "Intromissya Połowy Sadu Tyrawskiego od miedzy Michała Kępy leżącego\n"
            "Ktorą połowę Sadu przedał Sławetny Thomasz Tyrawski y Agnieszka Sławetnemu\n"
            "Andrzejowi Sadowskiemu y Helenie Tyrawczonce Małżonkom y\n"
            "ich Sukcessorom Czasy Wiecznemi Za Summę Złotych y czterdziesci"
        ),
    },
    {
        "nr_skanu": 662,
        "pagina": "fol. 324r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Tomasz Tyrawski / Thomasz Tyrawski], [Andrzej Sadowski / Andrzey Sadowski], [Szymon Szankiewicz / Szymon Szankiewicz], [Szymon Marszałek / Szymon Marszałek], [Andrzej Zdybiowicz / Andrzey Zdybiowicz], [Franciszek Kosiołta / Franciszek Kosiolto], [Michał Grymuza / Michał Grymuza], [Jadwiga Gizińszczanka / Jadwiga Gizinszczanka], [Jan Poskowicz / Jan Poskowicz], [Stanisław Wolak / Stanisław Wolak], [Maryanna Dąbrowczanka / Maryanna Dąbrowczonka], [Józef Latoszowicz / Jozef Latoszowic], [Maryasz Fruga / Maryasz Fruga], [Wojciech Chrzanowski / Woyciech Chrzanowski]",
        "kategoria": "Intromisja / Zeznanie",
        "opis_pozycji": "Dokończenie intromisji połowy sadu Tyrawskiego za 40 zł; intromisja połowy niwki Fokowskiej przy gościńcu sandomierskim (wedle niwki Marcina Cwieki), sprzedanej przez Michała Grymuzę i Jadwigę Gizińszczankę (wdowę po Janie Poskowiczu) Stanisławowi Wolakowi przedmieszczaninowi kraśnickiemu i Maryannie Dąbrowczance za 85 zł; początek zeznania (prezenty) rzeczy kradzionych kupionych przez Maryasza Frugę od chłopca Wojciecha Chrzanowskiego z Wilkołaza (Stanisław/Planeta?).",
        "kwoty": "40 zł, 85 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "czterdziesci ta zaś połowa Sadu iest przedana Oraz y z temi Zagonami ktore są\n"
            "za Sadem do tey że połowy należącemi ciągnącemi się wzdłuż po scieszkę\n"
            "Cisz wyżey pomienioni przedawcy Kupcom swym Małżonkom y ich Sukceso\n"
            "rom przedali dali darowali y Wiecznemi Czasy rezygnowali na ktorey\n"
            "Intromissyey byli Sławetni Mężowie Szymon Szankiewicz Szymon Mar\n"
            "szałek Andrzey Zdybiowicz Burmistrze Krasniccy Franciszek Kosiolto\n"
            "Ławnik Andrzey Sadowski Pisarz Ktorzy z szedszy do pomienionego\n"
            "Sadu Według Prawa Maydeburskiego po trzy kroc Obwoławszy przez Opa\n"
            "trznego Andrzeia Gawlika Sługę Mieyskiego pod Zieloną ruzgą Odda\n"
            "li\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria Tertia\n"
            "post Dominicam Palmarum Proxima 1736 Anno\n"
            "Intromissya Połowy Niwki nazwanej quondam Fokowskiey leżącey Wedle\n"
            "Goscinca Sandomirskiego Wedle Niwki Marcina Cwieki ciągnącey się z jednej\n"
            "Drogi Ray do Sciezki przez Niwki idącey ktorą to połowę Niwki przedał\n"
            "Sławetny Michał Grymuza y Jadwiga de gente Gizinszczonka Małżonkowie ktorą\n"
            "był kupił od Thomasza Tyrawskiego Nieboszczyk Jan Poskowicz primi Voti\n"
            "pomienioney Jadwigi Mąż a drugą połowę Niwki teyże Fokowskiey cis\n"
            "pomienioni Michał Grymuza y Jadwiga Gizinszczonka Małżonkowie iako\n"
            "koy własną reserwowali teyże połowę Niwki przedali Ucciwemu Stanisła\n"
            "wowi Wolakowi Przedmieszczaninowi Krasnickiemu y Maryannie de gente\n"
            "Dąbrowczonce Małżonkom y Ich Sukcessorom Czasy Wiecznemi Za Summę\n"
            "Złotych Osmdziesiąt y pięc dali darowali y Wiecznemi Czasy rezygnowa\n"
            "li na ktorą to Intromissyą Kondescendowali Sławetni Mężowie Szymon\n"
            "Marszałek Andrzey Zdybiowicz Burmistrze Krasniccy Jozef Latoszo\n"
            "wic Ławnik Andrzey Sadowski Pisarz Ktorzy Stata rozmierzywszy\n"
            "na dwie Czesci y Według Prawa Maydeburskiego po trzy kroc Obwoławszy\n"
            "przez Opatrznego Andrzeia Gawlika Sługę Mieyskiego pod Zieloną ruz\n"
            "gą w spokoyną Possessyą Oddali\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria Quarta\n"
            "post Dominicam Paschae Proxima 1736 Anno\n"
            "Prezentacja rzeczy kradzionych ktore był Kupił Ucciwy Maryasz Fruga u\n"
            "Chłopczaka ze Wsi Wilkołaza imieniem nazwanego Woyciecha Chrzano\n"
            "wskiego Planety Ktory Chłopczak powiedział przed pomienionym Mary\n"
            "aszem Frugą aby się nieważał kupic gdysz to niekradzione rzeczy\n"
            "ale mi Matka umarła a Ociec moy mnie Odszedł ktore rzeczy tako"
        ),
    },
    {
        "nr_skanu": 663,
        "pagina": "fol. 324v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Wojciech Chrzanowski / Woyciech Chrzanowski Planeta], [Wojciechowa Tokarzowa wdowa / Woyciechowa Tokarzowa], [Paweł Tokarczyk / Paweł Tokarczyk], [Majer Sendyk / Major Sendyk?]",
        "kategoria": "Inkwizycja / Dekret / Taksa",
        "opis_pozycji": "Dokończenie prezentacji i przesłuchania chłopca Wojciecha Chrzanowskiego Planety z Wilkołaza (zeznanie o rzeczach sprzedanych żydówce w Wierzbicy za 8 zł, krowie wielkiej łysej w Wiśniarni za 8 zł i przedmiotach z szpitale/Urzędowa); wyrok w sprawie między Wojciechową Tokarzową wdową a pasierbem Pawłem Tokarczykiem o ćwierć pola i 2 ogrody; początek taksy rzeczy odebranych od złodzieja (żupan z srebrnymi haftkami, 26 par).",
        "kwoty": "8 zł (za krowę), 26 par haftek",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "we Kabat Czerwony z haftkami Tafmy Niebieskiey Atłasinowy Podwik dwie\n"
            "Jedna Sztuczkowa a druga Lniana płutna cienkiego Fartuch Zielony Chustka\n"
            "łowy Chustka Lniana niewroczonita w ktorey płutna łokci pułtrzecia y prze\n"
            "scieradło Lniane Konopi Kitek trzy Czesanych garsci 40\n"
            "Tenże pomieniony Woyciech Chrzanowski alias Planeta będąc rozgami karany po kto\n"
            "rym karaniu dobrowolnie będąc pytanym powiedział ze Zydowkę w nocy moy Ociec\n"
            "w Chustach ale mi niepokazywał iakie Chusty y iakie rzeczy tenże daley bedąc\n"
            "pytanym o te rzeczy gdzieby ich przedał Ociec iego odpowiedział ze we dwoch m[iey]\n"
            "scach w Urzędowie szlachcicowi na przedmiesciu y w Bychawie na Jarmarku ten\n"
            "daley będąc pytanym powiedział zesmy krowę wielką łysą w Wisniarni ukradl[i] y\n"
            "przedał ią Ociec za Złotych Osm Chłopu z Wirzbicy ale dokumentalnie gdysz n[ie]\n"
            "wiedział czyli był z Wirzbice tenże powiedział ze Szpitalu ziedrone rzeczy po\n"
            "brali iako to grochu trochę mięsa Wołowego dwa sruty słoniny Kawałek fła\n"
            "szkę wodełki tenże powiedział ze w domu widział Kontusz iasny z haftem\n"
            "korustą y to powiedział ze w Urzędowie spodnicę y Kontusz\n\n"
            "Actum Crasnicy Coram Officio Consulari Jurato Crasni\n"
            "censi Feria Tertia post Dominicam in Albis Proxima\n"
            "1736\n"
            "W sprawie y Akcyi między Sławetną Woyciechową Tokarzową Wdową Aktorką\n"
            "a Pozwanym Ucciwym Pawłem Tokarczykiem Pasierbem Aktorki ato\n"
            "ratione Cwierci Pola pozostałey po Nieboszczyku Mężu iey powtorniego Ma[ł]\n"
            "żenstwa z nią tudziesz Ogrodow dwoch y nawozu pułtora Stayka w\n"
            "Roku przeszłym nawiezionego Sąd między Stronami Sprawy wyrozumia\n"
            "wszy nakazuie aby pozwany w niwczym nieprzeszkadzał to iest w z[a]\n"
            "sianiu tak Cwierci iako nawozow do dalszego rozporządzenia między\n"
            "niemi gdysz ta Cwierc iest Onerowana długami własne przy Koszu\n"
            "Sąd daie pozwanemu na Warywo Ogrodek za Oknami nawazy do Sko...\n"
            "Sąd nakazuie aby się żadna Strona z nich nieważyła komu inszemu\n"
            "Gnoiu z podworza karuc na inne pole wywozic co Sąd nie zbrania\n"
            "Ktorey kolwiek Stronie lub Aktorowey lub pozwany wywozic ale tey\n"
            "samey Cwierci\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria Secun\n"
            "da ante Festum Sancti Philippi et Jacobi Apo\n"
            "stolorum Proxima 1736 Anno\n"
            "Taxa Rzeczy Odebranych od Złodzieia Naprzod Zupan z Srebrne[mi]\n"
            "Haftkami par Dwadziescia y Szesc ten Zupan otaxowany bez"
        ),
    },
    {
        "nr_skanu": 664,
        "pagina": "fol. 325r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Majer Sendyk / Major Sendyk], [Franciszek Kwaterowski / Franciszek Kwaterowski], [Maciej Latoszowicz / Maciey Latoszowicz], [Samuel Sowiński / Samuel Sowinski Podstarosci], [Franciszek Radziwił / Franciszek Radziwioł Cieśla], [Adamowa Skatczyna / Adamowa Skatczyna]",
        "kategoria": "Taksa / Protestacja / Inkwizycja",
        "opis_pozycji": "Dokończenie taksy rzeczy od złodzieja (żupan 9 zł, haftki 5 zł, żupan stary 8 zł, tales stary 2 zł, ad rationem 3 zł), oddanych pod opiekę Majera Sendyka synagogi kraśnickiej z własnoręcznym podpisem hebrajskim; poniżej protestacja Franciszka Kwaterowskiego, sługi ks. proboszcza kraśnickiego, przeciw Maciejowi Latoszowiczowi o pomówienie jego i podstarościego Samuela Sowińskiego o kradzież i sprzedaż zboża księżego Żydom, wraz z zeznaniami cieśli Franciszka Radziwiła i Adamowej Skatczyny.",
        "kwoty": "9 zł, 5 zł, 8 zł, 2 zł, 3 zł (ad rationem); 2 tynfy",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "nich dwuch haftek Zło: Dziewięc a Haftki otaxowane Złotych pięc ten Zupan był kapa\n"
            "kowy Chusty cienkiey kirem Zołtym podszyty duzo przechodzony y w kilku miey[sc]\n"
            "ach y przeczach duzo podarty iako na rękawach tako na przodkach y na piersiach Item\n"
            "Żupan starego Sukna nicowany burtą Zieloną podszyty duzo zdezelowany\n"
            "Otaxowany Złotych Osm, Tales Stary Otaxowany Złotych dwa to Rzeczy wy\n"
            "rażone rzeczy Odebrano w Przywodną Niedzielę y Obwoływano na Miescie\n"
            "po trzy razy tak y w Szkole Zydowskiey Ktore rzeczy Odebrał Major Sendyk\n"
            "Synagogi Krasnickiey do siebie Obligował się tych rzeczy dochowac\n"
            "albo in Spatio Niedziel Dwunastu Według Taxy te pieniądze do Schow[a]\n"
            "niu Urzędnego Oddac na co swą ręką podpisał się\n"
            "Dał ad rationem Złotych Trzy [podpis hebrajski: מאיר שמש? / Majer Sendyk]\n\n"
            "Actum Crasnicy Coram Officio Consulari Jurato Crasnicensi\n"
            "Feria Secunda post Dominicam Rogationum Prox. 1736\n"
            "Przed tenże Urząd personaliter Stanąwszy Pan Franciszek Kwaterowski\n"
            "Sługa Przewielebnego JMci Xiędza Proboszcza Krasnickiego Solen\n"
            "nie z Wielkim Zalem protestował przeciw Ucciwemu Maciejowi\n"
            "Latoszowiczowi Ktory zapomniawszy Boiazni Bozey y miłosci bli\n"
            "źniego protestantowi Zadał y Panu Samuelowi Sowinskiemu Podstarościem[u]\n"
            "ze Zboża Kradzionym Sposobem JMci Xiędza Proboszcza Zydom\n"
            "przedawali na co protestant ma Swiadectwo\n\n"
            "Sub Eodem Actu\n"
            "1mus Testis Pan Franciszek Radziwioł Ciesla na Instancyą Pana Fran\n"
            "ciszka Kwaterowskiego y Pana Samuela Sowinskiego Podstarosciego\n"
            "JMci Xiędza Proboszcza Sub Juramento pectorali zeznał Iż w domu\n"
            "Swym mowił Ucciwy Maciey Latoszowicz naprzod zgadalismy się\n"
            "o Złodzieiach aż rzekł Latoszowicz ze Samuel przedawał Zbo[że]\n"
            "za Korcami Apcincy y na Stružskim nawet y grochu Cwierc zanies[li?]\n"
            "niewiem kto dawał mu za niego dwa tynfy a On niechciał a\n"
            "ia wiem gdzie ten Groch Obrocił się y do kogo poszedł\n\n"
            "2dus Testis Ucciwa Adamowa Skatczyna zeznała zem słyszała od\n"
            "Apcincy co mowiła ze przyszedł do mnie Samuel y kazał sobie\n"
            "dac miodu mowiąc ze ci każę Korzec Żyta przyniesc a ia mu\n"
            "niechciałam dac y mowiła ze ia niechcę byc Złodzieiem abym\n"
            "za kradzione Zboże miod dawała Wolę ia za pieniądze przedac y tom"
        ),
    },
    {
        "nr_skanu": 665,
        "pagina": "fol. 325v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Samuel Sowiński / Samuel Sowinski], [Maryasz Fruga / Maryasz Fruga], [Wojciech Żakowski / Woyciech Zakowski kowal], [Michał Grymuza / Michał Grymuza], [Mikołaj Okuń / Mikołay Okuń]",
        "kategoria": "Inkwizycja / Dekret / Manifestacja / Taksa targowa",
        "opis_pozycji": "Dokończenie zeznania Adamowej Skatczyny; dekret w sprawie Maryasza Frugi z Wojciechem Żakowskim kowalem o siekierę zostawioną w kuźni (2 zł 15 gr od ręki); manifestacja Michała Grymuzy przeciw Mikołajowi Okuniowi (deputatowi Trybunału Zamojskiego i cechmistrzowi szewskiemu) o przewlekanie apelacji i niedopełnienie dekretu; taksa cen zboża na targu świątecznym 1736 r. (pszenica ozima 15 zł, jara 12 zł, żyto 10 zł, jęczmień 10 zł, tatarka 10 zł, owies 6 zł 15 gr).",
        "kwoty": "5 zł, 2 zł 15 gr (per medium); 3 grzywny; ceny zboża: 15 zł, 12 zł, 10 zł, 6 zł 15 gr",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "słyszała od Apcincy ze iakoby mowił Samuel ze ia tego powetuię za moią\n"
            "fazyą\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria Sexta\n"
            "ante Dominicam Exaudi Proxima 1736 Anno\n"
            "W sprawie y Akcyi między Ucciwym Maryaszem Frugą Aktorem a Pozwa[nym]\n"
            "Ucciwym Woyciechem Zakowskim Kowalem ato ratione Siekiery kto[rą]\n"
            "dał był do naprawy Aktor pozwanemu y kazał ią zostawic w Kuźni\n"
            "pozwany gdysz na ten Czas inną robotę komu innemu robił Ktore[y]\n"
            "siekierę z Kuźni ukradziono y innych tako wielo rzeczy iako pot[em?]\n"
            "nego tako y innych ludzi Sąd między Stronami Sprawy wyrozum[ia]\n"
            "wszy nakazuie aby pozwany dał Aktorowi per medium to iest Zło\n"
            "tych dwa y gr 15 gdyż Aktor dał był za nią Złotych pięc to iest\n"
            "dwa y gr 15 aby Oddał w Niedzielę blisko przyszłą bez żadney\n"
            "włoki na dalsze Czasy\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria 4ta ante\n"
            "Pentecostes Proxima 1736 Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Sław. Michał Grymuza Solen[nie]\n"
            "manifestował się przeciw Sław: Mikołaiowi Okuniowi Deputatowi Naywyż\n"
            "szych Sądow Trybunału Zamoyskiego y Cechmistrzowi Konszu Szewskie[go]\n"
            "Iż On miawszy Akcyą z Manifestantem o pobicie Manifestanta y ie[go]\n"
            "Szwagra Sub Actu Feria Secunda post Dominicam Secundam post Epipha\n"
            "niam 1736 Anno ktorym Dekretem nakazał Sąd Manifestantowi\n"
            "mu dac Grzywien trzy ktorym Dekretem Strona pozwana nie kon[ten]\n"
            "towała się ale Sobie Appellowała do Naywyższych Sądow Trybunału\n"
            "Zamoyskiego ktorą to appellacyą uczynił dla włoki Zwłoki y Większe\n"
            "go kosztu Manifestantow gdysz ta appellacya lubo iest przyjęta w\n"
            "Urzędzie Krasnickim ale w Trybunale Zamoyskim ta Sprawa nie była\n"
            "by przyjęta A ponieważ Dekretowi zadosyc nieuczynił do tych Cza[s]\n"
            "nisi Manifestanci proszą o Sąd de novo gdysz my mamy przez [to]\n"
            "Odwłokę do tych czas\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria\n"
            "Quarta post Pentecostes 1736 Anno\n"
            "Targ Swiąteczny w iakiey Cenie Zboża były Miarą Lubelską Korze[c]\n"
            "ieden Pszenica Ozimia po Złotych 15. Pszenica Jara po Zło\n"
            "tych 12 Żyto Ozimie y Jare w iedney Cenie po Złotych 10 Jęczmie[ń]\n"
            "po Złotych 10 Tatarka po Złotych 10, Owies po Złotych 6 gr 15 Gro\n"
            "chu na Targu nie było"
        ),
    },
    {
        "nr_skanu": 666,
        "pagina": "fol. 326r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Lejbuś Boruchowicz / Leybus Boruchowicz], [Antoni Krakowski / Antoni Krakowski], [Wulf Jaskowicz / Wulf Jaskowicz krawiec], [Maryasz Wojtusiak / Maryasz Woytusiak], [Jakub Troyczak / Jakub Troyczak], [Mikołaj Biegaj / Mikołay Biegay], [Łukasz Wójcik / Łukasz Wuycik], [Wojciech Grząbka / Woyciech Grząbka]",
        "kategoria": "Taksa / Ugoda / Dekret",
        "opis_pozycji": "Taksa spódnicy karmazynowej zastawionej przez sławetnego Antoniego Krakowskiego z Urzędowa u Żyda Lejbusia Boruchowicza (taksował krawiec Wulf Jaskowicz na 14 zł); ugoda pracowitego Maryasza Wojtusiaka z Jakubem Troyczakiem o wołu zabranego nocą (13 zł przy rękojmi Mikołaja Biegaja); wyrok w sprawie Łukasza Wójcika z Wojciechem Grząbką o zabicie skradzionego wołu w domu Grząbki (zasądzono 10 zł).",
        "kwoty": "14 zł (taksa spódnicy), 13 zł (ugoda za wołu), 10 zł (dekret)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Consulari Feria Sexta ante\n"
            "Festum SSS Trinitatis Proxima 1736 Anno\n"
            "Przed tenże Urząd przyniosł Niewierny Leybus Boruchowicz Obywatel Krasnicki\n"
            "Spodnicę Karmazynową duzo zdezelowaną we dwa bryży szeroką y to nie Ca\n"
            "łych od dołu szamerowaną kawałkami, w kilku mieyscach muło popsowaną\n"
            "na przodzie Kamłotem szamerowaną podszytą malowaną Koronką duzo zde\n"
            "zelowaną ktorą Spodnicę Zastawił Sławetny Antoni Krakowski z Urzędowa\n"
            "Ktorą w Zastawie Lat Trzy otaxowaną Złotych Czternascie do kto\n"
            "rey taxy był wezwany Wulf Jaskowicz krawiec\n\n"
            "Actum Crasnicy Coram Officio Composito Consulari Die Sabba\n"
            "thi ante Dominicam imam post SSS Trinitatem 1736\n"
            "Przed tenże Urząd personaliter Stanąwszy pracowity Maryasz Woytusiak\n"
            "dobrowolnie y iawnie wyznał zem się zgodził z Jakubem Troyczakiem\n"
            "Strony Wołu Całego ktory mi był wziął nocnym sposobem ktoremu sze\n"
            "kac powinienem do Dnia Jutrzeyszego Złotych Trzynascie ktory\n"
            "Jakub Troyczak Obiecuie Oddac bez wszelkiey turbacyi za ktorego\n"
            "przyręczył Ucciwy Mikołay Biegay iako Odda te Złotych 13\n"
            "ten zaś pracowity Maryasz Woytusiak przy rękomi pewney y Słu\n"
            "szney ze swe pieniądze Odbierze według Ugody na to swą ręką Utes\n"
            "tuie Znak Krzyża Swiętego iako więcey niepowinien się będzie\n"
            "upominac ani turbowac pomienionego Jakuba Troyczaka\n"
            "Maryasz Woytusiak +\n\n"
            "Actum Crasnicy Coram Officio Consulari Die Sabbathi\n"
            "post Octavam Corporis Christi Proxima 1736 Anno\n"
            "W sprawie y Akcyi między Ucciwym Łukaszem Wuycikiem Aktorem\n"
            "a Pozwanym Ucciwym Woyciechem Grząbką ato ratione Wołu Akto\n"
            "rowego ktorego Moskwa w pozwanego domu zabili Ktorego Wołu Mo\n"
            "skwa to według submitowania się pozwanego ze iako niewidział\n"
            "czyi był wół iakoż nie był pytany od nikogo ieżeli by miał komu\n"
            "zginąc Sąd między Stronami Sprawy wyrozumiawszy na\n"
            "kazuje pozwanemu aby dał Aktorowi Złotych Dziesięc trzecią\n"
            "Częsc co ten Wół wart był za to ze pozwany mogł się pomiarko\n"
            "wac ze ten Wół był kradziony powinien był dac znac Sąsiadom\n"
            "żeby się pytali ieżeli komu niezginął y do tego już po odchodzie"
        ),
    },
    {
        "nr_skanu": 667,
        "pagina": "fol. 326v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Łukasz Wójcik / Łukasz Wuycik], [Wojciech Grząbka / Grząbka], [Mosiek Jakubowicz / Mosiek Jakubowicz], [Mosiek Eliaszowicz / Mosiek Eliaszowicz], [Hodyśka Wulwówna / Hodyska Wulwowna], [Szymon Szankiewicz / Szymon Szankiewicz], [Szymon Marszałek / Szymon Marszałek], [Andrzej Zdybiowicz / Andrzey Zdybiowicz], [Józef Latoszowicz / Jozef Latoszowic], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Gawlik / Andrzey Gawlik]",
        "kategoria": "Dekret / Intromisja / Taksa targowa",
        "opis_pozycji": "Dokończenie dekretu przeciw Wojciechowi Grząbce (10 zł do zapłaty w tydzień po św. Janie); intromisja sadku i placu pustego quondam Łowckiego, sprzedanych przez Żyda Mośka Jakubowicza z Piasków (Piaski) Żydowi Mośkowi Eliaszowiczowi arendarzowi urzędowskiemu i Hodyśce Wulwównie za 58 zł; taksa cen zboża na targu w dzień niedzielny po św. Janie Chrzcicielu 1736 r. (żyto ozime 12–13 zł, pszenica ozima 18 zł, jara 14 zł, jęczmień 11 zł, tatarka 10 zł, owies 8 zł, grochu nie było).",
        "kwoty": "10 zł, 58 zł (plac), ceny zboża: 12–13 zł, 18 zł, 14 zł, 11 zł, 10 zł, 8 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Moskwy kiedy był pytanym pozwany choc już dobrze mogł wiedziec\n"
            "y dorozumiec się ze ni inny Wół a zapierał choc skura była\n"
            "u niego y mięso. Ktore Złotych 10 aby Oddał Aktorowi w Tyd[zień]\n"
            "po Swiętym Janie przed Jarmarkiem na Sw. Kilian\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria Quarta\n"
            "ante Festum Sancti Joannis Baptistae Proxima 1736\n"
            "Intromissya Sadku y Placu przy tymże Sadku quondam nazwanego\n"
            "Łowckiego ktory Sadek y Plac pusty przedał Niewierny Mosiek Ja\n"
            "kubowicz Obywatel Piaski Niewiernemu Moskowi Eliaszowi\n"
            "wiczowi Arendarzowi Urzędowskiemu y Hodysce Wulwownie Małżonkom y ich Sukcessorom Cza[sy]\n"
            "Wiecznemi Za Summę Złotych Polskich Pięćdziesiąt Osm\n"
            "na ktorey Intromissyey byli Sław. Mężowie Szymon Szankiewicz\n"
            "Szymon Marszałek Andrzey Zdybiowicz Burmistrze Krasnic[cy]\n"
            "Jozef Latoszowicz Ławnik Andrzey Sadowski Pisarz Ktorzy S\n"
            "descendowawszy na pomieniony Plac pusty y Sadek po trzy kroc\n"
            "Obwoławszy przez Opatrznego Andrzeia Gawlika Sługę Mieyskiego\n"
            "pod Zieloną ruzgą Oddali\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria\n"
            "Secunda post Festum Sancti Joannis Baptis\n"
            "tae Proxima 1736 Anno\n"
            "Targ Zboża roznego w Jakiey Cenie było w Dzień Niedzielny w [sa]\n"
            "mo Swięto Swiętego Jana Chrzciciela Żyto Ozimie po Złotych\n"
            "Dwanascie a ktore bez kostrzewy było y po Złotych 13 Pszenica Ozi\n"
            "mia Pszenica Ozimia bardzo piękna po Złotych Osimnascie\n"
            "Jara pszenica takoż piękna po Złotych 14 Jęczmień po Złotych\n"
            "11 Tatarka po Złotych 10 Owies po Złotych Osm Grochu\n"
            "niebyło"
        ),
    },
    {
        "nr_skanu": 668,
        "pagina": "fol. 327r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Józef Latoszowicz / Jozef Latoszowic], [Łukasz Wójcik / Łukasz Wuycik], [Jan Fissier / Jan Fissier kotlarz], [Franciszek Smoczanowski / Franciszek Smoczanowski młodzian], [Benedykt Strzałkowski / Benedykt Strzałkowski], [Marysia Strzałkowska / Marysia corka Strzałkowskiego], [Porzczowa wdowa / Porzczowa wdowa?]",
        "kategoria": "Protestacja / Inkwizycja / Dekret",
        "opis_pozycji": "Protestacja sławetnego Józefa Latoszowicza przeciw Łukaszowi Wójcikowi o szkody w kapuście, jęczmieniu i tatarce wyrządzone przez bydło na Kmieci/Chmielniku; inkwizycja z instancji Jana Fissiera kotlarza przeciw Benedyktowi Strzałkowskiemu o kradzież 4 serów z muru za kuźnią kowalską (zeznania Franciszka Smoczanowskiego i małoletniego syna Porzczowej wdowy o namowach Marysi córki Strzałkowskiego); początek sprawy między nimi.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Sub Eodem Actu\n"
            "Przed tenże Urząd personaliter Stanąwszy Sławetny Jozef Latoszowic z wiel\n"
            "kim żalem Solennie protestował się przeciw Ucciwemu Łukaszowi Wuyci\n"
            "kowi ktory będąc napominanym tudziesz y proszonym od protestanta ażeby\n"
            "szkody na Kmieci dobytkiem swym Protestantowi nieczynił Który scho[dząc]\n"
            "ię protestant ma w Kapuscie z[e] po trzy razy musiał sadzic iako sie\n"
            "według Wizyi pokazało ze znaczną Szkodę protestant w Kapuscie ma\n"
            "tudziesz w Jęczmieniu y Tatarce przez umyslną wganianie uprawia\n"
            "iąc na rzepę tenże pomieniony Łukasz Wuycik do ktorey szkody\n"
            "sam się przyznawał a Zboża zem ia powratował\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria Quarta\n"
            "post Festum Sancti Joannis Baptistae Prox. 1736 Anno\n"
            "Na Instancyą Ucciwego Jana Fissiera wysłuchana iest Inkwizycyia\n"
            "Ktorey Inkwizycyey sequitur tenor talis\n"
            "1mus Testis Pan Franciszek Smoczanowski Młodzian zeznał zem\n"
            "widział Chłopca Małoletniego Syna Strzałkowskiego co ten Chłopiec\n"
            "przyszedł do Muru za Kuźnią Kowalską y spytał go Pan Kotlarz\n"
            "czymciu po cos tam wlazł a On mu odpowiedział ze nipoco y wró\n"
            "cił się nazad\n"
            "2dus Testis Małoletni Syn Porzczowey [Porozowey?] Wdowy Zeznał ze mnie Marysia\n"
            "Corka Strzałkowskiego namawiała abym z nią poszedł Sery wziąc\n"
            "Kotlarzowe a iam odpowiedział iey ze day mi pokoy ia tam niepuy[dę]\n"
            "alem niewidział aby ich Ona brała albo kto inny\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Ucciwym Janem Kotlarzem Aktorem a Po\n"
            "zwanym Sław. Benedyktem Strzałkowskim ato ratione Czterech"
        ),
    },
    {
        "nr_skanu": 669,
        "pagina": "fol. 327v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Jan Fissier / Jan Fissier kotlarz], [Benedykt Strzałkowski / Benedykt Strzałkowski], [Mikołaj Okuń / Mikołay Okun], [Stanisław Kidacki / Stanisław Kidacki]",
        "kategoria": "Dylacja / Dekret / Elekcja cechowa",
        "opis_pozycji": "Dokończenie sprawy i dylacja o 4 sery między Janem Fissierem kotlarzem a Benedyktem Strzałkowskim; wyrok z kolejnej sesji (nakaz przysięgi Jana Fissiera przy szkodzie, że dzieci Strzałkowskiego zabrały sery, po czym pozwany ma zwrócić sery i koszta prawne); poniżej afektacja starszego i młodszego cechmistrza kunsztu szewskiego Mikołaja Okunia i Stanisława Kidackiego o obranie nowych cechmistrzów.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Serow Aktorowych na ktore Sery dokumentu słusznego Aktor ni[e miał]\n"
            "tylko iako się z Inkwizycyi pokazało ze namawiała Chłopca Por[zczowey?]\n"
            "aby z nią poszedł Sery wziąc z muru ale niewidział żeby ich brała\n"
            "Sąd tedy uważając ze dokumentu żadnego słusznego niema Aktor\n"
            "tylko z tegoż Chłopczaka powiesci tudziesz y widzenia Syna Strzał\n"
            "kowskiego przy murze Więc w tey Sprawie dla lepszego dodomniema\n"
            "nia Sądowi y informacyi daie się dyllacyey Obiema Stronom do\n"
            "Soboty blisko przyszłey aby się Obiedwie Strony postarały o dokume[nt]\n"
            "lepszy\n\n"
            "Actum Crasnicy Coram Officio Consulari Die\n"
            "Sabbathi post Festum Sancti Petri et Pauli\n"
            "Apostolorum Proxima 1736 Anno\n"
            "W sprawie y Akcyi z dyllacyey zaczącey się między Ucciwym Janem\n"
            "Fissierem Aktorem A Pozwanym Sławetnym Benedyktem Strzał\n"
            "kowskim ato ratione Serow Czterech ktore to Sery po trzy raz[y]\n"
            "wzięte są z muru razy dwa po iednemu a trzeci raz razem d[wa]\n"
            "wzięto Ktoremu Wzięciu tych Serow daie winę nie komu in[ne]\n"
            "mu tylko pozwanego dzieciom iako się z Inkwizycyi corka pozwanego\n"
            "letnich dzieci pokazało ze namawiała Chłopca porzczo[wey?]\n"
            "wdowy także z drugiey Inkwizycyey co widziano Chłopca po[zwa]\n"
            "nego przy murze za kuznią Kowalską Co Sąd niemogąc słu\n"
            "szney y dokumentalney pewnosci miec czyli dzieci pozwanego\n"
            "wzięli gdysz nikt niewidział słuszny aby wzięły a do tego[z]\n"
            "dąc pytano y złością y dobrocią a przyznac się niechciały\n"
            "Aktor przy Swey szkodzie ma przysiądz in hanc Jurament[i]\n"
            "Rotham iako nie kto inny że Sery wziął tylko dzieci po[zwa]\n"
            "nego po wykonanym Juramencie ma pozwany Aktorowi [te]\n"
            "Cztery zapłacic y koszta prawne wrucic\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria Secunda\n"
            "ante Festum Sanctae Margarithae Virginis et Martiris 173[6]\n"
            "Na Affektacyą Sławetnych Mikołaia Okunia y Stanisława Kidackie[go]\n"
            "Cechmistrzow Starszego y Młodszego Konszu Szewskiego Ktorzy [prosili]"
        ),
    },
    {
        "nr_skanu": 670,
        "pagina": "fol. 328r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Adam Posoniacki / Adam Possoniacki], [Paweł Radzicki / Paweł Radzicki], [Stanisław Kidacki / Stanisław Kidacki], [Mikołaj Okuń / Mikołay Okun], [Mateusz Węgorek / Mateus Węgorek], [Michał Posoniak / Michał Possoniak]",
        "kategoria": "Elekcja cechowa / Protestacja / Inkwizycja",
        "opis_pozycji": "Dokończenie elekcji w cechu szewskim: obrano Adama Posoniackiego starszym cechmistrzem i Pawła Radzickiego przysięgłym krasnickim; protestacja Stanisława Kidackiego przeciw Mikołajowi Okuniowi o wyzwiska w cechu ('jeździłeś po mistrza na twoię matkę', 'szkurwysynu'); inkwizycja z instancji Kidackiego (zeznanie Mateusza Węgorka o sporze o noszenie gorzałki z Michałem Posoniakiem i obelgach Okunia).",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Sobie Wszystkich Braci tegoż Cechu aby Obrali sobie innych Cech[mi]\n"
            "strzow Ktorych Affektacyi Bracia zadosyc czyniąc Obrali sobie Sław[e]\n"
            "tnego Adama Possoniackiego Starszym Cechmistrzem na ktore Obrani[e]\n"
            "Paweł Radzicki przysięgły Krasnicki zezwala y Według Prawa\n"
            "y Zwyczaiow dawnych Jurament wykonał\n\n"
            "Actum Crasnicy Coram Officio Consulari Die Sabbathi\n"
            "post Festum Sanctae Annae Proxima 1736 Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Sławetny Stanisław Kidac\n"
            "ki Solennie protestował się przeciw Sławetnemu Mikołaiowi Oku\n"
            "niowi Deputatowi Naywyższych Sądow Trybunału Zamoyskiego i[z]\n"
            "On zapomniawszy boiazni Bozey y miłosci blisniego słowami nie\n"
            "ucciwemi zbeształ protestanta mowiąc iakom ci dawno mowił tego ci\n"
            "dokazę y to mowił protestantowi ze iezdziłeś po Mistrza na twoię\n"
            "Matkę teraz mym serow chciey poiadac to ich przedam y na ciebie po Mistrza y karę cię\n"
            "przegonię iescze jutro zes ty skurwysyn niepowinienes nietylko siedzie[c]\n"
            "z Bracią ale y wspierac się stołu niepowinienes co ci przy Sądzie że\n"
            "dokazę na co protestant te słowa ktore mowił Oswiadczył\n"
            "Wszystką Bracią na ten Czas w Cechu będącemi\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria Secunda\n"
            "post Festum Sancti Ignatii Confessoris Proxima 1736 Anno\n"
            "Na Instancyą Sławetnego Stanisława Kidackiego Wysłuchana iest\n"
            "Inkwizycyia Ktorey Inkwizycyi sequitur tenor talis\n"
            "1mus Testis Ucciwy Mateus Węgorek tacto pectore recognovit ze się mi[ę]\n"
            "dzy Stanisławem Kidackim y między Mikołaiem Okuniem Chałas\n"
            "z tego stanął z strony bykowego ze Mikołay Okun mowił aby gorzał\n"
            "kę nosili Ja y Michał Possoniak Co Stanisław Kidacki rzekł\n"
            "aby nie nosic gorzałki gdysz teraz ciężko na nich Wszak iest\n"
            "Gorzałka ztąd inąd A Okun rzekł Kidackiemu co tobie\n"
            "do tego tylkom to słyszał ze na Kidackiego mowił Okun zemo\n"
            "na moię Matkę iezdził po Mistrza to y na ciebie poiadę"
        ),
    },
    {
        "nr_skanu": 671,
        "pagina": "fol. 328v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Stanisław Kidacki / Stanisław Kidacki], [Mikołaj Okuń / Mikołay Okun], [Błażejowa Furmanowa wdowa / Błazeyowa Furmanowa], [Adam Wilczyński / Adamowey Wilczynskiey syn Antoni], [Maryanka Szymonowa wdowa / Maryanka Szymonowa], [Mosiek Szymonowicz / Mosiek Szymonowicz], [Mosiek Eliaszowicz / Mosiek Eliaszowicz], [Hodyśka Wulwówna / Hodyska Wulwowna]",
        "kategoria": "Dylacja / Protestacja / Intromisja",
        "opis_pozycji": "Dokończenie zeznania Węgorka i dylacja w sprawie Stanisława Kidackiego z Mikołajem Okuniem; prezentacja pobitej kijem w krzyż dziewczynki przez wdowę Błażejową Furmanową (obwinia Antoniego syna Adamowej Wilczyńskiej); intromisja pustego placu Czostkowiczowskiego blisko Bramy Lubelskiej przy ulicy do Baryty sprzedanego przez Żydówkę Maryankę Szymonową wdowę z synem Mośkiem Szymonowiczem Żydowi Mośkowi Eliaszowiczowi arendarzowi stróskiemu i Hodyśce Wulwównie za 240 zł.",
        "kwoty": "240 zł (sprzedaż placu)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "bym krow dwie choc bym miał y Obiedwie sprzedac to y na ciebie\n"
            "strza poiadę y karę uć przegonię y to mowił zes nie powini[en]\n"
            "z bracią zasiadac ani się tykac Stołu Więcey niesłyszałem\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Stanisławem Kidackim Aktorem a[Po]\n"
            "zwanym Sławetnym Mikołaiem Okuniem ato ratione Słow m[o]\n"
            "wienia na Aktora w Cechu przy Kongregacyi Wszystkich Br[a]\n"
            "ci w tey Sprawie daie się dyllacyi Obiema Stronom do Dnia\n"
            "Jutrzeyszego aby Swiadectwo stawili pozwy Swiadkom wydac\n"
            "a Strony bez pozwow pod temi Terminami aby Stawali\n\n"
            "Sub Eodem Actu\n"
            "Przed tenże Urząd personaliter Stanąwszy Ucciwa Błazeyowa Furmanowa\n"
            "Dziewczynkę swoię ktorą prezentowała Kijem uderzoną w krzyż\n"
            "od Niedziel dwoch od ktorego uderzenia na krzyżu raz nadtomi[a]\n"
            "roki a napigłe Chromą długi ten raz musiał byc Sini y Krwią za[szły]\n"
            "Ktoremu uderzeniu daie Winę Sławetney Adamowey Wilczynskiey s[yno]\n"
            "wi Antoniemu ktory tęsz dziewczynkę uderzył za to że cielę [zajęło?]\n"
            "to było Furmanowey w Jegoż Tatarce\n\n"
            "Actum Crasnicy Coram Officio Consulari Jurato\n"
            "Crasnicensi Feria Tertia ante Festum Sancti Petri\n"
            "in Vinculis Proxima 1736 Anno\n"
            "Intromissya Placu pustego Czostkowiczowski nazwanego leżący bli\n"
            "sko Bramy Lubelskiey z iedney Strony Ulice do Baryty idącey z d[ru]\n"
            "giey zas Strony Domu Niewierney Maryanki Szymonowey Wdowy ktory\n"
            "przedała Taż Maryanka Szymonowa z Synem Swym Mośkie[m]\n"
            "Szymonowiczem Niewiernemu Moskowi Eliaszowiczowi Aren[da]\n"
            "rzowi Struskiemu y Hodysce Wulwownie Małżonkom y ich Suk\n"
            "cessorom Czasy Wiecznemi Za Summę Złotych Polskich Dwie[ście]\n"
            "Czterdziesci Ktorych Odebraniu pomienionego Moska Elia[szo]\n"
            "wicza y Hodyskę Małżonkę iego y ich Sukcessorow Kwituią Czasy\n"
            "Wiecznemi"
        ),
    },
    {
        "nr_skanu": 672,
        "pagina": "fol. 329r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Grzegorz Kowal / Grzegorz Kowal], [Bartosz Troyczak / Bartosz Troyczak], [Andrzej Sadowski / Andrzey Sadowski], [Mikołaj Grzymek / Mikołay Grzymek], [Kazimierz Łyszczak / Kazimirz Łyszczak Wójt], [Grzegorz Rysycz / Grzegorz Rysycz], [Szapsa Lewkowicz / Szapsa Lewkowicz], [Marcinowa Stachowiczowa / Marcinowa Stachowiczowa]",
        "kategoria": "Wizja / Dekret / Taksa zastawów",
        "opis_pozycji": "Wizja wieprzaka Grzegorza Kowala zabitego przez Bartosza Troyczaka (oglądali Andrzej Sadowski, Mikołaj Grzymek i Kazimierz Łyszczak wójt — oszacowano na 2 zł); wyrok w sprawie Grzegorza Rysycza z Bartoszem Troyczakiem o zabicie wieprzaka (2 zł dla aktora, wzmianka o pobiciu żon); poniżej taksa dwóch odzień zastawionych u Żyda Szapsy Lewkowicza przez zmarłą Marcinową Stachowiczową (szafirowy kontusz ze srebrnymi guzikami — guziki ważące 2 łoty 1 szeląg na 4 zł 6 gr).",
        "kwoty": "2 zł (oszacowanie i dekret za wieprzaka), 4 zł 6 gr (taksa guzików srebrnych)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Consulari Feria Quarta ipso Festo\n"
            "Sancti Petri in Vinculis Proxima 1736 Anno\n"
            "Wies Wieprzaka Ucciwego Grzegorza Kowala Ktorego zabił Ucciwy Bartosz\n"
            "Troyczak nic z zadney Szkody iako Oglądali Sławetni Andrzey Sadowski\n"
            "Mikołay Grzymek także Ucciwy Kazimirz Łyszak [Łyszczak?] Wuyt a żadney\n"
            "szkody w Rzepie niewidzieli Oraz tego Wieprzaka co by mogł byc wart\n"
            "przedaniu Złotych dwa Oszacowali\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria\n"
            "Sexta ante Festum Sancti Dominici Proxima 1736\n"
            "W sprawie y Akcyi między Ucciwym Grzegorzem Rysyczem Aktorem\n"
            "a Pozwanym Ucciwym Bartoszem Troyczakiem ato ratione Wieprz[a]\n"
            "ka iako Wizya oglądała ieżeli z iakiey Szkody zabit pozwany co\n"
            "żadney Szkody w rzepie nieznać było Sąd między Stronami Sprawy\n"
            "wyrozumiawszy nakazuie ponieważ pozwany niebacznie Szukody gdy[ż]\n"
            "by niebyło zabił Aktorowi Wieprzaka tylko z dawnych Zawzięto\n"
            "sci między Sobą że pobita była Zona Aktorowa z Żoną pozwanego\n"
            "iako Obducyą uczyniła w Urzędzie Radzieckim o ktore pobicie S[ąd]\n"
            "tu między niemi nie było Więc teraz pozwany aby zapłacił Aktoro\n"
            "wi Wieprzaka za ktorego aby dał Złotych dwa do Jarmarku blisko przysz[łego]\n"
            "no lubo Aktor ma te się odgrażać gdysz y Aktor iako Gospodarz\n"
            "swemu dobru powinien dziurę zatkac aby w szkodę ludzką nie wcho\n"
            "dziło albo kazać pasc Opobicie zas pozwany ma Wołac Prawo z\n"
            "Aktorem iako Sobie Czas Wolnieyszy upatrzy\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria\n"
            "Secunda ante Festum Assumptionis Beatissi\n"
            "mae Mariae Virginis Proxima 1736 Anno\n"
            "Taxa Dwoyga Odzienia Zastawnych dwoyga Odzienia u Nie\n"
            "wiernego Szapsy Lewkowicza Obywatela Krasnickiego ktore\n"
            "zostawiła niegdy Zmarła Żywota Swego Marcinowa Sta\n"
            "chowiczowa Naprzod Kontusz ze Srebrnemi dziewięcią guzika\n"
            "mi Szafirowy Stary y duzo przechodzony nicowany Otaxowany\n"
            "Krom Guzikow Złotych Dziesięc Guziki ważyły Łotow dwa\n"
            "y Szeląg ieden Otaxowano gdysz podłego Srebra Złotych Cztery"
        ),
    },
    {
        "nr_skanu": 673,
        "pagina": "fol. 329v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Szapsa Lewkowicz / Szapsa Lewkowicz], [Dawid Rabowicz / Dawid Ra...?], [Feyga Ozyjowa / Feydy Ozyjowey?], [Jakub Kozak / Jakub Kozak], [Herszek Moszkowicz / Herszek Moszkowicz]",
        "kategoria": "Taksa zastawów / Protestacja",
        "opis_pozycji": "Dokończenie taksy zastawu u Szapsy Lewkowicza (spódnica kramrazowa za 15 zł; łącznie wycena 29 zł 6 gr wobec długu 29 zł — odtrącono resztę długu dla Dawida i Feygi/Frydy Ozyjowej za jupkę niebieską za 12 zł); poniżej zeznanie i protestacja sławetnego Jakuba Kozaka mieszczanina urzędowskiego o 90 zł wyderkafu dla Bractwa Różańca Świętego w Kraśniku lokowanych u Herszka Moszkowicza, który od kilkunastu lat odmawia spłaty i wyderkafu przed starszymi Żydami synagogi kraśnickiej.",
        "kwoty": "4 zł 6 gr, 15 zł, 29 zł 6 gr, 12 zł (jupka), 90 zł (wyderkaf)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "y gr 6 Spodnica Kramrazowa Zapuna płutnem podszyta zo\n"
            "ma Agzamentami w koło Obszytemi duzo przechodzona atri\n"
            "ment y płutno zdezelowana Otaxowana Złotych Pietnascie\n"
            "razym dwoyga odzienia pomieniony Szapsa ma długu Złotych [29]\n"
            "Według taxy Odtrąca się Złotych Dwadziescia y dziewięc g[r 6]\n"
            "Zostaie iescze długu Kapitalnego Krom prowizyi od Złotych Osm[i]\n"
            "co Wykupiła Sama Małżonka Szapsy Lewkowicza od Dawida Ra[bo?]\n"
            "tenże Kontusz tenże szafirowy co był zastawiony zastawny\n"
            "Item trzeci Zastaw Jupka Niebieska zastawiona u Feydy [Frydy?]\n"
            "Stry Ozyjowey duzo przechodzona y poplamiona Otaxowana Zło\n"
            "tych Dwanascie\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria\n"
            "Quarta ante Festum Sancti Bartholomaei\n"
            "Apostoli Proxima 1736 Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Sławetny Ja\n"
            "kub Kozak Mieszczanin Urzędowski ktory dowiedziaw[szy]\n"
            "iż od Złotych Dziewięćdziesiąt branych pieniędzy alega\n"
            "nych Według Zapisu na Widerkaff do Bractwa Rożańca\n"
            "Swiętey Panny w Krasniku przez Niewiernego Herszka Mo\n"
            "szkowicza obywatela Krasnickiego y na Swoim Domostwie zapi\n"
            "sanego nie odbiera Bractwo przez Wiele Lat dla Oporu\n"
            "pomienionego Herszka na ktorego się uskarżał przed Starsze\n"
            "mi Zydami Synagogi Krasnickiey aby mu Summa Oddana by[ła]\n"
            "lub Widerkaff płacony iako płacił przez Lat Kilkanascie\n"
            "Ktory niemaiąc Effetu od Starszych tylko na Odwłoki a On by[ł]\n"
            "w Leciech podeszły y na Zdrowiu duzo Słaby powtoronie Obli\n"
            "guie JMci Xiędza Promotora y Starszych Bractwa zeby albo\n"
            "Summa była Oddana albo Widerkaff płacony od teyże Summ[y]\n"
            "na co dla lepszej Wocyi ręką Swoią Własną podpisał się w A[k]\n"
            "tach Mieyskich Jakub Kozak m.p.\n"
            "Kozak"
        ),
    },
    {
        "nr_skanu": 674,
        "pagina": "fol. 330r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Jakubowicz Herszek / Gąsiorek Herszek?], [Szmul Kowalowicz / Szmul Kowalowicz], [Mosiek Jakubowicz / Mosiek Jakubowicz], [Słoma / Słoma syn], [Marek Izakowicz / Marek Izakowicz], [Szyfra Zysmanówna / Szyfra Zysmanowna], [Szymon Szankiewicz / Szymon Szankiewicz], [Szymon Marszałek / Szymon Marszałek], [Franciszek Kosiołta / Franciszek Kosiolto], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Gawlik / Andrzey Gawlik], [Kazimierzowa Tokarczykowa / Kazimirzowa Tokarczykowa], [Jakubowa Młynarka Grzebienna / Jakubowa Młynarka Grzebienna], [Jan Jaganka / Jan Jaganka], [Maryasz Taraszkowicz / Maryasz Taraszkowicz], [Maryasz Tokarz / Maryasz Tokarz]",
        "kategoria": "Intromisja / Obdukcja / Dekret",
        "opis_pozycji": "Intromisja domku w tyle ku Baszcie Babiej (przy drodze ku Bramie Lubelskiej między placami Gąsiorka Herszka i Szmula Kowalowicza) sprzedanego przez Mośka Jakubowicza i syna Słomę Markowi Izakowiczowi i Szyfrze Zysmanównie za 200 zł; obdukcja pobitej Kazimierzowej Tokarczykowej (podbite oczy, nos spuchnięty, wyrwane włosy, pogryziony palec — oskarża Jakubową Młynarkę Grzebienną); wyrok w sprawie Jana Jaganki przeciw Maryaszowi Taraszkowiczowi o szkodę w pszenicy przez gęsi (1 zł 15 gr, świadek Maryasz Tokarz).",
        "kwoty": "200 zł (sprzedaż domku), 1 zł 15 gr (dekret za szkodę)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Sub Eodem Actu\n"
            "Intromissya Domku w Tyle Ku Baszcie Babiey nazwaney leżącego wedle\n"
            "drogi ku Bramie Lubelskiey idącey między Placami na ten Czas pustem[i]\n"
            "z iedney Niewiernego Gąsiorka Herszka z drugiey Strony Szmula Ko\n"
            "walowicza Ktory Domek y z Placem przedali Wiecznemi Czasy Niewie[r]\n"
            "ni Mosiek Jakubowicz y z Słomą Synem Swym Jakubowiczem Niewier\n"
            "nym Markowi Izakowiczowi y Szyfrze Zysmanownie Małżonce iego\n"
            "y Sukcessorom ich Za Summę Złotych Polskich Dwieście\n"
            "na ktorey Intromissyey byli Sławetni Mężowie Szymon Szan\n"
            "kiewicz Szymon Marszałek Burmistrze Krasniccy Franciszek Ko\n"
            "siołto Ławnik Andrzey Sadowski Pisarz Ktorzy po trzy kroć\n"
            "Obwoławszy przez Opatrznego Andrzeia Gawlika Sługę Mieyskiego\n"
            "pod Zieloną ruzgą Oddali\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria Tertia\n"
            "ante Festum Sanctae Crucis Proxima 1736 Anno\n"
            "Obductia Ucciwey Kazimirzowey Tokarczykowey Ktora takowe razy\n"
            "pokazała Oczy Obiedwie popodbijane sine y Krwi pod Skurą podbi\n"
            "tione Nos Stłuczony napuchły y Krwią zaszedł na Głowę duzo ułysiania\n"
            "od pobicia pięsciami Szyia drapaniami zdrapana palec Sredni\n"
            "zębami pokąsany twarz skrwawiona y Koszula Kożuch na\n"
            "Kawałki podarty y na Wszystko Ciało Obducentka uskarża\n"
            "wała Ktoremu pobiciu daie Winę Ucciwey Jakubowey Młynarce\n"
            "Grzebienney\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria Quarta\n"
            "ante Festum Sanctae Crucis Proxima 1736 Anno\n"
            "W sprawie y Akcyi między Ucciwym Janem Jaganką Aktorem a Pozwa[nym]\n"
            "Ucciwym Maryaszem Taraszkowiczem ato ratione Szkody poczyn[io]\n"
            "ney w pszenicy tudziesz y Gęsi zabicia Aktorowi iako tę Szko[dę]\n"
            "uznał y przed Sądem zeznał Ucciwy Maryasz Tokarz że\n"
            "znaczna była w pszenicy a pozwany Swey Szkody niepokazy\n"
            "wał nikomu iaką miał od Gęsi Aktorowych Sąd między\n"
            "Stronami Sprawy wyrozumiawszy nakazuie aby pozwany za\n"
            "Gęsi y za pszenicę popasioną dał Aktorowi Złoty ieden y groszy"
        ),
    },
    {
        "nr_skanu": 675,
        "pagina": "fol. 330v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Jan Jaganka / Jan Jaganka], [Maryasz Taraszkowicz / Maryasz Taraszkowicz], [Wawrzyniec Jarząbek / Wawrzyniec Jarzębek], [Franciszek Kosiński / Franciszek Kosiołto], [Andrzej Sadowski / Andrzey Sadowski], [Jan Cwieka / Jan Cwieka], [Wojciech Żbikowski / Woyciech Zbikowski], [Jakubowa Młynarka Grzebienna / Jakubowa Młynarka Grzebienna], [Kazimierzowa Bartoszkowa / Kazimirzowa Bartoszkowa], [Kazimierzowa Tokarczykowa / Kazimirzowa Tokarczykowa], [Paweł Tokarczyk / Paweł Tokarczyk]",
        "kategoria": "Dekret / Wizja / Inkwizycja",
        "opis_pozycji": "Dokończenie dekretu między Janem Jaganką a Maryaszem Taraszkowiczem (1 zł 15 gr pod wadium 6 grzywien); wizja prosa Wawrzyńca Jarząbka wytratowanego przez bydło Jana Cwieki i Wojciecha Żbikowskiego (deputowani Franciszek Kosiołto ławnik i Andrzej Sadowski pisarz); inkwizycja z instancji Jakubowej Młynarki Grzebiennej (zeznanie Kazimierzowej Bartoszkowej o bójce Kazimierzowej Tokarczykowej z Młynarką na ulicy) i początek dekretu między nimi.",
        "kwoty": "15 gr (dokończenie 1 zł 15 gr), 6 grzywien (wadium)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Nro 15 w poniedziałek blisko przyszły bez żadney\n"
            "w innych Terminow Vadia między niemi zakładaiąc się pod [grzywna]\n"
            "mi Szescią Ktoraby Strona Stronie Szkodę miała robic [iaką]\n"
            "kolwiek dobytkiem\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria Quarta\n"
            "ante Festum Sanctae Exaltationis Sanctae Crucis\n"
            "1736 An[no]\n"
            "Wizya Prosa Ucciwego Wawrzynca Jarzębka w ktorym Prosie [iako]\n"
            "byli Szkody z Urzędu deputowani Sławetny Franciszek Ko[siołto]\n"
            "Ławnik y Andrzey Sadowski Ktorzy Prosa uznali na więc[ey iak]\n"
            "samego pożywanego y z Szyi Kanego gdysz w tym prosie iest [jescze]\n"
            "czerniesza ale ze znać co bydło poszarpało y potretowało kto[rey]\n"
            "Szkodzie daie Winę Janowi Cwiece y Woyciechowi Zbikowsk[iemu]\n\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Ucciwey Jakubowey Młynarki Grzebienney Wysłucha[na]\n"
            "iest Inkwizycyia Ktorey Inkwizycyi iest tenor takowy\n"
            "1mus Testis Ucciwa Kazimirzowa Bartoszkowa tacto pectore re[cogno]\n"
            "vit że Ucciwa Kazimirzowa Tokarczykowa przyszła do Pawła\n"
            "czyka aby poszedł młocic w tym przyszła Młynarka Grzebienna\n"
            "y rzekła ponieważ przy ludziach iestesmy teraz, o co Kazimirz[owa]\n"
            "Tokarczykowey rzekła miła Bratowa za co ty mnie publik[uiesz]\n"
            "y taiesz nietylko mnie ale dzieci moie a Ona odpowiedziała\n"
            "iescze będę ty taka Owaka psianko y ku niemu w tym Skoczyła M[ły]\n"
            "narka do niey a Kazimirzowa Tokarczykowa chciała z płota [kija?]\n"
            "ułomac ale nie ułamała tylko badyla urwała y uderzyła bady[lem]\n"
            "Młynarkę potym Obiedwie skoczyły do siebie my broniąc co raz\n"
            "narkę przez nas dostawała Młynarka alem to widziała ze\n"
            "narkę wprzod uderzyła Młynarkę Tokarczykowa\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Ucciwą Kazimirzową Tokarczykową A[ktorką]\n"
            "a Pozwaną Ucciwą Jakubową Grzebienną Młynarką ato r[atione]\n"
            "pobicia tak srogo iako iey Obductia Swiadczy Sąd między S[tronami]"
        ),
    },
]

main_data.extend(part27_scans)
with open("main_data_j26_part27.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j26_part27.json: łącznie {len(main_data)} skanów (dodano {len(part27_scans)} nowych).")
