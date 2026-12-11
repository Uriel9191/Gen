#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 1 Jednostki 32 (skany 1-25 z 306, metryki, Karta Informacyjna, okładka, pag. 1r-10v, rok 1745).
Tworzy bazę spraw main_data_j32_part1.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990281"

records_part1 = [
    {
        "nr_skanu": "1",
        "pagina": "Metryka początkowa (1959)",
        "data_rok": "1959 (mikrofilm)",
        "osoby_i_podmioty": "Brak podmiotów historycznych (metryka początkowa mikrofilmu WAP Lublin z 26 X 1959 r.)",
        "kategoria": "Metryka początkowa mikrofilmu (AP Lublin)",
        "opis_sprawy": (
            "Karta tytułowa mikrofilmu nr 110365 sporządzonego przez Laboratorium Mikrofilmowe Archiwum Dokumentacji Mechanicznej "
            "dla Wojewódzkiego Archiwum Państwowego w Lublinie dnia 26 października 1959 r. (Akta Miasta Kraśnika, nr tomu 16)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "WOJEWÓDZKIE\n"
            "ARCHIWUM PAŃSTWOWE\n"
            "LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 16\n"
            "NR MIKROFILMU 110365\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\n"
            "POCZĄTEK\n"
            "DN. 26 M-C 10 ROK 1959 r."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "2",
        "pagina": "Metryka akt (2 IV 1959)",
        "data_rok": "1959 (mikrofilm)",
        "osoby_i_podmioty": "Brak podmiotów historycznych (metryka akt Wojewódzkiego Archiwum Państwowego w Lublinie)",
        "kategoria": "Metryka akt (Wzór 1 AP Lublin)",
        "opis_sprawy": (
            "Formularz archiwalny 'Metryka akt' (Wzór 1) Wojewódzkiego Archiwum Państwowego w Lublinie: Księga m. Kraśnika Dekreta Manifesta, "
            "sygnatura archiwalna 16, data przygotowania akt do mikrofilmowania 2 IV 1959 r., ilość zdjęć 300, nr książki kontrolnej 110365."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Wojewódzkie Archiwum Państwowe w LUBLINIE ul. Narutowicza 10, tel. 37-19 | Wzór 1 | METRYKA AKT\n"
            "Wypełnia archiwum\n"
            "1. Nazwa Archiwum\n"
            "2. Nazwa zespołu lub zbioru: Księga m. Kraśnika Dekreta Manifesta\n"
            "3. Sygnatura archiwalna: 16\n"
            "4. Data przygotowania akt do mikrofilmowania: 2.IV.1959r.\n"
            "5. Ilość zdjęć: 300\n"
            "6. Nr książki kontrolnej: 110.365"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "3",
        "pagina": "Karta Informacyjna",
        "data_rok": "1959 (mikrofilm)",
        "osoby_i_podmioty": "Brak podmiotów historycznych (karta informacyjna mikrofilmu)",
        "kategoria": "Karta informacyjna mikrofilmu",
        "opis_sprawy": (
            "Karta informacyjna mikrofilmu dla księgi 'Kraśnik 16': łączna ilość zdjęć 300, wykaz stron pustych niefilmowanych "
            "(59v, 66, 104, 104v, 150v, 151, 151v, 152, 152v, 155v), wymiary jednostki archiwalnej 33 x 21 cm."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Kraśnik 16\n"
            "KARTA INFORMACYJNA\n"
            "Łączna ilość zdjęć: 300\n"
            "Wykaz stron pustych niefilmowanych: 59v, 66, 104, 104v, 150v, 151, 151v, 152, 152v, 155v.\n"
            "Wymiary dokumentu, obmiar jednostki archiwalnej w cm. wysokość x szerokość: 33 x 21"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "4",
        "pagina": "Okładka przednia",
        "data_rok": "1745–1749, 1755",
        "osoby_i_podmioty": "Brak podmiotów historycznych (okładka księgi miejskiej nr 16)",
        "kategoria": "Okładka i tytulatura archiwalna tomu",
        "opis_sprawy": (
            "Przednia okładka woluminu z naklejką tytułową: 'Miasto Kraśnik. Dekreta Manifesta Wizye Intromissye, Cyrkularze Skarbowe. "
            "Od Roku 1745. do 1749. 1755. Nro 16.' oraz sygnaturą dawną 'Nro onucy N 460'."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Miasto Kraśnik.\n"
            "Dekreta Manifesta Wizye Intromissye, Cyrkularze Skarbowe.\n"
            "Od Roku 1745. do 1749. 1755\n"
            "Nro 16.\n"
            "[na lewo:] Nro onucy [?] N 460"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "5",
        "pagina": "pag. 1",
        "data_rok": "1745 (wzm. 1827)",
        "osoby_i_podmioty": (
            "Doliński (podpis weryfikacyjny z 1827 r.); "
            "Maciej Fruga (Uczciwy, protestant); Wojciech Ćwik (młodzian, obwiniony); "
            "Mosiek Rzeźnik (Niewierny, aktor); Jan Okoń (Uczciwy, pozwany); "
            "Maciej Paździk [Ryczek?] (Uczciwy, pozwany); "
            "Michał Sołoniak (złodziej, wzm.); Szafra [Szafran?] Moskowicz (wzm.); Saul Rzeźnik (wzm.); Dawid Rzeźnik (wzm.)"
        ),
        "kategoria": "Otwarcie księgi (1745) / Protestacja Frugi vs Ćwik / Dekrety Mośka Rzeźnika / Rejestr długów Michała Sołoniaka",
        "opis_sprawy": (
            "1) Na górze parafka z 1827 r.: 'Doliński S. P. P. Kr.' oraz nagłówek 'Pag. 1'. "
            "2) Protestacja Uczciwego Macieja Frugi przeciw młodzianowi Wojciechowi Ćwikowi o uderzenie kijem za ucho aż spuchło i zerwanie czapki z głowy (`Feria Secunda ante Dominicam Exaudi 1745`). "
            "3) Dekret w sprawie Niewiernego Mośka Rzeźnika przeciw Uczciwemu Janowi Okoniowi o dług 17 zł 20 gr za skóry (pozwany przyznał 14 zł; spłata w 2 ratach po 7 zł na św. Kiliana i NMP). "
            "4) Dekret Mośka Rzeźnika przeciw Uczciwemu Maciejowi Paździkowi [Ryczkowi?] o 9 zł 2 gr (spłata w 2 ratach po 4 zł 16 gr). "
            "5) Wykaz długów złodzieja Michała Sołoniaka wobec kupców i rzeźników żydowskich (u Mośka 28 zł 15 gr, u Szafrana Moskowicza 35 zł — wziął 8 zł, u Saula Rzeźnika 2 zł 2 gr, u Dawida Rzeźnika zastaw za 18 zł)."
        ),
        "kwoty_i_podatki": "17 zł 20 gr (2 x 7 zł); 9 zł 2 gr (2 x 4 zł 16 gr); długi Sołoniaka: 28 zł 15 gr, 35 zł (8 zł), 2 zł 2 gr, 18 zł",
        "transkrypcja": (
            "Pag. 1. [parafka: Doliński SPP Kr., Nonparulis?]\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Dominicam Exaudi Proxima Anno Dni 1745\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciej Fruga z wielkim żalem protestował się przeciw Wojciechowi Ćwice Młodzianowi który zapomniawszy boiaźni Bożey y miłości bliźniego bez dania okazyi testanta kijem za ucho uderzył od którego uderzenia ucho lewe protestant pokazał sine y pod uchem szyia napuchła tenże protestant od tegoż uderzenia naraz ucho uszygnie że niesłyszy po którym uderzeniu protestantowi czapkę z głowy zerwał y uciekł.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Niewiernym Mośkiem Rzeźnikiem Aktorem a Pozwanym Uczciwym Janem Okoniem oto ratione długu za skóry że Aktor pretenduie u Pozwanego złotych siedmnaście y groszy 20 a pozwany nieprzyznaie tylko złotych czternaście. Sąd między stronami sprawy wyrozumiawszy nakazuie pozwanemu ażeby bez obrazy Pana Boga oddał Aktorowi złotych czternaście dwiema ratami po złotych siedm pierwszą ratę po ś. Kilianie nazaiutrz drugą ratę także nazaiutrz po ś. Nawiedzenia Matki Nayświętszey które raty ażeby pozwany punktualnie wypłacił Ninieyszym Dekretem powtórnie nakazuiemy pod winą zachwytu od Aktora albo grabieżą inquantum Aktorowi pozwany według terminów naznaczonych nieuspokoi.\n"
            "Sub Eodem Actu\n"
            "W sprawie z teyże skóry między pomienionym Mośkiem Aktorem a Pozwanym Uczciwym Maciejem Paździkiem [Ryczkiem?] ratione przyznanego długu złotych dziewięciu y groszy dwóch który dług sąd nakazuie aby pozwany oddał dwiema ratami pierwszą ratę w poniedziałek przyszły zł: cztery y groszy szesnaście drugą ratę nazaiutrz po świętym Kilianie tyleż.\n"
            "Sub Eodem Actu\n"
            "Sprawa przed sąd wniesiona według których to Aktorów regestrów się niesie y tak wiele maią długu u Michała Sołoniaka Moskale [Mosiek?] długu złotych 28 y gr 15 na ten dług wziął zło: siedm, Naistole [Naistole?]... zło: 35 na to wziął zło: ośm, Szafran Moskowicz zło:... wziął zło: 9, Saul Rzeźnik zło: 2 y gr 2 ten nie... Bakalarz w... pretendował zło: 13 kapiraku... zło: 9 prowizyi na to wziął zło: 4. Więcey się dłużników nieznaydowało. Item Dawid Rzeźnik przyniósł zastaw tegoż Michała Sołoniaka w złotych ośmnastu winnych temu ten zastaw..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "6",
        "pagina": "pag. 1v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Wojciech Zdyb [lub Błąka?] (Uczciwy, aktor); Jędrzej Rzadkowski (Uczciwy, pozwany); "
            "Maciej Piotrowczyk (Uczciwy, aktor); Marcin Morel (Uczciwy, pozwany); "
            "Jakub Wojciechowski (Uczciwy, ślusarz, instancyonujący / aktor); Pan Gronowski Żołnierz (1mus Testis); "
            "Maciej Latoszowicz (Sławetny, pozwany); Antoni Latoszowicz (pozwany)"
        ),
        "kategoria": "Taksa zastawu / Spór o wygon zarzecki / Spór o poręby / Inkwizycja ślusarza Wojciechowskiego vs Latoszowicze",
        "opis_sprawy": (
            "1) Taksa fantów za 10 zł. "
            "2) Sprawa Uczciwego Wojciecha Zdyba [lub Błąki?] przeciw Uczciwemu Jędrzejowi Rzadkowskiemu o staie roli na wygonie zarzeckim wykopane z chrustów i choiny (sąd przysądza rolę aktorowi, ale nakazuje zaorać lub zapłacić pozwanemu w innym miejscu). "
            "3) Sprawa Uczciwego Macieja Piotrowczyka przeciw Uczciwemu Marcinowi Morelowi o kąt pary porębów (aktor bez opowiedzi urzędowej odjechał z chałupy, nie zrobił okien, pieca i drzwi; sąd nakazał pozwanemu oddać 5 zł za ten kąt). "
            "4) Inkwizycja z instancji Uczciwego Jakuba Wojciechowskiego ślusarza przeciw Sławetnym Maciejowi i Antoniemu Latoszowiczom (`Feria Sexta ante Dominicam Trinitatis 1745`, 1mus Testis Pan Gronowski żołnierz o bójce w gospodzie) oraz początek dekretu."
        ),
        "kwoty_i_podatki": "10 zł (taksa); 5 zł (za poręby)",
        "transkrypcja": (
            "1v\n"
            "...czkę [kaczkę?] kałamaikową którą otaxowali złotych 10\n"
            "Actum Crasnicij Coram Officio Composito Feria Quarta post Pentecosten Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Uczciwym Wojciechem Zdybem [Błąką?] Aktorem a Pozwanym Uczciwym Jędrzejem Rzadkowskim oto ratione staia roli na wygonie zarzeckim które teraz pozwany zaorał a to staie roli Aktor wykopał. Sąd między stronami sprawy wyrozumiawszy a ponieważ się z Inkwizycyi pokazało że to staie kopał z dużey choiny y doły na tymże staiu równał więc Sąd Aktorowi to staie przysądza y bliższym czyni iednak Sąd nakazuie Aktorowi aby Pozwanemu w inszym mieyscu staie za staie odorał lub zaoranie zapłacił.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Maciejem Piotrowczykiem Aktorem a Pozwanym Uczciwym Marcinem Morelem oto ratione kąta pary porębów z tey racyi że Aktor zaiechał pokoryto świnie bez opowiedzi urzędowey czego był niepowinien czynić ponieważ raz uczynili reus od tey chałupy a w recessie pług y z chałupy zabierał Aktor iako okno piec blachę y drzwi. Sąd między stronami sprawy wyrozumiawszy nakazuie aby za to porąbanie Aktor dał pozwanemu złoty ieden y koryto kazał... dać pozwanemu.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Dominicam Trinitatis Proxima Anno Dni 1745\n"
            "Na Instancyą Uczciwego Jakuba Wojciechowskiego wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Pan Gronowski Żołnierz zeznał że przyszli Sławetni Maciej Latoszowicz y Antoni Latoszowicz na gospodę będąc podpiłemi zanim Jakub ślusarz y zaraz począł mówić Maciej Latoszowicz po co mnie nachodzisz co mu odpowiedział nie za tobą to chodzę w tym się poczęli przemawiać w tymże przemawianiu dał Maciej Latoszowicz ślusarzowi policzek aż mu krew uchem poszła, potym we drzwiach drugi raz go uderzył a ślusarz Macieja Latoszowicza uchwycił za piersi, potym po trzeci raz się pochwycili u szyi ślusarz z Macieiem a Antoni Latoszowicz z tyłu za czuprynę uchwycił ślusarza y za piec się wepchnęli.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Jakubem Wojciechowskim Ślusarzem Aktorem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "7",
        "pagina": "pag. 2",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jakub Wojciechowski (ślusarz, aktor); Maciej Latoszowicz (Sławetny, pozwany); Antoni Latoszowicz (pozwany); "
            "Mordka Abramowicz (Niewierny, obywatel kraśnicki, aktor); Wawrzyniec Sołoniak (Uczciwy, pozwany); "
            "Szymonowa Eliaszowiczowa (Niewierna, wierzycielka zastawna); "
            "Paweł Biegay (Uczciwy, obdukcja); Kazimierz Kowalski (z Karczmisk? obwiniony)"
        ),
        "kategoria": "Dekret Wojciechowskiego vs Latoszowicze / Dekret Mordki Abramowicza vs Sołoniak (22 zł) / Taksa pasów / Obdukcja Pawła Biegaya",
        "opis_sprawy": (
            "1) Dokończenie dekretu Jakuba Wojciechowskiego ślusarza przeciw Maciejowi i Antoniemu Latoszowiczom (Maciej ma dać 2 grzywny aktorowi i 1 grzywnę sądowi, a aktor za zatrzymanie pęt 1 grzywnę + 1 grzywnę i pół dnia więzienia; Antoni 1 grzywnę + 1 grzywnę i 1 dzień więzienia). "
            "2) Dekret w sprawie Niewiernego Mordki Abramowicza obywatela kraśnickiego przeciw Uczciwemu Wawrzyńcowi Sołoniakowi o 22 zł długu za skóry i przywilej (spłata w 3 ratach: po 10 zł i 2 zł). "
            "3) Taksa dwóch pasów krepowych w białe prążki czerwonych przyniesionych przez Niewierną Szymonową Eliaszowiczową (jeden za 2 zł 20 gr, drugi podarty za 20 gr). "
            "4) Początek obdukcji Uczciwego Pawła Biegaya pobitego przez Kazimierza Kowalskiego w polu (rany na szyi, boku i łopatkach)."
        ),
        "kwoty_i_podatki": "22 zł (Mordka Abramowicz vs Sołoniak); taksa pasów: 2 zł 20 gr + 20 gr = 3 zł 10 gr",
        "transkrypcja": (
            "2.\n"
            "...a Pozwanemi Sławetnymi Macieiem y Antonim Latoszowiczami oto ratione pobicia Aktora po dwa razy na gospodzie raz w iesieni w roku przeszłym a drugi raz teraz w święta iako protestacye świadczą Aktorowe. Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby Pozwany Maciej Latoszowicz dał Aktorowi za to iego pobicie po dwa razy grzywien dwie sądowi grzywnę iednę, Aktor zaś lubo był uderzony od Pozwanego w iesieni to się był rozsądzić z nim niezrzekał że tak długo ażeby że Pozwanemu robotę pętów którą miał u siebie do naprawy zatrzymywał o które zatrzymywanie tych pętów powtórna chałas y bitwa między niemi stała się, za które zatrzymywanie roboty ma dać Aktor pozwanemu grzywnę y sądowi grzywnę iednę y więzienia ma siedzieć pół dnia a pozwany dzień siedzieć ieden. Antoni zaś Latoszowicz że zamiast rozważania obydwóch to za czuprynę z tyłu Aktora rwał y na piec wepchnął iako się z Inkwizycyi pokazało za to ma dać Aktorowi grzywnę iednę y w więzieniu ma siedzieć dzień ieden po wyjściu zaś z więzienia maią się strony przeprosić. Także Sąd nakazuie Aktorowi ażeby pęta pozwanemu oddał iakie są czy naprawne czy nie naprawne.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Mordką Abramowiczem Obywatelem Kraśnickim Aktorem a Pozwanym Uczciwym Wawrzyńcem Sołoniakiem oto ratione winnych dwudziestu dwóch złotych za skóry y przywileiu. Sąd między stronami sprawy wyrozumiawszy nakazuie pozwanemu ażeby Aktorowi złotych dwadzieścia dwa oddał trzema ratami po złotych dziesięć pierwszą ratę na ś. Kiliana drugą ratę na ś. Nawiedzenia Matki Nayświętszey trzecią ratę na ś. Franciszek tę zaś ratę ostatnią ma oddać y z kosztami prawnemi Aktorowemi a inquantum by na pierwszey raty nieoddał według Dekretu to powinien będzie być w więzieniu osadzonym z którego niebędzie wypuszczony do tąd poko wszystkiego pomienionego długu razem nieodda.\n"
            "Sub Eodem Actu\n"
            "Taxa dwóch pasów krepowych w białe prążki czerwonych ieden co lepszy otaxowany złotych 2 gr 20 drugi dużo przechodzony y podarty w którym są dziury otaxowany gr 20 które pasy do taxy przyniosła Niewierna Szymonowa Eliaszowiczowa.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Octavam Corporis Christi proxima Anno Dni 1745\n"
            "Obdukcya Uczciwego Pawła Biegaya który takowe pokazał razy rany: na głowie do krwi przecięta na prawey stronie szyia do krwi na trzy palce przecięta pod piersią na boku prawym raz przecięty do krwi na trzy członki..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "8",
        "pagina": "pag. 2v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Paweł Biegay (obdukant); Kazimierz Kowalski (obwiniony); "
            "Janowa Łagarczyna (Uczciwa, protestantka); Maciej Łapka (Uczciwy, obwiniony / reprotestant); Jan Łagara (mąż Janowej, aktor); "
            "Dawid Maierowicz (Niewierny, aktor); Jędrzej Potokowicz (Uczciwy, pozwany)"
        ),
        "kategoria": "Obdukcja Pawła Biegaya / Spór Łagarów z Maciejem Łapką o luśnię i siekierę / Sprawa Dawida Maierowicza vs Potokowicz",
        "opis_sprawy": (
            "1) Dokończenie obdukcji Pawła Biegaya pobitego przez Kazimierza Kowalskiego. "
            "2) Protestacja Uczciwej Janowej Łagarczyny przeciw Uczciwemu Maciejowi Łapce o uderzenie luśnią za ucho i w rękę aż upadła na ziemię (`Die Sabbathi post Festum S. Joannis Baptistae 1745`). "
            "3) Reprotestacja Uczciwego Macieja Łapki przeciw Janowi Łagarze i jego żonie o przecięcie siekierą na członek. "
            "4) Dekret w sprawie Uczciwego Jana Łagary przeciw Uczciwemu Maciejowi Łapce o wzajemne pobicie (brak świadków; obie strony po 2 grzywny sądowi i 2 dni więzienia, a za szkodę w życie sądzą sąsiedzi). "
            "5) Początek dekretu Niewiernego Dawida Maierowicza przeciw Uczciwemu Jędrzejowi Potokowiczowi o dług (dokończenie na #9)."
        ),
        "kwoty_i_podatki": "Po 2 grzywny sądowi (Łagara i Łapka)",
        "transkrypcja": (
            "2v\n"
            "...na łopatkach obydwóch razów cztery krwią zaszłych długich na dobrą piędź na lewey ręce na jednym razie z tych czterech końców przecięty raz do krwi na lewey ręce pod ramieniem aż ku łokciowi raz sini y krwią zaszły na teyże ręce od łokcia aż do pięści ręka ściera sinia y krwią zaszła któremu pobiciu zadał winę Kazimierz Kowalski w polu przy oraniu obdukantowi.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabbathi post Festum Sancti Joannis Baptistae proxima Anno Dni 1745\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwa Janowa Łagarczyna słowami z wielkim żalem y płaczem protestowała się przeciw Uczciwemu Maciejowi Łapce który zapomniawszy boiaźni Bożey y miłości bliźniego protestantkę luśnią razy do krwi pozadawał które to razy takowe widziane były na policzku prawym raz do krwi co protestantka na ten czas te słowa mówiła żeś tak mi dał luśnią za ucho co niewiem iako padła na ziemię boś mówił niewiem co... na prawey ręce dwa palce sinie y krwią zaszłe na samych członkach na teyże ręce między pięścią y łokciem raz sini y krwią zaszły y do krwi przecięty.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciej Łapka reprotestował się przeciw Janowi Łagarze y Małżonce iego który takowe pokazał razy na iagodzie raz przecięty siekierą na członek tenże reprotestant powiada lubo napleczach sinich niemiał że Łagarczyna kijem po plecach biła y w rękę.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sanctorum Petri et Pauli Apostolorum Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Uczciwym Janem Łagarą Aktorem a Pozwanym Uczciwym Maciejem Łapką oto ratione pobicia się między sobą iako ich protestacye świadczą. A ponieważ na to strony świadectwa niemaią z którego się okazyia wszczęła y kto kogo pierwey uderzył tylko z ich wymowy przed sądem iako sobie w oczy wymawiali że Aktor z swoią żoną zastąpili idącemu z pola pozwanemu którey go w zagrodzie Aktor zaiął. Sąd tedy między stronami sprawy wyrozumiawszy nakazuie ażeby strony obiedwie po grzywien dwie Sądowi po grzywnie iedney y w więzieniu Aktor ma siedzieć dwa dni pozwany dzień ieden a po wyjściu z więzienia aby się przeprosili, ieżeli zaś który z nich ma szkodę uczynioną ma sąsiadów tę szkodę obwieść y co uzna powinna być ta szkoda oddana.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Dawidem Maierowiczem Aktorem sprawy a Pozwanym Uczciwym Jędrzejem Potokowiczem oto ratione długu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "9",
        "pagina": "pag. 3 (dublet mikrofilmu)",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Dawid Maierowicz (aktor); Jędrzej Potokowicz (pozwany); "
            "Grzegorz Pilaszkiewicz (Sławetny, aktor); Błażej Nauminski (Uczciwy, pozwany); "
            "Wojciech Troyczak (Uczciwy, aktor) z małżonką; Jakub Bielecki (Uczciwy, pozwany) z małżonką"
        ),
        "kategoria": "Dekret Dawida Maierowicza vs Potokowicz (34 zł 18 gr 1 szel.) / Zabity wieprz Pilaszkiewicza / Spór Troyczaków vs Bieleccy (skan 1 z 2 dubletu)",
        "opis_sprawy": (
            "1) Dokończenie dekretu Dawida Maierowicza vs Jędrzej Potokowicz (rozliczenie zastawów za 14 zł, skór, połciów i pożyczek; łącznie 56 zł 8 gr 1 szel., po potrąceniu 22 zł zostało 34 zł 18 gr 1 szel. do spłaty w 3 ratach: 8 zł 18 gr 1 szel., 12 zł i 14 zł). "
            "2) Dekret w sprawie Sławetnego Grzegorza Pilaszkiewicza przeciw Uczciwemu Błażejowi Nauminskiemu o zabicie wieprza w ogrodzie oszacowanego na 10 zł (pozwany ma oddać 10 zł po jarmarku na św. Kilian). "
            "3) Sprawa Uczciwego Wojciecha Troyczaka i małżonki przeciw Uczciwemu Jakubowi Bieleckiemu i małżonce o pobicie i hak (nakaz stawienia świadków)."
        ),
        "kwoty_i_podatki": "34 zł 18 gr 1 szel. (raty: 8 zł 18 gr 1 szel. + 12 zł + 14 zł); 10 zł (wieprz Pilaszkiewicza)",
        "transkrypcja": (
            "3.\n"
            "przyznanego naprzód zastawę złotych czternaście za którą Pozwany iako sobie przyznał obiecał dać Aktorowi par ośm trzewików połowę męskich połowę białogłowskich a na te ośm par trzewików niedał tylko trzy pary trzewików męskich które sąd rachuie po złotych dwa zło: sześć. Item Pozwany wziął skór wołowych za złotych czterdzieści y groszy piętnaście iako karta świadczy na te złotych czterdzieści y gr 15 dał pozwany Aktorowi zło: 16. Item zło 30 Pozwany wziął pożyczanym sposobem zło: 2 y groszy 3 szeląg 1 co uczyni wszystkiego długu winnego złotych pięćdziesiąt y sześć y groszy ośmnaście szeląg ieden na ten dług dał pozwany zło: 22 zostaią się długu złotych trzydzieści cztery y groszy ośmnaście szeląg 1. Sąd między stronami sprawy wyrozumiawszy nakazuie Pozwanemu ażeby zło: 34 gr 18 szel: 1 oddał na trzy raty pierwszą ratę na święty Kilian zło: 8 y gr 18 sz: 1, drugą ratę na Wniebowzięcie Nayświętszey Panny Maryi zło: 12, trzecią ratę na święty Franciszek złotych 14 które raty y powtóre Pozwanemu ninieyszym Dekretem nakazuiemy ażeby punktualnie oddawał a co zaś będzie miał Aktor kosztów prawnych to ma pozwany Aktorowi przy ostatniey racie oddać.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Quartam post Pentecosten proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Sławetnym Grzegorzem Pilaszkiewiczem Aktorem a Pozwanym Uczciwym Błażeiem Nauminskim oto ratione zabicia wieprza Aktorowego którego oszacowano urzędnie zło: dziesięć. Sąd między stronami sprawy wyrozumiawszy lubo pozwany w ogrodzie zabił ale że ten wieprz pierwszy raz tam wszedł czego był pozwany czynić nad miarę zabił za którego wieprza ma pozwany dać Aktorowi w Niedzielę po jarmarku blisko przyszłym na św. Kilian zło: dziesięć, po przeczytaniu po dekrecie ma pozwany w więzieniu iść za kłótnię y dotąd siedzieć będzie poko się niezaręczy pewną rękomią iako odda.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Wojciechem Troyczakiem y Małżonką iego Aktorami a Pozwanym Uczciwym Jakubem Bieleckim y Małżonką iego oto ratione pobicia się między sobą o hak do którego Aktorowa małżonka wpisała się a Pozwany powiada że iego własny. Sąd między stronami sprawy wyrozumiawszy nakazuie stronom ażeby o to pobicie świadectwo stawili..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "10",
        "pagina": "pag. 3 (dublet mikrofilmu)",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Dawid Maierowicz; Jędrzej Potokowicz; Grzegorz Pilaszkiewicz; Błażej Nauminski; "
            "Wojciech Troyczak z małżonką; Jakub Bielecki z małżonką"
        ),
        "kategoria": "Dublet mikrofilmu pag. 3 (skan 2 z 2)",
        "opis_sprawy": (
            "Druga klatka mikrofilmu tej samej strony pag. 3 (identyczna treść jak skan #9: dekret D. Maierowicza vs J. Potokowicz, sprawa wieprza G. Pilaszkiewicza vs B. Nauminski oraz sprawa W. Troyczaka vs J. Bielecki)."
        ),
        "kwoty_i_podatki": "34 zł 18 gr 1 szel.; 10 zł",
        "transkrypcja": (
            "3. [dublet mikrofilmu — identyczna strona jak na skanie #9]\n"
            "W sprawie Niewiernego Dawida Maierowicza vs Jędrzej Potokowicz (reszta długu 34 zł 18 gr 1 szel. w trzech ratach)... "
            "W sprawie Sławetnego Grzegorza Pilaszkiewicza vs Uczciwy Błażej Nauminski o wieprza (10 zł)... "
            "W sprawie Uczciwego Wojciecha Troyczaka vs Uczciwy Jakub Bielecki..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "11",
        "pagina": "pag. 3v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jakub Bielecki (Uczciwy, instancyonujący / pozwany) z małżonką Jadwigą; Wawrzyniec Starobrat (Uczciwy, 1mus Testis); "
            "Wojciech Troyczak (Uczciwy, aktor) z małżonką; Jakub Troyczak (wzm.)"
        ),
        "kategoria": "Inkwizycja i dekret w sprawie haka i bójki Troyczaków z Bieleckimi",
        "opis_sprawy": (
            "1) Inkwizycja z instancji Uczciwego Jakuba Bieleckiego i jego małżonki Jadwigi: 1mus Testis Uczciwy Wawrzyniec Starobrat zeznał o kłótni przy rzece między Troyczakową a Jadwigą Bielecką o hak (do wyciągania drzewa/płótna?), biciu kijem w rzece i pogoni przed domem Młynarza. "
            "2) Dekret w sprawie Uczciwego Wojciecha Troyczaka z małżonką przeciw Uczciwemu Jakubowi Bieleckiemu i małżonce o hak i bójkę (Troyczakowi kazano dać pozwanym 3 grzywny, sądowi 2 grzywny, a za udział kobiet w bójce na drodze umarzają koszty)."
        ),
        "kwoty_i_podatki": "3 grzywny (pozwanym) + 2 grzywny (sądowi) od Troyczaka; 3 grzywny + 2 grzywny od Bieleckich",
        "transkrypcja": (
            "3v\n"
            "Na Instancyą Uczciwego Jakuba Bieleckiego y Małżonki iego wysłuchana iest Inkwizycya:\n"
            "1mus Testis Uczciwy Wawrzyniec Starobrat zeznał: wyszedłem na podwórze a one się wadziły w rzece Troyczakowa wydzierała hak a Jadwiga mówiła niewydrę to, Jadwiga mówiła do dziewki aby po matkę poszła, matka przyszedłszy bez wielkiey rozmowy uderzyła Troyczakową przez rękę kijem, drugi raz w ramię w głowę, potym wyszedwszy z rzeki Troyczakowa y ułamała w płocie kawałek kija uderzyła nim Jadwigę któren kij ułamał się, potym zaś w rzece w pytwie trzy pochwyciły się ręce mówiąc czyie ma być, z daleka był. Wyszedłszy z rzeki uciekała Troyczakowa przed niemi a Młynarka za nią biegła przed niemi uciekaiąc ułamawszy w płocie kawałek kija uderzyła nim Jadwigę w pysk... raniła na drodze... kawałek kija znowu cisnęła na Jadwigę, dognawszy Młynarka Troyczakową... spociła się... poszła do chałupy a one się wadziły na drodze.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Wojciechem Troyczakiem y Małżonką iego Aktorami a Pozwanymi Uczciwymi Jakubem Bieleckim y Małżonką iego oto ratione uparcia się w hak w któren uparła się małżonka Aktorowa a ten hak iako się z Inkwizycyi pokazało że ten hak gołąb [?] z rzeki y przy nim iest y nieoddawał go do schowania Aktorowom tylko otworzył swoim własnym iako żonę za rękę wzięła... za to ma dać Aktorom Pozwany grzywien trzy Sądowi grzywien dwie y w więzieniu ma siedzieć dni dwa. A lubo zaś Aktorowa żona upierała się w hak a Pozwanego małżonka z córką swoią iey niedały... kijem czyli pociaskiem ią pobiły iako raz pokazywała za które pobicie ma dać Aktorom grzywien trzy Sądowi grzywien dwie y w więzieniu dzień siedzieć a co się zaś dostało Pozwaney na drodze od Aktorki ponieważ Pozwana z córką swoią goniły to Sąd umarza że niepowinny były gonić..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "12",
        "pagina": "pag. 4",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Wojciech Troyczak (aktor); Jakub Bielecki (pozwany); "
            "Lewek Lewkowicz [Józef Lewkowicz?] (Niewierny, obywatel kraśnicki, protestant); Jankiel Moskowicz (Niewierny, arendarz kraśnicki); Mordka Abramowicz (Niewierny, arendarz); "
            "Józef Leybowicz [Lochowicz?] (Niewierny, aktor); Bartłomiej Rzadkowski (Uczciwy, pozwany) z synem; "
            "Szafra [Szafran?] (Niewierna, aktorka); Augustyn Piotrowczyk (Uczciwy, pozwany)"
        ),
        "kategoria": "Manifestacja o konfiskatę chleba Żydowi / Dekret o zostawione żelaza u chłopa w drodze / Sprawa o posag z Marcinem Kępą",
        "opis_sprawy": (
            "1) Dokończenie dekretu Troyczaka vs Bielecki (przeprosiny w domu aktorów). "
            "2) Protestacja Niewiernego Lewka Lewkowicza przeciw arendarzom kraśnickim Jankielowi Moskowiczowi i Mordce Abramowiczowi o narzucenie owsa na szynk i napaść z czeladnikami o rzekome sprzedawanie chleba na Rynku (zabranie chleba za 1 zł, kwarty i miary koni; protestant oświadcza, że nie piecze na handel, tylko na własną potrzebę, `Feria Secunda ante Festum S. Margarithae 1745`). "
            "3) Dekret w sprawie Niewiernego Józefa Leybowicza przeciw Uczciwemu Bartłomiejowi Rzadkowskiemu o zostawienie żelaz w drodze u chłopa z powodu ustania konia (pozwany ma przywieźć żelaza, a za dwie sztuki zapłacić po połowie). "
            "4) Początek sprawy Niewiernej Szafry [Szafrany?] przeciw Uczciwemu Augustynowi Piotrowczykowi o dług zapisany przez Marcina Kępę."
        ),
        "kwoty_i_podatki": "60 zł (za owies), 17 zł za korzec (taksa); 2 zł (za drogę po żelaza)",
        "transkrypcja": (
            "4.\n"
            "...ale się swego czasu odwe niewinne na sie w nerce upominać po uspokoieniu w grzywnach tak strony tak y Sąd ma Aktor z swoią małżonką sąsiadami godnemi w domu Aktorów przeprosić.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sanctae Margarithae Virginis et Martyris proxima Anno Dni 1745\n"
            "Przed Urzędem y Aktami Wójtowskiemi y Ławniczemi przysięgłemi kraśnickiemi osobiście stanąwszy Niewierny Lewek Lewkowicz Obywatel Kraśnicki solennie z wielkim żalem protestował się przeciw Niewiernym Jankielowi Moskowiczowi y Mordkowi Abramowiczowi Arendarzom kraśnickim którzy u protestanta wzięli owsa na szynk po korców osmnascie do którego owsa przyidzie dopłacić ieszcze złotych szescdziesiąt tych tedy pieniędzy pomienieni Arendarze protestantowi do tych nieoddawszy zaś rzucili na protestanta kalumnię że wypiekasz na Rynek do przedania chleb o co się protestant świadkami wywiedzie iako gwałtem na Rynek chleba na przedaż niepiekł, lubo też Arendarze przysłali ze dwóch którzy przy arendzie są y wzięli but butek dziewięć co ten chleb niebył na żaden handel pieczony tylko słudzy skarbowi mieli go zabrać... tenże chleb kazali byli zabrać y potym nazad oddać... tegoż dnia zaraz Arendarze przysłali wymiaru protestantowi ich miarą kwarty dwie z tych miar dwóch niedość na targowey miary półtora korca, za tegoż wymiaru na korzec chcą po złotych siedmnaście o co iterum atque iterum protestant protestuie się y deklaruie świadkami wywieść się iako na żaden handel chleba niepiekło tylko na swoię potrzebę.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sanctae Margarithae Virginis et Martyris proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Niewiernym Józefem Leybowiczem Aktorem a Pozwanym Uczciwym Bartłomiejem Rzadkowskim oto ratione zostawienia żelaz w drodze u chłopa których to żelaz Aktor na dwie fuzorach [furach?] y skórowym... wzięli byli w drodze u chłopa którego konia syn Pozwanego zostawił a temu chłopu nic oddania niedał ani temu chłopu podziękował. Sąd między stronami sprawy wyrozumiawszy nakazuie Pozwanemu aby po te żelaza poiechał y one przywiózł, a za drogę aby Pozwany dał złotych dwa z których dwóch złotych ma Pozwany zapłacić praczek za dwie sztuki, a za te dwie sztuki które Aktor dał za dwie Sąd rozcina ażeby oba dwa szkodowali po któremu poniewaz ma świadectwo na to niemaże że ustał koń w drodze wskazować Aktorowi tego zaś konia Sąd nakazuie Aktorowi iako y Pozwanemu ażeby tego chłopa zgodzili ażeby tego niewinnego na drodze po tym niegrabiono za nich.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewierną Szafrą Aktorką a Pozwanym..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "13",
        "pagina": "pag. 4v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Szafra [Szafrana?] (Niewierna, aktorka); Augustyn Piotrowczyk (Uczciwy, pozwany); Marcin Kępa (wzm.); "
            "Wawrzyniec Wróbel [Jordel?] (Uczciwy, wizja / aktor); Jonasz Jazdzyk (Uczciwy); "
            "Józef Troyczak (Uczciwy, budujący dom — libertacja); "
            "Grzegorz Jazdzyk (Uczciwy, pozwany)"
        ),
        "kategoria": "Sprawa o kartę Marcina Kępy (40 zł) / Wizja szkód / Libertacja budowlana Józefa Troyczaka / Sprawa o pobicie syna w tatarkach",
        "opis_sprawy": (
            "1) Dokończenie sprawy Szafry vs Augustyn Piotrowczyk o dług 40 zł z karty Marcina Kępy (dylacja do piątku na okazanie karty lub świadków). "
            "2) Wizja urzędowa z udziałem Uczciwego Wawrzyńca Wróbla [Jordela?] na niwce Uczciwego Jonasza Jazdzyka (brak szkód w zbożu, tylko trawa wypasiona i łajno końskie). "
            "3) Libertacja budowlana na 6 niedziel od podatków potocznych i szarwarków dla Uczciwego Józefa Troyczaka. "
            "4) Sprawa Uczciwego Wawrzyńca Wróbla [Jordela?] przeciw Uczciwemu Grzegorzowi Jazdzykowi o pobicie kijem syna aktora na niwce (sąd nakazał sąsiadom oszacować szkodę w tatarce — 6 snopów i w owsie — 2 snopy, a za pobicie syna na #14)."
        ),
        "kwoty_i_podatki": "40 zł (karta M. Kępy); 6 niedziel libertacji budowlanej (Józef Troyczak); 6 snopów tatarki + 2 snopy owsa",
        "transkrypcja": (
            "4v\n"
            "...Uczciwym Augustynem Piotrowczykiem oto ratione długu którego zaciągnął na Aktorki Marcin Kępa na któren dług w nie... Aktorka pokazała na złotych 40 a drugą kartę ma mieć na większy dług którą kartę Aktorka powiada że mi się zgubiła czyli zginęła na co ma świadectwo mieć Aktorka iż przy nich Marcin Kępa pieniądze dał, a lubo pozwany tego długu niewie ani go zna ale z tey racyi iest pozwany do sądu że półtory ćwierci pola trzyma które były Marcinowi Kępie w posagu za żonę dane. A ponieważ teraz Aktorka nieprezentuie kart na ten dług zaczym Sąd daie dyllacyi do Piątku blisko przyszłego aby Aktorka karty prezentowała albo świadectwo stawiła pozwany zaś bez pozwu ma stanąć do sądu pod temi terminami wyżey wyrażonemi.\n"
            "Sub Eodem Actu\n"
            "Wizya na którą wyprowadzał Urząd Oboyga Uczciwy Wawrzyniec Wróbel [Jordel?] na niwkę Uczciwego Jonasza Jazdzyka na którey niwce żadney szkody niewidzieli w zbożu, tylko trawa wypasiona y łajno końskie.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Józef Troyczak żądał od pomienionego Urzędu libertacyi od podatków potocznych krom Rzeczypospolitey podatków. A że zaś Urząd wiedząc dobrze o zwyczaiu dawnym że kto kolwiek mieszczanin czyli przedmieszczanin budować zaczął więc takowemu dawana była libertacya od podatków potocznych. Zaczym y temu pomienionemu Józefowi Troyczakowi Urząd daie libertacyą do roku sześciu niedziel od podatków y szarwarków około miasta.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Wawrzyńcem Wróblem Aktorem a Pozwanym Uczciwym Grzegorzem Jazdzykiem oto ratione pobicia kijem syna Aktorowego którego niezastał w żadnym zbożu aby szkodę czynił ale go bił na przyłogu y to wypasionym iako wizya urzędna widziała w którym to mieyscu bit na którym niebyło tylko same łayno końskie. Tenże pomieniony Grzegorz Jazdzyk wyprowadził sąsiadów do szkody w tatarce y w owsie którzy uznali w tatarce szkody snopów sześć w owsie snopów dwa które szkody pozwany kładzie na syna Aktorowego że oni tę szkodę uczynili. Sąd między stronami sprawy wyrozumiawszy nakazuie... aby lubo niezastał pozwany w szkodzie ani świadectwa ma czyli tę szkodę Aktorowi synowie uczynili czy nie iednak sąd przysądza aby dał snopów sześć snopów tatarki a owsa dwa... zaś pozwany wiedząc dobrze o tym y widząc że tam tak wiele pasą oni mogli tę szkodę uczynić a na iednym się pomścił a którego w szkodzie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "14",
        "pagina": "pag. 5",
        "data_rok": "1745 (wzm. 1729)",
        "osoby_i_podmioty": (
            "Wawrzyniec Wróbel (aktor); Grzegorz Jazdzyk (pozwany); "
            "Szymonowa Eliaszowiczowa (Niewierna, obywatelka kraśnicka, wierzycielka); "
            "Szafrana [Szafra?] (Niewierna, obywatelka kraśnicka, aktorka); Augustyn Piotrowczyk (Uczciwy, pozwany); Marcin Kępa (zaciągający dług w 1729 r.); Kazimierz Łysak (szwagier Marcina Kępy)"
        ),
        "kategoria": "Dokończenie dekretu Wróbla vs Jazdzyk / Taksa sukien / Sprawa Szafrany vs Piotrowczyk o dług Marcina Kępy z 1729 r.",
        "opis_sprawy": (
            "1) Dokończenie dekretu Wawrzyńca Wróbla vs Grzegorz Jazdzyk (za pobicie syna ma dać 1 grzywnę aktorowi, koszta prawne, 1 grzywnę sądowi i siedzieć w więzieniu). "
            "2) Taksa trzech łokci starej kramraszowej spódnicy, chustki płótna łokciowego i zawiniątka białego (po 2 szóstaki bite) zastawionych u Niewiernej Szymonowej Eliaszowiczowej. "
            "3) Sprawa Niewiernej Szafrany obywatelki kraśnickiej przeciw Uczciwemu Augustynowi Piotrowczykowi o dług 30 zł zaciągnięty na jesieni w roku 1729 przez Marcina Kępę (szwagra Kazimierza Łysaka); sąd odesłał wycenę ćwierci pola sąsiadom i wyznaczył Augustynowi Piotrowczykowi i Kazimierzowi Łysakowi czas na ugodę."
        ),
        "kwoty_i_podatki": "1 grzywna + 1 grzywna (Jazdzyk); taksa: 2 + 2 + 1 szóstaki bite; 30 zł (dług Marcina Kępy z 1729 r.)",
        "transkrypcja": (
            "5.\n"
            "...[nie]zastawszy bez boiaźni Bożey bił czego był bezprawnie nieczynić aby człeka niewinnie kijem bił za które pobicie ma Aktorowi dać grzywnę iednę y koszta prawne wrócić Sądowi także grzywnę iednę y w więzieniu ma póty siedzieć poko nieodda tak Aktorowi iako y Sądowi według dekretu naznaczonego lub się niezaręczy iako uspokoi po oddanych grzywnach maią się z osobna przeprosić.\n"
            "Sub Eodem Actu\n"
            "Taxa wszystkich trzech łokci starey z kadziutami iedwabnemi przewiązaney po rączkach z rąbkami która oszacowana szóstaków bitych dwa, chustka płótna łokciowego tkana z krawami w którey płótno niebyło zupełnego łokcia oszacowana szóstaków bitych dwa, zawiniątko małe bez połowy pudełka oszacowane szóstak bity te rzeczy do taxy dała Niewierna Szymonowa Eliaszowiczowa Obywatelka kraśnicka.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sanctae Margarithae Virginis et Martyris proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Niewierną Szafraną Obywatelką Kraśnicką Aktorką a Pozwanym Uczciwym Augustynem Piotrowczykiem oto ratione długu złotych trzydziestu iako karty świadczą od roku 1729tym zaciągnionego na jesień dług od Marcina Kępy który ten dług zaciągał według powieści Aktorki że nic niewie taż Aktorka będąc pytana dla czego się o ten dług przez tak niemały czas nieupominała taż odpowiedziała że iedno z łaski Bożey miała się lepiey a drugie że były czasy złe y niespokoyne y do tego spodziewałam się że sam lub Marcin Kępa do swych gruntów powróci lub dzieci iego a że zaś do tych czas żadnego niewidać y do tego przy dokumentach iako przeczytano pomiędzy teraz na tego grunta rekwiruię usilnie aby mi oddane były. Sąd tedy widząc słuszność że każdego swego potrzeba zaczym sprawy między stronami wyrozumiawszy ponieważ będą świadkowie dwornym Kazimierz Łysak a szwagier Marcina Kępy któremu to Kazimierzowi Łysakowi to za prawo sąd nienakazuie tego długu płacić ponieważ te ćwierć puscił w possessyą Augustyn Piotrowczyk Andrzejowi Rzadkowskiemu aby z podatku zasiewał do czasu pewnego. Więc Sąd nakazuie aby Uczciwy Kazimierz Łysak wziął czworo sąsiadów aby ciż sąsiedzi według sprawiedliwości świętey tę ćwierć oszacowali..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "15",
        "pagina": "pag. 5v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Szymon Kilianek (Sławetny, aktor); Maciej Jaroszłowicz (Uczciwy, pozwany); "
            "Jędrzej Cel [Cielej?] (Sławetny, wójt / ogrodnik); Mikołaj Biegay (Sławetny, obecny); Wojciech Kościelny (wzm., za Piefsoniaka?); "
            "Grzegorz Pilaszkiewicz (Sławetny, aktor); Błażejowa Nauminska (Uczciwa, pozwana)"
        ),
        "kategoria": "Dekret Kilianka vs Jaroszłowicz (spalona chałupa) / Wizja przy figurze murowanej / Dylacja Pilaszkiewicza vs Nauminska",
        "opis_sprawy": (
            "1) Dekret w sprawie Sławetnego Szymona Kilianka przeciw Uczciwemu Maciejowi Jaroszłowiczowi o kwaterę pola po pożarze chałupy (pozwany zaczął się budować na pogorzelisku; aktor chciał ją odkupić; sąd nie przymusza pozwanego do sprzedaży, ale nakazuje zapłacić aktorowi za kopaninę, `Feria Quarta ante Festum S. Mariae Magdalenae 1745`). "
            "2) Wizja urzędowa w ogrodzie Sławetnego Jędrzeja [?] przy figurze murowanej z udziałem Mikołaja Biegaya (o ścianę stodoły). "
            "3) Sprawa Sławetnego Grzegorza Pilaszkiewicza przeciw Uczciwej Błażejowej Nauminskiej o zniewagę publiczną i przeklinanie (dylacja do środy na stawienie świadków)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "5v\n"
            "...[z] czego zaś słuszny finalny Dekret nastąpi.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sanctae Mariae Magdalenae Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Sławetnym Panem Szymonem Kiliankiem Aktorem sprawy a Pozwanym Uczciwym Maciejem Jaroszłowiczem oto ratione kwatery pola która się Pozwanemu po ojcu y matce iego w podziale dostała na którey kwaterze pobudynki stały które przez przypadkowy ogień spaliły się na którey kwaterze pozwany zaczął się budować a lubo Aktor przy teyże kwaterze ma drugą kwaterę także z podziału po oycu y matce żoniney pozostałą y chce do teyże kwatery Aktor u Pozwanego przykupić według taxy iako sąsiedzi oszacowali którey kwatery Pozwany niechce przedać Aktorowi. Sąd między stronami sprawy wyrozumiawszy stosuiąc się według Prawa iż każde dziedzictwo tak na syna iako y córkę per medium spada y równy podział biorą zaczym Sąd Pozwanego od teyże kwatery nieodpędza ani go nieprzymusza do przedania ponieważ się zaczął iuż budować iednak Sąd nakazuie Pozwanemu ażeby Aktorowi na kopaninach nieprzeszkadzał ponieważ Aktor tak swoią iako y Pozwanego kwaterę skopał którą kopaninę ma zasiewać poko niewytrzyma za swoię pracę y koszta.\n"
            "Sub Eodem Actu\n"
            "Wizya do ściany uczyniona w ogrodzie Sławetnego Jędrzeja... za figurą murowaną... z którey wizyi uznali Sławetni Mikołaj Biegay Mieszczanin... że ściana popękana y... stodoły tylko... zgnitey... Sławetnego Grzegorza Pilaszkiewicza y Wojciecha Kościelnego.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sanctae Mariae Magdalenae Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Sławetnym Grzegorzem Pilaszkiewiczem Aktorem sprawy a Pozwaną Błażejową Nauminską oto ratione publiki iako się żali Aktor iż go pozwana publikowała y iego samego y żonę iego y córkę... na którą publikę ma Aktor świadectwo... na tę publikę y przeklinanie donosili. Sąd tedy w tey sprawie daie dyllacyi do środy przyszłey aby Aktor świadectwo stawił pozwana zaś ma stanąć bez pozwu na termin wyżey wyrażony.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sanctae Annae Matris Christi Domini proxima Anno Dni 1745"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "16",
        "pagina": "pag. 6",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Katarzyna Stasicowa Wdowa (Uczciwa, aktorka); Kazimierz Stolarski (Uczciwy, pozwany); Zofia ze Stasiców Stolarska (nieboszczka, żona pozwanego); "
            "Marcin Stasic (brat Katarzyny, wzm.); Jan Sienkiewicz [Senczewski?] (Pan, z Ludwinowa/Ludmiłówki?)"
        ),
        "kategoria": "Wielki dekret sukcesyjny Katarzyny Stasicowej wdowy przeciw Kazimierzowi Stolarskiemu (podział ćwierci pod Dąbrową)",
        "opis_sprawy": (
            "Szczegółowy dekret w sprawie Uczciwej Katarzyny Stasicowej wdowy przeciw Uczciwemu Kazimierzowi Stolarskiemu o sukcesję po zmarłej Zofii ze Stasiców (żonie pozwanego, z którą mieszkał 25 lat w Kraśniku, z czego 7 lat na służbie, i miał pięcioro dzieci). Powódka wyliczała posag i dobytek Zofii (`34 zł` gotówki, krowy, żupan, 5 kop żyta, tatarka, owies, pszenica, połeć słoniny), a pozwany dowodził długów, pogrzebu (`70 zł`) i kupna krowy u Pana Senczewskiego w Ludwinowie. Sąd przysądził aktorce połowę ćwierci pod Dąbrową i połowę siedliska Stasicowskiego (drugą połowę zostawiając Stolarskiemu dożywotnio, a po jego śmierci krewnym aktorki), oraz nakazał wydać aktorce 5 zagonów pszenicy, 8 zagonów żyta i jedną poduszkę."
        ),
        "kwoty_i_podatki": "34 zł + 6 zł (posag); 22 zł (za pszenicę); 70 zł (koszt pogrzebu i obiadu); 48 zł (dług); podział roli",
        "transkrypcja": (
            "6.\n"
            "W sprawie y Akcyi między Uczciwą Katarzyną Stasicową Wdową Aktorką sprawy a Pozwanym Uczciwym Kazimierzem Stolarskim oto ratione sukcessyi po zmarłey Zofii de gente Stasicównie a Małżonce Pozwanego z którą mieszkał przez lat dwadzieścia pięć tu w Kraśniku mieszkaiąc krom tych siedm lat siedm iak na służbę poszedł iednak przez te lat siedm często gęsto na służbie będąc do żony przyieżdał y dziatek z nią pięcioro miał które pomarły tak Aktorowa... takowe pretensye że zostało po teyże Zofii Stasicównie złotych 34 krów dwie żupan futrem podszyty kożuch kurtek za który położyła Aktorka w pretensyach swoich zło: 6, żyta niemłoconego kop pięć, młoconego żyta w... szpernimiu korzec ieden, tatarki półtory ćwierci, owsa półkorca, pszenicy zasianey staie iedno, żyta stay dwoie, słoniny połeć. Po tey zaś Zofii a małżonce Stolarskiego zostało gruntu półtrzeciey ćwierci, na które pretensye Pozwany swoie także pretensye pokazał: iż ożeniwszy się z Zofią nieboszczką którą w ubóstwie u dziewki poiął mieszkaiąc z sobą dorabiali się z sobą nim się ieszcze poszła za Pozwanego dała nieboszczykowi Marcinowi Stasicowi bratu swemu a oycu Aktorki pszenicy korcy dwa a korzec po zło: 11 których to pieniędzy nieodbierałam. Item tenże Pozwany powiedział że lubo poszedł na służbę tom ile możności moiey dawał iako żonie na wszelkie potrzeby. Item tenże Pozwany na pogrzeb żony dał y na obiad za duszę iey złotych siedmdziesiąt. Item w pretensyi swoiey podał że mu żona takową dyspozycyą uczyniła aby ćwierć siedliska za duszę rodziców naszych dobrze uczynił półćwierci zaś po iey babce postąpiła iako mężowi darowała, z tey zaś ćwierci która iest pod Dąbrową takową dyspozycyą uczyniła aby oną otrzemał wianek za duszę rodziców aby dobrze uczynił. Item o krowę takową replikę dał że ze służby w Ludwinowie u Im Pana Senczewskiego kupiłem ią y tam ią wychowałem potym ią dałem żonie cielną od którey przychowała drugą krowę. Na ostatek zaś takową relacyą dał żem żonie nieboszczce dał był zło: 48 y za te pieniądze wsiała pszenicy zagonów iedenaście y żyta zagonów dwadzieścia cztery. Sąd między stronami sprawy wyrozumiawszy y ich pretensye zrektyfikowawszy nakazuie Pozwanemu ażeby Aktorce połowę ćwierci ustąpił tey ćwierci która iest pod Dąbrową y półćwierci przy siedlisku w... Stasicowskiey, ćwierć zaś siedliska Stasicowską ma pozwany póki życia iego zażywać a po zeyściu z tego świata taż ćwierć ma się dostać do rąk krewnych Aktorki, tegoż Aktorka ma dać pozwanemu pszenicy zagonów pięć żyta zagonów ośm y poduszkę iednę, Aktorka zaś z tego połćwierci wszelkie ma powinności ma płacić tak skarbowe iako y mieyskie... wkrótce Sąd umarza."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "17",
        "pagina": "pag. 6v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Grzegorz Pilaszkiewicz (Sławetny, aktor); Błażejowa Nauminska (Uczciwa, pozwana); "
            "Franciszek Potokowicz (Sławetny, Burmistrz kraśnicki, protestant); Lewek Chaimowicz [Łazarzowicz?] (Niewierny, obwiniony) z małżonką; "
            "Pan Sułowski (Żołnierz skarbowy, protestant); Franciszek Potokowicz (Sławetny, obwiniony); "
            "Antoni Szulciński (Uczciwy, nabywca); Stanisław Partyka (Uczciwy, zbywca)"
        ),
        "kategoria": "Dekret Pilaszkiewicza vs Nauminska / Protestacja burmistrza Potokowicza vs Lewek Chaimowicz / Protestacja żołnierza skarbowego / Kwitacja Szulcińskiego (24 zł)",
        "opis_sprawy": (
            "1) Dekret w sprawie Sławetnego Grzegorza Pilaszkiewicza przeciw Uczciwej Błażejowej Nauminskiej o przeklinanie i zniewagę (1 dzień więzienia, przeprosiny w domu i zwrot kosztów). "
            "2) Protestacja Sławetnego Franciszka Potokowicza Burmistrza kraśnickiego przeciw Niewiernemu Lewkowi Chaimowiczowi i jego żonie o zniewagi słowne (`Feria Tertia post Festum Assumptionis BMV 1745`). "
            "3) Protestacja Pana Sułowskiego Żołnierza skarbowego przeciw Sławetnemu Franciszkowi Potokowiczowi o słowa nieuczciwe ('nie iest on żołnierz skarbowy ale... sługa mieyski'). "
            "4) Kwitacja Uczciwego Antoniego Szulcińskiego, który oddał Stanisławowi Partyce za ogród Partyczyński resztę sumy 2 zł 4 gr (z całkowitej taksy 24 zł; dokończenie na #18)."
        ),
        "kwoty_i_podatki": "24 zł (ogród Partyczyński: oddane 22 zł + 2 zł 4 gr)",
        "transkrypcja": (
            "6v\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Grzegorzem Pilaszkiewiczem Aktorem a Pozwaną Uczciwą Błażejową Nauminską oto ratione przeklinania Aktora y małżonki iego iako się z Inkwizycyi pokazało. Sąd między stronami sprawy wyrozumiawszy nakazuie Pozwaney aby za przeklinanie Aktora poszła na więzienie w którym ma siedzieć dzień ieden a po wyjściu z więzienia godnemi ludźmi w domu przeprosić ma y koszta prawne aby wróciła.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Tertia post Festum Assumptionis in Coelum Gloriosissimae Mariae Virginis proxima Anno Dni 1745\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Franciszek Potokowicz Burmistrz kraśnicki solennie z wielkim żalem protestował się przeciw Niewiernemu Żydowi Lewkowi Chaimowiczowi oraz małżonce protestanta słowy nieuczciwemi zbeształa... w czym był pijany na które słowa... ma protestant świadectwo.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Pan Sułowski Żołnierz Skarbowy protestował się przeciw Sławetnemu Franciszkowi Potokowiczowi iż go słowy nieuczciwemi zbeształ mówiąc nie iest on żołnierz skarbowy ale iest sługa mieyski y mam cię za sługę y szarpacza które słowa słyszał Mosiek Arendarz.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Gloriosissimae Virginis Mariae Proxima 1745 Anno\n"
            "Kwitacya Uczciwego Antoniego Szulcińskiego który przy Urzędzie Oboygim oddał resztę z ogroda Partyczyńskiego złotych dwa groszy cztery Uczciwemu Stanisławowi Partyce iako zło: 24 są temuż pomienionemu Partyce według taxy urzędney przyznane ażeby odebrał z tychże ogroda Partyczyńskiego złotych według przyznania tegoż Partyki iako iuż odebrał różnemi czasy od pomienionego Antoniego Szulcińskiego zło: 22 gr 26 do tey tedy należy się oddać według taxy pomienionemu Partyce zło: 2 gr 4 które pomieniony Partyka odebrawszy z nich... zło: dwóch groszy 4 kwituię..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "18",
        "pagina": "pag. 7",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Stanisław Partyka (Uczciwy, kwitujący); Antoni Szulciński (Uczciwy, nabywca); "
            "Augustyn Piotrowczyk (Uczciwy, kwitujący); Jędrzej Przybylski (Uczciwy, płacący); Józef Laska [Łaska?] (Uczciwy, płacący); "
            "Mordka Abramowicz (Niewierny, obywatel kraśnicki, protestant); Jakub Herszkowicz (Niewierny, obwiniony); W. Imć Pan Komisarz Sądów Komisarskich (apelacja)"
        ),
        "kategoria": "Kwitacja Partyki z Szulcińskim / Kwitacja Piotrowczyka z Przybylskim i Laską (16 zł) / Protestacja Mordki Abramowicza vs Jakub Herszkowicz",
        "opis_sprawy": (
            "1) Dokończenie kwitacji Stanisława Partyki z odbioru 22 zł 26 gr (oraz dopłaty 2 zł 4 gr?) od Antoniego Szulcińskiego za ogród Partyczyński. "
            "2) Kwitacja Augustyna Piotrowczyka z odbioru 16 zł (z 20 zł na dwóch stajkach na ćwierci Jasiewiczowskiej, po potrąceniu 4 zł) od Uczciwych Jędrzeja Przybylskiego i Józefa Laski (`Feria Sexta ante Festum S. Augustini 1745`). "
            "3) Protestacja Niewiernego Mordki Abramowicza obywatela kraśnickiego przeciw Niewiernemu Jakubowi Herszkowiczowi o pobicie na Woli (pchnięcie ze schodów ratusza i uderzenie pięścią w zęby aż wybito dwa zęby w obecności Starszych; dokończenie i apelacja do Komisarza na #19)."
        ),
        "kwoty_i_podatki": "22 zł 26 gr (kwitacja Partyki); 16 zł (kwitacja Piotrowczyka)",
        "transkrypcja": (
            "7.\n"
            "...y zdawnieyszych pieniędzy odebranych złotych 22 gr 26 kwituię nic sobie sprawa własności tenże pomieniony Partyka do pomienionego ogroda Partyczyńskiego niemoże mieć ani sukcessorom swoim ale iuż ku pomienionego Antoniego Szulcińskiego y iego sukcessorów własne do którego ogroda affektuiąc się iż nigdy ani moi sukcessorowie nieodpowiedzą bądź intromissować się gdyż mnie nieypodpisnemu z tego ogroda stało się zadosyć według taxy iako iest otaxowany na co dla lepszey wagi y wiary iako pisać nieumieiętny swą ręką własną kładę Znak Krzyża Świętego Stanisław Partyka +\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Festum Sancti Augustini Proxima Anno Domini 1745to\n"
            "Niżey na podpisie wyrażony zeznaię skryptem moim iż odebrałem od Uczciwego Jędrzeja Przybylskiego y Józefa Laski Przedmieszczan kraśnickich mnie dekretem przysądzonych sub Actu Feria Sexta ante Festum Sancti Stanislai Episcopi proxima Anno 1745 złotych szesnaście o to z długu którym miał na dwóch staykach na ćwierci Jasiewiczowskiej złotych dwadzieścia a dekretem mnie odciągniono złotych cztery z których to zło: szesnastu odebrania pomienionych Jędrzeja Przybylskiego y Józefa Laskę kwituię Augustyn Piotrowczyk +\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Festum Sancti Egidij Proxima Anno Dni 1745\n"
            "Przed tymże Urzędem y Aktami Wójtowskiemi kraśnickiemi osobiście stanąwszy Niewierny Mordka Abramowicz Obywatel Kraśnicki solennie się z wielkim żalem protestował przeciw Niewiernemu Żydowi Jakubowi Herszkowiczowi który zapomniawszy boiaźni Bożey y miłości bliźniego protestanta w Woli podkupił którego był szargał... protestanta w dobry sposób mówił za coś mnie podkupił wszak się niegodzi podkupować tenże Jakub protestanta tylko za kołnierz z tyłu pchnął na schody ratiszowe upadłszy protestant plecami na wznak plecy y głowę potłukł sobie potym co ledwo wstawszy poszedł do Starszego skarżyć na niego tamże w domu Starszego przy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "19",
        "pagina": "pag. 7v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Mordka Abramowicz (protestant); Jakub Herszkowicz (obwiniony); "
            "Paweł Rodzonek (Uczciwy, instancyonujący); Maciej Latoszowicz (Sławetny, taksator); Marcin Zdyb (taksator); Szymon Fultowski [Sutuński?] (taksator); Antoni Tokarczyk (taksator); Piotr Wolak (nieboszczyk) z Maryanną małżonką; Grzegorz Wolak (syn Piotra); Balcer Wolak (syn Piotra); "
            "Adam Pefsoniak (Sławetny, zbywca) z Ewą małżonką; Wojciech Potokowicz (Sławetny, nabywca) z Franciszką Jasiowiczówną małżonką; Piotr Potokowicz (sąsiad); Dziadkowski (sąsiad); "
            "Franciszek Potokowicz (Burmistrz); Mikołaj Okoń (ławnik); Jan Morel (ławnik); Andrzej Sadłowski (pisarz); Wojciech Płaza (sługa miejski)"
        ),
        "kategoria": "Apelacja Mordki Abramowicza / Taksa ćwierci Wolakowskiej (45 zł) / Intromisja Wojciecha Potokowicza na niwkę za 60 zł",
        "opis_sprawy": (
            "1) Dokończenie protestacji Mordki Abramowicza przeciw Jakubowi Herszkowiczowi (wybicie dwóch zębów i apelacja do W. Imć Pana Komisarza Sądów Komisarskich Zamku Zamoyskiego). "
            "2) Taksa ćwierci Wolakowskiej na Górach po nieboszczykach Piotrze Wolaku i Maryannie na `45 zł` na instancję Uczciwego Pawła Rodzonka (taksatorzy: Sławetny Maciej Latoszowicz, Marcin Zdyb, Szymon Fultowski, Antoni Tokarczyk; obecni synowie Grzegorz i Balcer Wolakowie, którzy zezwolili na sprzedaż, `Feria Sexta post Festum S. Egidii 1745`). "
            "3) Intromisja Sławetnego Wojciecha Potokowicza i Franciszki z Jasiowiczów małżonków na niwkę za ogrodem wymieńskim kupioną za `60 zł` od Sławetnego Adama Pefsoniaka i Ewy małżonki (między miedzami Piotra Potokowicza i Dziadkowskiego; przy burmistrzu F. Potokowiczu, ławnikach M. Okoniu, J. Morelu, M. Latoszowiczu, pisarzu Andrzeju Sadłowskim i słudze Wojciechu Płazie)."
        ),
        "kwoty_i_podatki": "45 zł (taksa ćwierci Wolakowskiej); 60 zł (sprzedaż niwki Pefsoniaka Potokowiczowi)",
        "transkrypcja": (
            "7v\n"
            "oczach iego powtórnie dał protestantowi pięścią w zęby któremu od uderzenia zęby uchwiały y zębów dwa zęby wybił przy obecności Starszego y na protestanta tamże wołał ty złodzieiu coś krowę ukradł więc o to pobicie y zadanie złodzieystwa niemogąc u Starszych dojść sprawiedliwości appelluie do W. Imci Pana Kommissarza Sądów Kommissarskich Zamku Zamoyskiego.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Egidij Proxima Anno Dni 1745\n"
            "Na Instancyą Uczciwego Pawła Rodzonka będąc zaproszeni Sławetni Maciej Latoszowicz Marcin Zdyb Szymon Fultowski [Sutuński?] Antoni Tokarczyk do oszacowania ćwierci Wolakowskiey na Górach leżącey po niegdy zmarłych Piotrze Wolaku y Maryannie małżonce iego na którey ćwierci długi po tychże Wolakach małżonkach są a w tym długu pomienionego Piotra Wolaka zezwolenie iako bliższego krewnego tychże Wolaków małoletnich albo też synowie ieden Grzegorz a drugi Balcer ci będący ieszcze młodzi... gdyby od tychże wyżey pomienionych przywołani ażeby ten dług płacili żeby im ćwierć niebyła przedana którzy takową odpowiedź dali że my niemamy za naszych rodziców czym płacić y na to przedanie zezwolili którą to ćwierć ciż wyżey pomienieni otaxowali krom kosztów złotych czterdzieści pięć.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Nativitatis Beatissimae Mariae Virginis Proxima Anno Dni 1745\n"
            "Intromissya do niwki na ogrodzie wymieńskim leżącey między miedzami z iedney strony Sławetnego Piotra Potokowicza z drugiey strony niwki Dziadkowskiego którą to niwkę pomienioną przedali wiecznemi czasy Sławetni Adam Pefsoniak y Ewa małżonka iego za summę złotych polskich sześćdziesiąt Sławetnemu Wojciechowi Potokowiczowi y Franciszce de gente Jasiowiczównie małżonce iego y ich sukcessorom na którą intromissyą byli Sławetni mężowie Franciszek Potokowicz Burmistrz Mikołaj Okoń Jan Morel Maciej Latoszowicz Ławnicy Andrzej Sadłowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Wojciecha Płazę sługę mieyskiego pod zieloną rózgą oddali.\n"
            "Sub Eodem Actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "20",
        "pagina": "pag. 8",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Piotr Wolak (nieboszczyk) z Maryanną małżonką; Mosiek Abramowicz (Niewierny, arendarz kraśnicki); Piotr Rodzonek (Uczciwy, zbywca długu); "
            "Jan Szubartowski (Uczciwy, młynarz podmłyński, nabywca) z Maryanną małżonką; "
            "Mordka Abramowicz (kwitujący, podpis hebrajski); Piotr Rodzonek (płacący); "
            "Maciej Latoszowicz (Sławetny, ławnik i cechmistrz, protestant); Jan Morel (Sławetny, cechmistrz, obwiniony) z żoną"
        ),
        "kategoria": "Intromisja Jana Szubartowskiego na ćwierć Wolakowską (58 zł) / Kwitacja Mordki Abramowicza (13 zł) / Protestacja Latoszowicza vs Morel",
        "opis_sprawy": (
            "1) Intromisja Uczciwego Jana Szubartowskiego młynarza podmłyńskiego i jego żony Maryanny na ćwierć Wolakowską na Przedmieściu Górach (między miedzami Pysikowskiej i innymi), sprzedaną przez Uczciwego Piotra Rodzonka za długi zmarłego Piotra Wolaka wobec arendarza Mośka Abramowicza i samego Rodzonka za łączną sumę `58 zł` (z zaznaczeniem, że na pierwyszey intromisyi pod wyżey zapisanym atagem? było `45 zł`). "
            "2) Kwitacja Mordki Abramowicza (z podpisem hebrajskim) z odbioru od Uczciwego Piotra Rodzonka `13 zł` za dług nieboszczyka Piotra Wolaka (`Feria Quinta post Festum Nativitatis BMV 1745`). "
            "3) Początek protestacji Sławetnego Macieja Latoszowicza ławnika i cechmistrza przeciw Sławetnemu Janowi Morelowi cechmistrzowi o zelżenie w domu protestanta po sesji braterskiej (`Feria Quarta post Festum Exaltationis S. Crucis 1745`, dokończenie na #21)."
        ),
        "kwoty_i_podatki": "58 zł (ćwierć Wolakowska); 13 zł (kwitacja Mordki Abramowicza)",
        "transkrypcja": (
            "8.\n"
            "Intromissya do ćwierci Wolakowskiey nazwaney na Przedmieściu Górach leżącey między miedzami z iedney strony Pysikowskiey z drugiey strony... tey ćwierci do teyże pomienioney ćwierci Wolakowskiey będąc ieszcze małoletnich dwóch synów po nieboszczyku Piotrze Wolaku oycu ich któren to nieboszczyk z żoną swoią takowe nieboszczyk długi winni byli Niewiernemu Mośkowi Abramowiczowi na ten czas Arendarzowi kraśnickiemu tudzież drugi dług Uczciwemu Piotrowi Rodzonkowi który chował za swe pieniądze tegoż pomienionego Piotra Wolaka małżonkę a matkę tychże synów z których zezwoleniem tę ćwierć przedał... Piotr Rodzonek za swoy dług y Mośkowi Uczciwemu Janowi Szubartowskiemu młynarzowi podmłyńskiemu y Maryannie małżonce iego y sukcessorom ich za summę złotych polskich pięćdziesiąt y ośm na którey intromissyi byli ciż sami co y na pierwszey intromissyi pod wyżey zapisanym atagem.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta post Festum Nativitatis Beatissimae Mariae Virginis Proxima Anno Dni 1745\n"
            "Niżey na podpisie wyrażony zeznawam skryptem moim iż odebrałem od Uczciwego Piotra Rodzonka za móy dług który miałem u nieboszczyka Piotra Wolaka złotych 13 z którey sumy dobrą wolą ustąpiłem złotych dwa które się maią obrócić do kosztu na co iako odebrałem złotych 13 kwituię się iż iuż niepowinienem się o ten dług nikomu z sukcessorów Wolaków upominać na co się podpisuię Mordka Abramowicz [podpis hebrajski]\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Festum Exaltationis Sanctae Crucis Proxima Anno Dni 1745\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Maciej Latoszowicz Ławnik y Cechmistrz kunsztu szewskiego który się solennie protestował przeciw Sławetnemu Janowi Morelowi Cechmistrzowi tegoż pomienionego kunsztu że on w domu protestanta będąc sesya braterska w domu protestanta tedy pomieniony Jan Morel przy braci nic niemówił aż się wszyscy porozchodzili potym tylko sami dwóch zostawszy z żoną trzecią Jana Morela tenże Jan Morel zadał protestantowi żeś iest..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "21",
        "pagina": "pag. 8v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Maciej Latoszowicz (protestant); Jan Morel (obwiniony); "
            "Stanisław Kilianek (Uczciwy, instancyonujący / aktor); Józef Troyczak (Uczciwy, 1mus Testis); Mikołaj Przepad (nieboszczyk) z żoną; "
            "Błażejowa Pefsoniaczka (Niewierna? / Uczciwa, pozwana); "
            "Lochmanowa [Lochowowa?] Wdowa (Niewierna, obywatelka kraśnicka, aktorka); Dominik Frankiewicz (Sławetny, pozwany); Szymon Marszałek (Sławetny, sukcesor?); Kasper Frankiewicz (nieboszczyk, ojciec Dominika); Wojciech Frankiewicz (brat Dominika?)"
        ),
        "kategoria": "Inkwizycja o umowie nawozu (Kilianek vs Przepad) / Spór Kilianka z Pefsoniaczką / Spór Lochmanowej wdowy z Frankiewiczem (dług i pobicie)",
        "opis_sprawy": (
            "1) Dokończenie protestacji Macieja Latoszowicza vs Jan Morel (wyzywanie od złodzieja). "
            "2) Inkwizycja z instancji Uczciwego Stanisława Kilianka (1mus Testis Uczciwy Józef Troyczak zeznał o ugodzie nieboszczyka Mikołaja Przepada z Kiliankiem co do ćwierci pola za `20 zł`, `Feria Sexta post Festum Exaltationis S. Crucis 1745`). "
            "3) Sprawa Uczciwego Stanisława Kilianka przeciw Błażejowej Pefsoniaczce o grzechu zabrania z pola ojcowego (dylacja do środy). "
            "4) Początek dekretu Niewiernej Lochmanowej wdowy obywatelki kraśnickiej przeciw Sławetnemu Dominikowi Frankiewiczowi i Szymonowi Marszałkowi jako sukcesorom nieboszczyka Kaspra Frankiewicza o dług `12 zł 28 gr` z dekretu z `1731 r.` oraz okaleczenie przez Wojciecha Frankiewicza (dokończenie na #22)."
        ),
        "kwoty_i_podatki": "20 zł (ugoda Kilianka z Przepadem); 12 zł 28 gr (dług Kaspra Frankiewicza z 1731 r.)",
        "transkrypcja": (
            "8v\n"
            "o które zadanie złego słowa pytał się iego co to znaczy a on odpowiedział żeś złodziey czego w klastro powtarzał a protestant niemaiąc z nim okazyi nie... tamże oświadczył u iego małżonki o co iterum atque iterum protestuie.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Exaltationis Sanctae Crucis Proxima Anno Dni 1745\n"
            "Na Instancyą Uczciwego Stanisława Kilianka wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Józef Troyczak zeznał że byłem ia y Adam Pefsoniak przy ugodzie kiedy się udał nieboszczyk Mikołaj Przepad z Stanisławem Kiliankiem o ćwierć pola na nawóz między któremi takowa umowa była że Stanisław Kilianek dał Przepadovi ćwierć za złotych dwadzieścia z tych złotych 20 ażeby płacił podatki mieyskie y powinności dworskie czynsz wszelki, a na drugi zaś rok to kolwiek takowa umowa była ażeby współ zbierać miało być Przepadowe ranne y ziarno, Stanisław zaś Kilianek aby żniwiarzów y kosiarzów y zgrabić y związać tylko do wszelkiej gotowości miał przyjść Przepad.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda in Vigilia Sancti Mathaei Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Uczciwym Stanisławem Kiliankiem Aktorem a Błażejową Pefsoniaczką oto ratione grzechu zabrania z pola ojcowego a ponieważ pozwany zabiera się na świadectwo że miał nieboszczyk ociec żony iego siać... Sąd w tey sprawie daie dyllacyi do środy przyszłey ażeby pozwany stawił świadków z strony swoiey y... ma stanąć pod temi terminami bez pozwu.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewierną Lochmanową [Lochowową?] Wdową Aktorką Obywatelką kraśnicką a Pozwanym Sławetnym Dominikiem Frankiewiczem oto ratione długu y Sławetnym Szymonem Marszałkiem Sukcessorami nieboszczyka Kaspra Frankiewicza oto ratione długu po tymże nieboszczyku pozostałego według regestru złotych dwanaście y groszy 28 dekretem dawnym osądzonego sub Actu Feria Quarta ante Festum Conversionis..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "22",
        "pagina": "pag. 9",
        "data_rok": "1745 (wzm. 1731)",
        "osoby_i_podmioty": (
            "Lochmanowa Wdowa (aktorka); Dominik Frankiewicz (pozwany); Szymon Marszałek (sukcesor); Kasper Frankiewicz (nieboszczyk, ojciec); Wojciech Frankiewicz (brat Dominika, obwiniony o pobicie)"
        ),
        "kategoria": "Dokończenie dekretu Lochmanowej wdowy vs Dominik Frankiewicz (25 zł na ogrodzie po przysiędze w bożnicy)",
        "opis_sprawy": (
            "Dokończenie dekretu Niewiernej Lochmanowej wdowy przeciw Dominikowi Frankiewiczowi (za dług z `1731 r.` oraz okaleczenie aktorki przez Wojciecha Frankiewicza): łącznie dług na ogrodzie wynosi `25 zł` oraz `9 zł 11 gr` za okaleczenie i cyrulika. Sąd nakazał wdowie przysiąc w bożnicy na rodał po św. Franciszku o prawdziwości długu `25 zł`, a po przysiędze będzie mogła sprzedać ogród (lub zatrzymać go do wiosny, oddając resztę nad 25 zł)."
        ),
        "kwoty_i_podatki": "12 zł 28 gr + 12 zł 12 gr = 25 zł (dług na ogrodzie z 1731 r.); 9 zł 11 gr (za okaleczenie i cyrulika)",
        "transkrypcja": (
            "9.\n"
            "Sancti Apostoli Proxima Anno Dni 1731. Naprzód zło: ieden przyznany y groszy 28. Item sprzecznego długu którego się Aktorka pretenduie u sukcessorów pomienionego nieboszczyka złotych czternaście zatym że z tego narobił Wojciech Frankiewicz z Stanisławem bratem swoim co uczyni okrom przyznanego złotego iednego y groszy 28 złotych 25 na któren dług miała Aktorka przysiądz ale tych czas przez lat czternaście nieprzysięgła. Item za okaleczenie teyże Aktorki którey okaleczył był Wojciech Frankiewicz Sąd przysądził pod czasem wyżey wyrażonym za cierpliwość y cerulika zło: trzynaście y groszy ośmnaście na któren to zło: 13 y groszy ośmnaście została Aktorka Wojciechowi Frankiewiczowi winna... za które dano zło: 15. Sąd między stronami sprawy wyrozumiawszy a że pomienionego Wojciecha Frankiewicza w Kraśniku niemasz któren Aktorkę okaleczył na którego ogrodzie iest wszystek dług dekretem zapisany aby Aktorka na tym ogrodzie dochodziła Aktorka to iest Dekret Sąd ninieyszy nakazuie ażeby na złotych dwadzieścia pięć od aktu dzisieyszego po świętym Franciszku w pierwszą środę przysięgła iako iey winne są prawdziwie którą przysięgę ma wykonać w Bożnicy na Rodale według roty w zakonie opisaney. Za okaleczenie zaś y cerulikowi za pobicie rany dekretem przysądzone było złotych trzynaście y groszy ośmnaście tudzież zło: ieden y groszy 23 przyznany z tych tedy złotych trzynaście y groszy iedenaście Sąd ninieyszy wytrąca za kożuch którego się do tego okaleczenia skarga u... złotych ośm zostanie się na to okaleczenie y na cerulika zło: dziewięć y groszy iedenaście które to zło: 9 y gr 11 dekretem nakazuiemy ażeby pomieniony Dominik Frankiewicz ponieważ iest teraz possesorem tegoż ogroda oddał po świętym Franciszku we środę pierwszą y tey przysięgi ma słuchać kiedy będzie Aktorka przysięgała po wykonaney zaś przysiędze na zło: 25 według zapisania tego długu na ogrodzie ma teraz wolność do tegoż ogroda ażeby go komu chciała w sumie swych zło: 25 a ieżeli niebędzie mogła dostać takowego to ma trzymać do wiosny przyszłey któren to ogród pod wolną intromissyą ma iey być oddany przy odebraniu zaś tego ogroda od niey maią iey być oddane koszta prawne.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Festum Sancti Mathaei Proxima Anno Dni 1745"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "23",
        "pagina": "pag. 9v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jędrzej Łazarz [Lazarowicz?] (Uczciwy); Stanisław Kilianek (Uczciwy); Jan Garczyński (przedmieszczanin, taksator); Wojciech Troyczak (Uczciwy, poszkodowany w rzepie) z małżonką; "
            "Stanisław Kilianek (Uczciwy, aktor); Błażejowa Pefsoniaczka (Uczciwa, pozwana); Mikołaj Przepad (nieboszczyk) z żoną; Adam Pefsoniak (wzm.); "
            "Paweł [Biegay?]; Jakub [Bielecki?]"
        ),
        "kategoria": "Wizja szkody w rzepie (14 zł) / Dekret Kilianka vs Błażejowa Pefsoniaczka (20 zł na polu)",
        "opis_sprawy": (
            "1) Wizja szkody w rzepie na ćwierci urzędowej z instancji Uczciwego Jędrzeja Łazarza, Stanisława Kilianka i Jana Garczyńskiego przedmieszczanina (małżonka Wojciecha Troyczaka zdybała wieprza nieboszczyka Jerzyka, który zrył rzepę; szkodę oszacowano na `14 zł`). "
            "2) Dekret w sprawie Uczciwego Stanisława Kilianka przeciw Błażejowej Pefsoniaczce o `20 zł` długu na ćwierci pola (zapisanego na spółkę z nieboszczykiem Mikołajem Przepadem); sąd nakazał przysiąc Kiliankowi za dwa tygodnie na prawdziwość długu `20 zł`."
        ),
        "kwoty_i_podatki": "14 zł (taksa szkody w rzepie); 20 zł (dług na ćwierci pola Kilianka vs Przepad)",
        "transkrypcja": (
            "9v\n"
            "Wizya szkody w rzepie do którey wyprowadzili urzędnicy na instancyą Uczciwego Jędrzeja Łazarza [Lazarowicza?] Uczciwych Stanisława Kilianka y Jana Garczyńskiego przedmieszczanina... rzepy z rytey na noc ieden z tychże rzepy gospodarz Uczciwy Wojciech Troyczak w teyże rzepie małżonka Troyczakowa zdybawszy wieprza pomienionego Jędrzeja z rzepy zagnali na podwórze winnego to wszystko tamże... głowę y nogi poślednią przednią y łachą charta co ciż pomienieni zeznawali że z niego nic niebędzie gdyż dużo potłuczony oraz tegoż wieprza ciż pomienieni otaxowali zło: czternaście.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Stanisławem Kiliankiem Aktorem sprawy a Pozwaną Błażejową Pefsoniaczką oto ratione złotych dwudziestu które dał nieboszczykowi Mikołaiowi Przepadovi na ćwierć pola z tey racyi że ćwierć pola miał zasiewać w pierwszym roku sam na siebie a na drugi rok miał nieboszczyk Przepad z żoną y zasiać potym miał Kilianek swoiem kosztem sprzątać tylko do gotowego Przepada przywitać... iako z świadectwa zeznał Adam Pefsoniak y Paweł... tenże Stanisław Kilianek z nieboszczykiem Przepadem miał ugodę że mu miał płacić za to zło: 20 iakie w tymże polu do trzeciego roku... za to zaś odrzucam iednak co mogę... z napisu pomienionego Przepada... tenże sukcessorom Przepadowi neguie że to zło: 20 dał Mikołaiowi Przepadovi na ieden rok ale na dwa roki. Sąd między stronami sprawy wyrozumiawszy... przychyla się Aktorowi do Juramentu iako na ieden rok wziął zło: 20 a nie na dwa roki po wykonanym Juramencie ma tenże grzyb... wzięty z tychże wziąć Adam Pefsoniak. Kilianek zaś ma mu za żniwiarzów zapłacić któren to Jurament ma wykonać w Piątek blisko przyszły a teraz poniechał nieboszczyk Przepad za Stanisława Kilianka... na dwór oddał zło: dwa a za łowcy złotych cztery... których to czterech złotych sukcessorowie Przepadowi neguie iako... y na to wszystko przy... iak oddał y sprawdził."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "24",
        "pagina": "pag. 10",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Marko Józefowicz (Niewierny, winiarz, aktor); Maciej Baryczek (Uczciwy, pozwany); "
            "Maciej Latoszowicz (Sławetny, aktor); Antoni Troyczak (Uczciwy, pozwany); "
            "Tomasz Młynarczyk (Uczciwy, aktor); Antoni Troyczak (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret winiarza Marka Józefowicza vs Baryczek (ława przed winiarnią) / Dekret Latoszowicza vs Troyczak (4 zł) / Sprawa o szkodę w owsie",
        "opis_sprawy": (
            "1) Dekret w sprawie Niewiernego Marka Józefowicza winiarza przeciw Uczciwemu Maciejowi Baryczkowi o stawianie ławy i rąbanie drewna przed winiarnią aktora (sąd nakazał pozwanemu usunąć ławę, aby nie było szkody dla furmanów, oraz stawić w piątek człowieka, który porąbał drewno). "
            "2) Dekret w sprawie Sławetnego Macieja Latoszowicza przeciw Uczciwemu Antoniemu Troyczakowi o `6 zł` za słoninę zaciągniętych przez zmarłego ojca pozwanego (po odliczeniu 2 zł za pobicie i brak przysięgi, sąd nakazał oddać `4 zł` w niedzielę przyszłą, `Feria Quarta post Festum S. Francisci Confessoris 1745`). "
            "3) Sprawa Uczciwego Tomasza Młynarczyka przeciw Uczciwemu Antoniemu Troyczakowi o pół korca owsa za szkodę wyrządzoną przez konie pozwanego (dylacja do piątku na stawienie świadków)."
        ),
        "kwoty_i_podatki": "6 zł -> zasądzone 4 zł (Latoszowicz vs Troyczak); pół korca owsa",
        "transkrypcja": (
            "10.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Markiem Józefowiczem Aktorem sprawy a Pozwanym Uczciwym Macieiem Baryczkiem oto ratione drewna wziętego przed winiarnią Aktorową iako winiarz Aktor powiada żem zaraz począł słodów więcey y za tym drewnem poszedłem za nim któregom niechciał mu rąbać a on... uszy porąbał, na ostatku żalił się sędzia na Pozwanego że nigdy ławy przed ten grunt niebywało a teraz sobie ławę... postawił po której y po niej przechodzi. Sąd między stronami sprawy wyrozumiawszy nakazuie aby Pozwany stawił tego człowieka u kogo wziął ani przed winiarnią Aktorową którego człowieka ma stawić w Piątek blisko przyszły, ławę zaś iako tamtey z dawnych czasów rzeszki niebywało więc sąd przykazuie Pozwanemu aby tę ławę z tamtąd wziął aby więcey tam niebyła dla... że przez tę ławę naywiększą ma szkodę Aktor.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sancti Francisci Confessoris Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Sławetnym Macieiem Latoszowiczem Aktorem a Pozwanym Uczciwym Antonim Troyczakiem oto ratione sześciu złotych które sobie pretenduie Aktor mówiąc że dał słoniny nieboszczykowi oycu Pozwanego za złotych trzy item zostało się u tegoż nieboszczyka od dwunastu złotych dwa czego pozwany przyznaie iako za słoninę zło: trzy y po zło: dwa iednakże się Pozwany wymawia że tego niewiem że jeżeli nieboszczyk nieoddał. Sąd między stronami sprawy wyrozumiawszy nakazuie Pozwanemu ażeby bez obrazy Pana Boga oddał Aktorowi złotych cztery w Niedzielę przyszłą a złotych dwa Sąd odcina od którego to in... tego że choć się do Juramentu zabierał a sąd mu Juramentu nienaznacza tylko żeby bez Juramentu były mu złotych cztery oddane.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Tomaszem Młynarczykiem Aktorem a Pozwanym Uczciwym Antonim Troyczakiem oto ratione półkorca owsa y kosztów prawnych które Urząd przyznał będący na wizyi w owsie szkody którey narobiły konie pozwanego a że zaś pozwany zasłania się na świadectwo że iakoby Aktor pozwanego konie niezaiął w owsie ale w tatarce. Więc Sąd daie dyllacyi do Piątku przyszłego aby pozwany świadectwo stawił na termin wyżey wyrażony także y sam pozwany ażeby bez pozwu y świadków był stanąć."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "25",
        "pagina": "pag. 10v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Antoni Troyczak (Uczciwy, instancyonujący); Maryanna Jabłońska (1mus Testis); Tomasz Młynarczyk (obwiniony); "
            "Krzysztof Godowski (Imć Pan, Gubernator Wsi Popkowic, instancyonujący / aktor); Maryanna Piorunkówna (służebna Stanisława Wójcika, 1mus Testis); Stanisław Wójcik (przedmieszczanin kraśnicki, pozwany); Izydor (poganiacz Stanisława Wójcika, wzm.); Pocztowi dwaj z Popkowic (wzm.)"
        ),
        "kategoria": "Inkwizycja Antoniego Troyczaka vs Młynarczyk / Inkwizycja i sprawa gubernatora Popkowic K. Godowskiego vs Stanisław Wójcik o skradzione żyto",
        "opis_sprawy": (
            "1) Inkwizycja z instancji Uczciwego Antoniego Troyczaka (`Feria Sexta post Festum S. Francisci 1745`): 1mus Testis Maryanna Jabłońska zeznała, że Tomasz Młynarczyk zajął parę koni Troyczaka nie z owsa, ale z tatarki, a drugą parę wygnał przez chrust na wygon. "
            "2) Inkwizycja i początek dekretu z instancji Imć Pana Krzysztofa Godowskiego Gubernatora wsi Popkowic (`Die Sabbathi post Festum S. Hedvigis 1745`): służebna Stanisława Wójcika Maryanna Piorunkówna zeznała, że podczas żniw przybiegli dwaj pocztowi popkowiccy z żytem, a poganiacz Izydor zeznał, że przywieźli je nocą wozem do stodoły Wójcika. Sąd ukarał Stanisława Wójcika za przyjmowanie cudzego zboża poddanego z Popkowic."
        ),
        "kwoty_i_podatki": "Skop żyta (z Popkowic, w stodole S. Wójcika)",
        "transkrypcja": (
            "10v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sancti Francisci Proxima Anno Dni 1745\n"
            "Na Instancyą Uczciwego Antoniego Troyczaka wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Maryanna Jabłońska zeznała tacto pectore że widziała że Tomasz Młynarczyk zaiął koni parę Antoniego Troyczaka nie w owsie ale w tatarce w kuczkach stojący a drugą parę z teyże tatarki wygnał ani przez chrust na wygon a te konie były... innym...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Die Sabbathi post Festum Sanctae Hedvigis Proxima Anno Domini 1745\n"
            "Na Instancyą Imć Pana Krzysztofa Godowskiego Gubernatora Wsi Popkowic wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "Maryanna Piorunkówna Służebna Stanisława Wuycika Przedmieszczanina kraśnickiego takowe słowa zeznała że mnie rano Gospodarz wyprawił w pole z żniwami na wozie drabiniastym z wołmi tam w polu ułożyłam żyto w tym przybiegli dwóch pocztowych przed wieczorem ia zem zaprzęgła była woły do wozu y brony położyłam na wóz, ciż pocztowi chcieli mi wziąć woły iam im dać niechciała mówiąc do nich że przedam na to woły radzi... rzekli że my ich napasiemy po tym z wozu brony zrucili y poiechali... a z tymi dwoma pocztami Pana Pańskiego a drugiego... Izydor poganiacz tegoż Stanisława Wuycika zeznał... pocztowi przywieźli na wozie nocnym sposobem powiedział że iest ułożone w stodole Gospodarskiey.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Imć Panem Krzysztofem Godowskim Gubernatorem Wsi Popkowic obstawaiącym przy poddanych z pod Juryzdykcyi swoiey zwierzchności któremu to poddanemu w wsi pocztowi żyto skop dwoie żyta zawieźli do stodoły Stanisława Wuycika iako się z Inkwizycyi pokazało y do tych czas to żyto iest w teyże stodole. Sąd tedy na rekwizycyą pomienionego Imć Pana Godowskiego ponieważ się pokazało na Stanisława Wuycika że pocztowi na iego wozie y iego bydłem po to żyto ieździli y do swoiey stodoły przyiął czego był niepowinien czynić złodzieyskiego zboża nieprzyimować y o tym zbożu nikomu niedonosił..."
        ),
        "link_swa": LINK_SWA,
    },
]

out_path = "/home/ubuntu/workspace/Gen/main_data_j32_part1.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(records_part1, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(records_part1)} rekordów (skany 1-{len(records_part1)}).")
