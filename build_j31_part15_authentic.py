#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 15 Jednostki 31 (skany 351-375 z 497, pag. 171-183, lata 1743-1744, wzm. 1717, 1732, 1741, 1742).
Łączy rekordy Partii 1-14 (#1-#350) z nowymi rekordami (#351-#375) do main_data_j31_part15.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part14.json", "r", encoding="utf-8") as f:
    part14 = json.load(f)

records_part15 = [
    {
        "nr_skanu": "351",
        "pagina": "pag. 171",
        "data_rok": "1743 (wzm. 1732)",
        "osoby_i_podmioty": (
            "Maciej Łapka (Uczciwy, wskazujący szkodę); Jan Orawczyk [Wawrzyk?] (Uczciwy, obwiniony); "
            "Wojciech Zakowski (Uczciwy, protestant); Stanisław Kilianek (Uczciwy, pozwany); "
            "Marcin Ćwiek (zeznający); Zofia Ćwiekowa (małżonka Marcina, zeznająca); "
            "Bartłomiej Rzadkowski (Uczciwy, wierzyciel); Maryanna Rzadkowska (małżonka Bartłomieja)"
        ),
        "kategoria": "Wizja pniaków / Protestacja o zadanie kradzieży soli / Obligacja na niwce Ćwiekowskiej (wzm. 1732)",
        "opis_sprawy": (
            "1) Dokończenie wizji pniaków z pszczołami: Uczciwy Maciej Łapka wskazał na Jana Orawczyka [Wawrzyka?], który w niedzielę w południe powyżynał te pniaki. "
            "2) Feria Secunda post Dominicam Palmarum [8 IV] 1743: Protestacja Uczciwego Wojciecha Zakowskiego przeciw Uczciwemu Stanisławowi Kiliankowi o zadanie kradzieży soli na gospodzie („żeś ty złodziej żeś sól ukradł”). "
            "3) Feria Secunda post Dominicam Misericordiae [29 IV] 1743: Skrypt Marcina i Zofii Ćwieków małżonków o zaciągnięciu w 1732 r. (Feria Tertia ante Dominicam Rogationum) 40 zł i obecnie 20 zł (razem 60 zł) od Uczciwego Bartłomieja Rzadkowskiego i Maryanny małżonki na niwkę Ćwiekowską (z obowiązkiem płacenia czynszu dworskiego i podatków miejskich; podpisy krzyżami: Marcin Ćwika +, Zofia Ćwikowa +)."
        ),
        "kwoty_i_podatki": "60 zł (40 zł z 1732 r. + 20 zł obecne na niwkę Ćwiekowską)",
        "transkrypcja": (
            "171\n"
            "rem daie winę Uczciwy Maciey Łapka Uczciwemu Janowi Orawczykowi który przyszedł w południe w dzień niedzielny y te pniaki powyżynał.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Dominicam Palmarum proxima Anno Dni 1743.\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Woyciech Zakowski solennie się z wielkim żalem protestował przeciw Uczciwemu Stanisławowi Kiliankowi który protestantowi zadał bez dania okazyi na gospodzie przy ludziach żeś ty złodziey żeś sól ukradł na co protestant ma świadectwo którego protestant dosyłał członkiem przy którym posłaniu powiedział że com mu zadał to mu dokażę.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Dominicam Misericordiae pta Anno Dni 1743.\n"
            "My niżey na podpisie wyrażeni Marcin y Zofia Ćwiekowie małżonkowie zeznaiemy skryptem naszym iżesmy zaciągnęli w roku przeszłym 1732 sub Actu Feria Tertia ante Dominicam Rogationum u Uczciwego Bartłomieia Rzadkowskiego y Maryanny małżonki iego złotych czterdzieści, item teraz od tychże pomienionych Rzadkowskich małżonków zaciągamy złotych dwadzieścia co uczyni summy wziętey summy do rąk naszych y rzetelnie odliczonych pieniędzy złotych sześćdziesiąt w którey summie iakośmy byli puścili niwkę naszą tymże pomienionym Rzadkowskim małżonkom nazwaną Ćwiekowską, którey niwki mocni będą zażywać iako swoiey własney do tąd póki ich summa wyżey wyrażona oddana nie będzie bez żadney przeszkody naszey. Oraz my Ćwiekowie małżonkowie iakośmy się obligowali tak y teraz powtórnie obliguiemy się że powinni będziemy płacić z teyże niwki czynsz dworski tak y podatki mieyskie y wszelkie powinności odbywać. Na co iako pisać nieumieiętni swą ręką własną kładziemy znaki krzyża świętego: Marcin Ćwika +, Zofia Ćwikowa +."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "352",
        "pagina": "pag. 171v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Michał Pefsoniak (Uczciwy, manifestant); Adam Pefsoniak (Sławetny, brat rodzony, pozwany); "
            "Mosiek (Żyd rzeźnik, odbiorca fantów); "
            "Antoni Szulciński (Uczciwy, protestant); Maciej Latoszowicz (Uczciwy, pozwany); "
            "Blumberg (Wielmożny JMć Pan, Marszałek Zamku Zamoyskiego); Kamiński (JMć Pan, Administrator Klucza Kraśnickiego); "
            "Jakub Gorayski (Niewierny, rzeźnik, dłużnik)"
        ),
        "kategoria": "Manifestacja brata przeciw bratu o grabież / Protestacja / Taksa chałupy Jakuba Gorayskiego",
        "opis_sprawy": (
            "1) Feria Tertia post Dominicam Misericordiae [30 IV] 1743: Manifestacja Uczciwego Michała Pefsoniaka przeciw bratu rodzonemu Sławetnemu Adamowi Pefsoniakowi o bezprawne grabienie i oddawanie fantów Żydowi rzeźnikowi Mośkowi bez prawa i zgody cechu. "
            "2) Protestacja Uczciwego Antoniego Szulcińskiego przeciw Uczciwemu Maciejowi Latoszowiczowi o przełożenie gorszego zboża w stodole i zmłócenie lepszego. "
            "3) Feria Quinta post Festum Sancti Stanislai Episcopi [9 V] 1743: Skarga administratora klucza kraśnickiego JM Pana Kamińskiego przed Wielmożnym JM Panem Blumbergiem Marszałkiem Zamku Zamoyskiego na elekcyi żydowskiej na Niewiernego Jakuba Gorayskiego rzeźnika zadłużonego u różnych panów i przedmieszczan, po którym została tylko mała chałupka wdowy — początek taksy chałupy."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "171v\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia post Dominicam Misericordiae pta Anno Dni 1743.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Michał Pefsoniak z wielkim żalem manifestował się przeciw Sławetnemu Adamowi bratu swemu rodzonemu który zapomniawszy boiaźni Bożey y miłości braterskiey wrodzoney niewinnie do ciężkiey ruiny y publici przywodzą w tym że manifestanta prawie do ostatniey nędzy kazał pograbić y te fanty Żydowi Rzeźnikowi Mośkowi kazał pooddawać któremu manifestant y grosza iednego niewinien iako sam ten Rzeźnik Mosiek przyznał w Urzędzie Wóytowskim że mi manifestant nic niewinien... bez żadnego prawa ani w sądzie ani w cechu pozwolił sobie manifestanta grabić y kazał grabieże nosić do Rzeźnika...\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Antoni Szulciński z wielkim żalem protestował się przeciw Uczciwemu Maciejowi Latoszowiczowi iż on protestantowe zboże które miał w stodole u niego złożone poprzekładał co swoie podlejsze na zboże protestantowe a co lepsze to kazał omłócić na co protestant ma świadectwo...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta post Festum Sancti Stanislai Episcopi proxima Anno Dni 1743.\n"
            "Będąc w Mieście Kraśniku Wielmożny JMć Pan Blumberg Marszałek Zamku Zamoyskiego na Elekcyi Żydowskiey do którego zaszła skarga wniesiona przez JMci Pana Kamińskiego Administratora Klucza Kraśnickiego na Niewiernego Jakuba Gorayskiego Rzeźnika który winien różnym ichmciom kredytorom tudzież y przedmieszczanom, a na tak wielkie długi nic więcey niezostało tylko chałupka wdowy y to bardzo mała. Więc tę chałupkę Wielmożny JMć Pan..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "353",
        "pagina": "pag. 172",
        "data_rok": "1743 (wzm. 1742)",
        "osoby_i_podmioty": (
            "Blumberg (Wielmożny JMć Pan, Marszałek Zamku Zamoyskiego); Kamiński (JMć Pan, Administrator); "
            "Szymon Szankiewicz (Sławetny, Wójt Kraśnicki); Franciszek Dościdło (Sławetny, Rezydent); "
            "Mikołaj Okoń (Sławetny, Ławnik); Jan Morel (Sławetny, Ławnik); Franciszek Potokowicz (Sławetny, Ławnik); "
            "Szymon Marszałek (Sławetny, Deputat Trybunału Zamoyskiego); Michał Szysko (Uczciwy, Magister ciesielski); "
            "Jakub Gorayski (Niewierny, dłużnik); Woronicz (WJMć Pan, wierzyciel); Poddany WJM Pana Woronicza; "
            "Maran (wierzyciel); Polak z Stróży (wierzyciel); Chłopi z Popkowic (wierzyciele); Chłopi z Polichny (wierzyciele); "
            "WJMć Xiądz Proboszcz Kraśnicki (wierzyciel); Pan Wójt (wierzyciel); "
            "Bartłomiej Zdyb (Uczciwy, brat rodzony, kwitujący); Marcin Zdyb (Uczciwy, brat rodzony, kwitujący); "
            "Antoni Tokarczyk (Uczciwy, kwitowany); Zofia Tokarczykowa (małżonka Antoniego, kwitowana)"
        ),
        "kategoria": "Taksa i podział masy upadłościowej Jakuba Gorayskiego / Kwitacja Zdybów z kompromisu 1742 r.",
        "opis_sprawy": (
            "1) Dokończenie taksy chałupy Niewiernego Jakuba Gorayskiego dokonanej przez administratora Kamińskiego, wójta Szymona Szankiewicza, rezydenta Franciszka Dościdła, ławników Mikołaja Okonia, Jana Morela, Franciszka Potokowicza, deputata Szymona Marszałka oraz magistra ciesielskiego Michała Szyskę na sumę 150 zł i jej podział między wierzycieli (poddany Woronicza 42 zł 3 gr za woły i sól, Maran 12 zł, Polak ze Stróży 22 zł, chłopi z Popkowic 40 zł, chłopi z Polichny 40 zł, ks. Proboszcz Kraśnicki 2 zł 6 gr, pan Wójt 2 zł 13 gr). "
            "2) Feria Secunda post Dominicam Cantate [20 V] 1743: Kwitacja braci rodzonych Bartłomieja i Marcina Zdybów dla Uczciwych Antoniego i Zofii Tokarczyków z odebrania 12 zł z ćwierci Zdybiowskiej na Górach według kompromisu z 1742 r. (podpisy krzyżami)."
        ),
        "kwoty_i_podatki": "150 zł (taksa chałupy); 42 zł 3 gr + 12 zł + 22 zł + 40 zł + 40 zł + 2 zł 6 gr + 2 zł 13 gr; 12 zł (ćwierć Zdybiowska)",
        "transkrypcja": (
            "172\n"
            "Marszałek podał do dyspozycyi JM Pana Kamińskiego ażeby była otaxowana, do którey chałupki z tą swoją osobą poszedłszy JM Pan Kamiński z Sławetnemi mężami urzędnemi iako to z Szymonem Szankiewiczem Wóytem Kraśnickim, Franciszkiem Dościdłem Rezydentem na ten czas, Mikołaiem Okoniem, Janem Morelem, Franciszkiem Potokowiczem Ławnikami, Szymonem Marszałkiem Deputatem Naywyższych Sądów Trybunału Zamoyskiego przybrawszy do siebie Uczciwego Michała Szyszkę Magistra Ciesielskiego, którą chałupkę ciż wyżey pomienieni mężowie otaxowali złotych sto pięćdziesiąt. Według dyspozycyi WJM Pana Marszałka y Sądu u stanie rozkazat ażeby tym kredytorom niżey wyrażonym popłacono było: Za krowę którą wziął u poddanego WJM Pana Woronicza złotych dwadzieścia ośm, do wołów dopłacenia zł 3 gr 15, za owsa korcy siedm co woły ziedli przez niedziel 10 a korzec po zł 4 złotych 28, item za siano zł 5, za soli gdańs... tynfów sześć zł 9 y gr 18, facit zł 42 y gr 3. Item Maranowi kozie za wołów parę złotych 12. Item Polakowi z Stróży złotych 22. Item Chłopom z Popkowic zł 40. Chłopom z Polichny złotych 40. WJMci Xiędzu Proboszczowi Kraśnickiemu pożyczanych pieniędzy zł 2 gr 6. Panu Wóytowi zł 2 y gr 13.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Dominicam Cantate proxima Anno Dni 1743.\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwi Bartłomiey y Marcin Zdybowie bracia rodzeni zdrowi będąc na ciele y umyśle nie przymuszeni... zeznali y wyrazliwemi słowy wyznali iż się stało zadość od Uczciwych Antoniego y Zofii małżonków Tokarczyków według kompromisu sub Actu Feria Quarta post Dominicam Cantate in Anno 1742 którzy odebrali złotych dwanaście o to z ćwierci Zdybiowskiey na Górach Przedmieściu leżącey... kładą znaki krzyża: Bartłomiey Zdyb +, Marcin Zdyb +."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "354",
        "pagina": "pag. 172v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Szachna Bakałarz (Niewierny, zięć Chemijowy, obywatel kraśnicki, aktor); Adam Pefsoniak (Sławetny, pozwany); "
            "Mosiek Chaimowicz (Niewierny, rzeźnik, aktor)"
        ),
        "kategoria": "Dekrety długowe przeciw Adamowi Pefsoniakowi",
        "opis_sprawy": (
            "1) Feria Sexta ante Dominicam Rogationum [24 V] 1743: Dekret Niewiernego Szachny Bakałarza zięcia Chemijowego obywatela kraśnickiego przeciw Sławetnemu Adamowi Pefsoniakowi o dług 79 zł 23 gr (odliczone 33 zł 19 gr i 31 zł = 64 zł 19 gr; reszta 15 zł 4 gr + sporne 31 zł): nakaz spłaty 7 zł 17 gr za 2 niedziele i 7 zł 17 gr po św. Kilianie po jarmarku kraśnickim oraz przysięgi w bożnicy na rodał na sporne 31 zł po Wniebowzięciu NMP. "
            "2) Początek dekretu Niewiernego Mośka Chaimowicza rzeźnika przeciw Adamowi Pefsoniakowi o 32 zł 9 gr (pozostaje 22 zł 20 gr po oddaniu 9 zł 20 gr)."
        ),
        "kwoty_i_podatki": "79 zł 23 gr (dług Szachny, zasądzone 15 zł 4 gr w 2 ratach + przysięga na 31 zł); 32 zł 9 gr (dług Mośka)",
        "transkrypcja": (
            "172v\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Dominicam Rogationum pta Anno Dni 1743.\n"
            "W sprawie y Akcyi między Niewiernym Szachną Bakałarzem zięciem Chemijowym Obywatelem Kraśnickim Aktorem a Pozwanym Sławetnym Adamem Pefsoniakiem oto ratione długu różnemi czasy nabranego tak pieniędzmi gotowemi iako y towarem którego długu aktor pokazał złotych siedmdziesiąt dziewięć y gr dwadzieścia trzy... wydał pozwany aktorowi... złotych trzydzieści trzy y groszy dziewiętnaście... złotych trzydzieści y ieden złotych... co uczyni złotych sześćdziesiąt cztery y groszy dziewiętnaście, zostało długu złotych piętnaście y groszy cztery. Tych zaś złotych 31 aktor nie przyznaie... Sąd nakazuie pozwanemu aby od aktu dzisieyszego oddał aktorowi za niedziel dwie złotych siedm y groszy siedmnaście, drugie zaś złotych siedm y groszy siedmnaście aby oddał nazaiutrz po Świętym Kilianie po iarmarku kraśnickim. O złotych zaś trzydzieści y ieden sprzecznych ma aktor w bożnicy na rodale przysiądz w dzień po święcie NMP Wniebowzięcia...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Mośkiem Chaimowiczem Rzeźnikiem Aktorem a Pozwanym Sławetnym Adamem Pefsoniakiem oto ratione złotych trzydziestu dwóch y groszy dziewięciu... oddał pozwany aktorowi złotych dziewięć y groszy dwadzieścia zostaie winien zł 22 y gr 20..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "355",
        "pagina": "pag. 173",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Mosiek Chaimowicz (Niewierny, rzeźnik, aktor); Adam Pefsoniak (Sławetny, pozwany); "
            "Wulf Ickowicz (Niewierny, aktor); "
            "Berek Markowicz (obywatel kraśnicki, wierzyciel); "
            "Wulf Moskowicz (Niewierny, aktor); Maciej Frug (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekrety długowe przeciw Adamowi Pefsoniakowi i Maciejowi Frugowi",
        "opis_sprawy": (
            "1) Dokończenie dekretu Mośka Chaimowicza przeciw Adamowi Pefsoniakowi: 13 zł po Wniebowstąpieniu Pańskim i 4 zł 25 gr z połowy spornych 9 zł 20 gr (razem 17 zł 25 gr). "
            "2) Dekret Niewiernego Wulfa Ickowicza przeciw Adamowi Pefsoniakowi o 20 zł 23,5 gr ze skryptu: 14 zł za dwie rzeki w poniedziałek, a 8 zł 23,5 gr za ćwierć owsa po św. Janie. "
            "3) Obligacja Adama Pefsoniaka dla Berka Markowicza na 8 zł 15 gr pod rygorem więzienia i grabieży po św. Franciszku (podpis krzyżem: Adam Pefsoniak +). "
            "4) Początek dekretu Niewiernego Wulfa Moskowicza przeciw Uczciwemu Maciejowi Frugowi o słód jęczmienny wyroszczony (na 12 sztuk piwa)."
        ),
        "kwoty_i_podatki": "17 zł 25 gr (Mośkowi); 20 zł 23,5 gr (Wulfowi Ickowiczowi); 8 zł 15 gr (Berkowi Markowiczowi)",
        "transkrypcja": (
            "173\n"
            "...Sąd nakazuie pozwanemu aby złotych 13 po Wniebowstąpieniu Pańskim nazaiutrz oddał aktorowi, o sprzeczne zaś złotych 9 y groszy 20... nakazuie... ma oddać pozwany aktorowi zł 4 y gr 25 co uczyni do oddania złotych 17 gr 25...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Wulfem Ickowiczem Aktorem a Pozwanym Sławetnym Adamem Pefsoniakiem oto ratione złotych 20 y gr 23 y pół 2... Sąd nakazuie aby pozwany aktorowi oddał w poniedziałek przyszły zł 14... od tych zaś złotych 14 za dwie rzeki aby oddał... pantoflów y ćwierć owsa złotych ośm y 23 y pół 2 nazaiutrz po Świętym Janie w roku teraźnieyszym.\n"
            "Sub eodem Actu\n"
            "Będąc przypozwanym Sławetny Adam Pefsoniak od Berka Markowicza obywatela kraśnickiego do Sądu Wóytowskiego... o złotych ośm y groszy piętnaście od pomienionego Adama Pefsoniaka przyznanych które deklarował... oddać pod wolnym zagrabieniem y więzieniem in quantum by nie oddał... po Świętym Franciszku... położył znak krzyża świętego: Adam Pefsoniak +.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Wulfem Moskowiczem Aktorem a Pozwanym Uczciwym Macieiem Frugą oto ratione ięczmiennego słodu który bardzo wyroszczony był według powieści aktora iż miał... w piwie... Sąd tedy nakazuie ażeby pozwany..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "356",
        "pagina": "pag. 173v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Wulf Moskowicz (aktor); Maciej Frug (pozwany); "
            "Nawtole [Naftal] Leyzorowicz (Niewierny, aktor); Adam Pefsoniak (Sławetny, pozwany); "
            "Herszek Rzeźnik (Niewierny, aktor); Antoni Dudkowicz (Uczciwy, pozwany); "
            "Jakub Gorayski (Niewierny, dłużnik); Blumberg (WJMć Pan, Marszałek Zamku Zamoyskiego); "
            "Kamiński (JMć Pan, Administrator Klucza Kraśnickiego); Leyba Markowicz (Niewierny, nabywca); Brandla Nachymowiczówna (Niewierna, nabywczyni)"
        ),
        "kategoria": "Dekrety długowe / Intromisja do chałupy Jakuba Gorayskiego",
        "opis_sprawy": (
            "1) Dokończenie dekretu Wulfa Moskowicza przeciw Maciejowi Frugowi (1 korzec słodu w niedzielę, drugi korzec na św. Franciszek). "
            "2) Dekret Niewiernego Nawtolego Leyzorowicza przeciw Adamowi Pefsoniakowi o 11 zł 11 gr i 5 par trzewików (4 zł 16 gr za 2 niedziele i 6 zł 15 gr po Narodzeniu NMP). "
            "3) Dekret Niewiernego Herszka Rzeźnika przeciw Uczciwemu Antoniemu Dudkowiczowi o 9 zł za skórę (4 zł 15 gr po św. Janie Chrzcicielu i 4 zł 15 gr po jarmarku kraśnickim na Wniebowzięcie NMP). "
            "4) Feria Quarta ante Festum Ascensionis in Caelum Christi [22 V] 1743: Intromisja do chałupy Niewiernego Jakuba Gorayskiego (otaksowanej na 150 zł z dyspozycji marszałka Blumberga przy administratorze Kamińskim) na rzecz Niewiernego Leyby Markowicza i Brandli Nachymowiczówny (75 zł przy intromisyi, 75 zł drugim razem = 150 zł)."
        ),
        "kwoty_i_podatki": "11 zł 11 gr + 5 par trzewików; 9 zł (4 zł 15 gr + 4 zł 15 gr); 150 zł (chałupa Gorayskiego: 75 zł + 75 zł)",
        "transkrypcja": (
            "173v\n"
            "dał aktorowi słodu w niedzielę korzec ieden a znowego drugi korzec na Święty Franciszek bez żadney dylacyi dalszey.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Nawtolim Leyzorowiczem Aktorem a Pozwanym Sławetnym Adamem Pefsoniakiem oto ratione przyznanego długu złotych 11 y gr 11 y trzewików par pięciu... Sąd nakazuie ażeby od aktu dzisieyszego pozwany oddał aktorowi za niedziel cztery złotych pięć y groszy 16 y trzewików par pięć, złotych zaś sześć y groszy piętnaście ażeby pozwany oddał po Święcie Narodzenia NMP nazaiutrz pod surową exekucyą y więzieniem...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Herszkiem Rzeźnikiem Aktorem a Pozwanym Uczciwym Antonim Dudkowiczem oto ratione przyznanych złotych 9 za skórę. Sąd nakazuie ażeby nazaiutrz oddał po Świętym Janie Chrzcicielu pozwany aktorowi zł 4 y gr 15, drugie zł 4 y gr 15 ażeby oddał po iarmarku kraśnickim na Wniebowzięcie NMP bez żadnego prawa y koszta prawne.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Ascensionis in Caelum Christi Domini pta Anno Dni 1743.\n"
            "Intromissya do chałupy Niewiernego Jakuba Gorayskiego która iest otaxowana z dyspozycyi WJMci Pana Blumberga Marszałka Zamku Zamoyskiego za złotych sto pięćdziesiąt. Taż sama chałupa przy bytności JMci Pana Kamińskiego Administratora Klucza Kraśnickiego przez Urzędną Intromissyą iest oddana Niewiernemu Leybie Markowiczowi y Brandli Nachymowiczównie y ich sukcesorom wiecznemi czasy, którą wyliczył pomieniony Leyba przy intromissyi zł siedmdziesiąt pięć dla kredytorów których winien pomieniony Gorayski, tenże pomieniony Leyba Markowicz oddał drugim razem złotych siedmdziesiąt pięć co uczyni złotych sto pięćdziesiąt."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "357",
        "pagina": "pag. 174",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Szymon Eliaszowicz (Starozakonny, obywatel kraśnicki, instancja); Stanisław Kilianek (Uczciwy, taksator); Maciej Latoszowicz (Uczciwy, taksator); "
            "Mosiek Chaimowicz (Niewierny, manifestant); Adam Pefsoniak (Sławetny, pozwany); "
            "Pawłowa Wiatrkowa (Uczciwa, wdowa, aktorka); Paweł Wiatrek (nieboszczyk, mąż); Troje dziatek Wiatrkowych; "
            "Jan Wiatrek (Uczciwy, pasierb aktorki, pozwany)"
        ),
        "kategoria": "Taksa krów / Manifestacja o zbiegnięcie z więzienia / Spór pasierba z macochą o chlew",
        "opis_sprawy": (
            "1) Feria Sexta post Festum Ascensionis [24 V] 1743: Taksa dwóch krów na instancję Starozakonnego Szymona Eliaszowicza za dług winiarski (płowa za 42 zł, czarna za 28 zł; taksatorowie Stanisław Kilianek i Maciej Latoszowicz). "
            "2) Manifestacja Niewiernego Mośka Chaimowicza przeciw Sławetnemu Adamowi Pefsoniakowi o nieoddanie 12 zł 25 gr po Wniebowstąpieniu i samowolne wyjście z więzienia bez wiadomości wójtowskiej. "
            "3) Feria Sexta ante Pentecosten [31 V] 1743: Początek dekretu w sprawie Uczciwej Pawłowej Wiatrkowej wdowy przeciw pasierbowi Uczciwemu Janowi Wiatrkowi o chlew z testamentu nieboszczyka Pawła Wiatrka (wdowa została z trojgiem dziatek)."
        ),
        "kwoty_i_podatki": "42 zł + 28 zł (taksa 2 krów); 12 zł 25 gr (dług Pefsoniaka)",
        "transkrypcja": (
            "174\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Ascensionis in Caelum Christi Domini proxima Anno Dni 1743.\n"
            "Taxa krów dwóch które są otaxowane na instancyą Starozakonnego Szymona Eliaszowicza Obywatela Kraśnickiego ażeby wzięt za dług winiarski. Swemu naprzód płowa krowa iest otaxowana złotych czterdzieści dwie, druga czarna krowa iest otaxowana złotych dwadzieścia ośm, na którey taksie byli Urząd Wóytowski y Uczciwi Stanisław Kilianek y Maciey Latoszowicz.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem Wóytowskim y Ławnikami przysięgłemi kraśnickiemi osobiście stanąwszy Niewierny Mosiek Chaimowicz solennie się manifestował przeciw Sławetnemu Adamowi Pefsoniakowi iż on według terminu naznaczonego iako dekretem onemuż nakazano było aby oddał po Święcie Wniebowstąpienia Pańskiego temuż pomienionemu manifestantowi zł 12 y gr 25 któremu dekretowi zadość nie czyniąc... bez wiadomości wóytowskiey z więzienia poszedł...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Pentecosten pta Anno Dni 1743.\n"
            "W sprawie y Akcyi między Uczciwą Pawłową Wiatrkową Wdową Aktorką a Pozwanym Uczciwym Janem Wiatrkiem pasierbem aktórczynym oto ratione chlewa który aktorce iest testamentem legowany od męża iey nieboszczyka. Sąd między stronami sprawy wyrozumiawszy y testament przeczytawszy uważaiąc Sąd na sieroctwo aktorki że owdowiała została z troygiem dziatek z nieboszczykiem Pawłem Wiatrkiem spłodzonemi. Więc Sąd teraz testament approbuie nieboszczykowski we wszystkich punktach ażeby pozwany nie derogował tego chlewa aktorce a macosze..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "358",
        "pagina": "pag. 174v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Pawłowa Wiatrkowa (wdowa, aktorka); Jan Wiatrek (pasierb, pozwany); Paweł Wiatrek (nieboszczyk); "
            "Klara Łapina (Uczciwa, z przedmieścia Piasek, obdukcja); Maciej Łapka (Uczciwy, mąż? / obwiniony); "
            "Mąż Klary Łapiny (w drodze do Radomia); "
            "Wawrzyńcowa Josiowa (świadek); Kazimierzowa Tokarczykowa (świadek)"
        ),
        "kategoria": "Dokończenie dekretu Wiatrków / Obdukcja i inkwizycja Klary Łapiny",
        "opis_sprawy": (
            "1) Dokończenie dekretu Pawłowej Wiatrkowej przeciw pasierbowi Janowi Wiatrkowi (nakaz zwrotu woza i gnoju, 1 grzywna dla Kaplicy Różańcowej i 1 grzywna sądowi za nieposłuszeństwo oraz więzienie). "
            "2) Feria Tertia post Festum Sanctissimae Trinitatis [11 VI] 1743: Obdukcja Uczciwej Klary Łapiny z przedmieścia Piasek pobitej ciężko na skroni, rękach, plecach i w głowę przez Uczciwego Macieja Łapkę w nieobecności jej męża (który pojechał z rotą do Radomia), w obecności Wawrzyńcowej Josiowej i Kazimierzowej Tokarczykowej. "
            "3) Feria Sexta post Festum Corporis Christi [14 VI] 1743: Początek inkwizycji na instancję Klary Łapiny."
        ),
        "kwoty_i_podatki": "1 grzywna (Kaplica Różańcowa) + 1 grzywna (sądowi)",
        "transkrypcja": (
            "174v\n"
            "swey rodzonoy ponieważ ma sobie chałupkę z tego chlewa postawić co się zaś tycze nawozu któren przy chałupie został y płotów którego nawozu ani płotów nie ma brać aktorka tylko chlew aby rozebrawszy zabrała... Więc nakazuie Sąd aktorka wóz pozwanemu oddała... za nieposłuszeństwo ma dać do Kaplice Różańcowey Nayświętszey Matki grzywnę iednę y sądowi grzywnę iednę y więzienia aby siedział...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia post Festum Sanctissimae Trinitatis pta Anno Dni 1743.\n"
            "Obductio Uczciwey Klary Łapiny z Przedmieścia Piasku która na głowę pokazała razy: na skroni prawey razów dwa sinich... na rękach razów sinich y krwią zaszłych pięć, na plecach razów... sinich długich pięć, na drodze prawey na mięśniu y na tyle razów kilka sinich y krwią zaszłych... na głowę utyskuie że nie może bardzo ruszyć od włóczenia za włosy któremu pobiciu daie winę Uczciwemu Maciejowi Łapce które pobicie widzieli tak wiele ludzi płci białogłowskiey iako to Wawrzyńcowa Josiowa, Kazimierzowa Tokarczykowa y inne to pobicie stało się w niebytności męża obduktantki który za rotą z tym miastem do Radomia poiachał.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Corporis Christi proxima Anno Dni 1743.\n"
            "Na instancyą Uczciwey Klary Łapiny wysłuchana iest inkwizycya którey inkwizycyi iest tenor takowy:"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "359",
        "pagina": "pag. 175",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Kazimierzowa Tokarczykowa (Uczciwa, 1mus Testis); Klara Łapina (aktorka); Maćkowa Łapkowa (wzm.); "
            "Wawrzyńcowa Josiowa (2dus Testis); Maciej Łapka (Uczciwy, pozwany); "
            "Antoni Szulciński (Uczciwy, protestant); Michał Pefsoniak (Uczciwy, protestant); "
            "Wawrzyniec Pefsoniak (Uczciwy, pozwany); Adam Pefsoniak (wzm. brat Wawrzyńca)"
        ),
        "kategoria": "Inkwizycja i dekret Klary Łapiny vs Maciej Łapka / Protestacja Szulcińskiego i Pefsoniaka",
        "opis_sprawy": (
            "1) Dokończenie inkwizycji Klary Łapiny: 1mus Testis Uczciwa Kazimierzowa Tokarczykowa zeznała o szarpaniu za włosy między Klarą Łapiną a Maćkową Łapkową (rozdzieliła je Wawrzyńcowa Josiowa), po czym Maciej Łapka wybiegł za Klarą i bił ją na ogrodzie Josiowym; 2dus Testis Wawrzyńcowa Josiowa. "
            "2) Dekret Klary Łapiny przeciw Maciejowi Łapce: 1 grzywna aktorowi, koszta prawne, 1 grzywna sądowi, 2 dni więzienia, przeprosiny i vadium 6 grzywien + tydzień więzienia. "
            "3) Protestacja Uczciwych Antoniego Szulcińskiego i Michała Pefsoniaka przeciw Uczciwemu Wawrzyńcowi Pefsoniakowi o zniewagi na rynku („ty psie jsubracie ponawiasz sprawę z bratem moim Adamem”) i dwukrotne uderzenie w policzek Michała Pefsoniaka."
        ),
        "kwoty_i_podatki": "1 grzywna (aktorce) + 1 grzywna (sądowi) + vadium 6 grzywien",
        "transkrypcja": (
            "175\n"
            "1mus Testis Uczciwa Kazimierzowa Tokarczykowa zeznała że na tak wiele płacze słyszeliśmy hałas... my dobiegły przez płoty a ony się za łeb... rwały Klara Łapina na wierzchu a Maćkowa na spodzie... potym przyszła Wawrzyńcowa Josiowa oddarłszy ręce od włosów Maćkowey y potym ią zepchnęła z niey... a Maciej Łapka... zabiegłszy ią na ogrodzie ią bił Josiowym.\n"
            "2dus Testis toż samo zeznała Wawrzyńcowa Josiowa.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Klarą Łapiną Aktorką a Pozwanym Uczciwym Macieiem Łapką oto ratione pobicia aktorki... lubo się pokazało iż sama się dobrowolnie aktorka przyznała żem pierwiey pochwyciła Macieiową Łapinę... Sąd nakazuie ażeby pozwany dał aktorce grzywnę iednę y koszta prawne ażeby aktorce wrócił y sądowi grzywnę iednę ażeby dał, więzienia dwa dni aby siedział y żeby się przeprosili publice przy Sądzie. Na potym Sąd między stronami zakłada grzywien sześć któraby strona stronie okazyą dać miała które grzywny per medium parti et iudicio y więzienia tydzień siedzieć.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwi Antoni Szulciński y Michał Pefsoniak solennie się z wielkim żalem protestowali przeciw Uczciwemu Wawrzyńcowi Pefsoniakowi który zapomniawszy boiaźni Bożey y miłości bliźniego naprzód słowy nieuczciwemi znieważył publice na rynku Antoniego Szulcińskiego mówiąc ty psie jsubracie ponawiasz sprawę z bratem moim Adamem y gdyby się był za słup Szulciński nie umknął to mu chciał w policzek dać, tenże Szulcińskiemu Michał Pefsoniak upominaiąc się tego niewinnie pubikował potym na brata powstał y dał mu dwa razy policzek na co świadectwo maią."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "360",
        "pagina": "pag. 175v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Adam Pefsoniak (Sławetny, instancja / aktor); Michał Pefsoniak (Uczciwy, pozwany); "
            "Adamowa Pefsoniakowa (żona Adama); Michałowa Pefsoniakowa (żona Michała); "
            "Mikołaj Okoń (Sławetny, 1mus Testis); Borko (Żyd, wzm. o piwie); Jan Rodzonek (poszkodowany w kradzieży pszenicy); "
            "Stanisław Kidacz (Sławetny, 2dus Testis); Zubrzycka (Pani, 1mus Testis)"
        ),
        "kategoria": "Inkwizycje i dylacja w sporze braci Pefsoniaków (o kradzież pszenicy i trzy talerze)",
        "opis_sprawy": (
            "1) Feria Tertia ante Octavam Corporis Christi [18 VI] 1743: Inkwizycja na instancję Sławetnego Adama Pefsoniaka przeciw Michałowej Pefsoniakowej o zadanie kradzieży pszenicy Janowi Rodzonkowi (1mus Testis Sławetny Mikołaj Okoń słyszał to na piwie u Żyda Borka przy braci cechowej; 2dus Testis Sławetny Stanisław Kidacz słyszał o 10 snopkach pszenicy). "
            "2) Dylacja do piątku w sprawie Adama Pefsoniaka przeciw Michałowi Pefsoniakowi o zadanie kradzieży pszenicy, kapusty i jęczmienia. "
            "3) Feria Quarta ante Octavam Corporis Christi [19 VI] 1743: Początek inkwizycji na instancję Uczciwego Michała Pefsoniaka (1mus Testis Pani Zubrzycka o sprzedaży trzech talerzy Michałowej Pefsoniakowej i sprzeczce z Adamową Pefsoniakową o jeden talerz)."
        ),
        "kwoty_i_podatki": "10 snopów pszenicy; 3 talerze",
        "transkrypcja": (
            "175v\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia ante Octavam Corporis Christi pta Anno Dni 1743.\n"
            "Na instancyą Sławetnego Adama Pefsoniaka wysłuchana iest inkwizycya którey inkwizycyi tenor takowy:\n"
            "1mus Testis Sławetny Mikołay Okoń zeznał iż wstąpiwszy na piwo do Żyda Borka tam zastał Michała Pefsoniaka z iego żoną y słyszałem co mówiła małżonka Michała Pefsoniaka na Adamową Pefsoniakową iż pszenicę snopkami kradła Janowi Rodzonkowi y tego iey dokażę pod przysięgą które słowa słyszeli tak wiele ludzi z naszych cechowych braci.\n"
            "2dus Testis Sławetny Stanisław Kidacz zeznał że Michałowa Pefsoniakowa mówiła na Adamową Pefsoniakową iako ukradła pszenice Janowi Rodzonkowi snopków dziesięć.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Adamem Pefsoniakiem Aktorem a Pozwanym Uczciwym Michałem Pefsoniakiem oto ratione zadania złodzieystwa aktorowey małżonce że pszenicę kradła... o zadanie kradzieży kapusty y ięczmienia w którey sprawie daie Sąd dyllacyą do piątku blisko przyszłego...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Octavam Corporis Christi pta Anno Dni 1743.\n"
            "Na instancyą Uczciwego Michała Pefsoniaka wysłuchana iest inkwizycya którey inkwizycyi iest tenor takowy:\n"
            "1mus Testis P. Zubrzycka zeznała żem ia przedała trzy talerze Michałowey Pefsoniakowey z między tych talerzy do iednego przyznała się Adamowa Pefsoniakowa o który się sprzeczały aż mnie Michałowa Pefsoniakowa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "361",
        "pagina": "pag. 176",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Jan Fissier (Uczciwy, 1mus Testis); Herszek Oszyiowicz (Niewierny, obwiniony o obłąkanie); "
            "Kazimierz Pilaszkiewicz (Uczciwy, 2dus Testis)"
        ),
        "kategoria": "Inkwizycja w sprawie obłąkania Herszka Oszyiowicza (#1–#2 świadkowie katoliccy)",
        "opis_sprawy": (
            "Zeznania świadków katolickich na 6 punktów w sprawie choroby psychicznej Herszka Oszyiowicza (czy namawiany, czy dawno szalony, czy chciał się topić, czy wpadł w sklep/piwnicę, czy podarł księgi/łamał ławki w szkole, czy w domu czynił ekscesy): "
            "1mus Testis Uczciwy Jan Fissier (od ćwierć roku widział, jak w dzień sobotni przy dzieciach grających w orzechy przy kuźni stał zadumiały i oglądał ręce; śpiewał po niemiecku i prosił, by mu śpiewać, potem wpadł w melancholię; słyszał też, że wpadł w sklep/piwnicę). "
            "2dus Testis Uczciwy Kazimierz Pilaszkiewicz (nie pamięta od kiedy szalony; słyszał, że wpadł do piwnicy, skąd go Żydzi przy świecach wyciągnęli)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "176\n"
            "1mus Testis Uczciwy Jan Fissier Ad 1mum punctum odpowiedział żem niczego niewiadomy anim od nikogo nie słyszał.\n"
            "Ad 2dum punctum Tenże zeznał że iuż temu iest ćwierć roku iako sobie miarkować mogę że ten Żyd iest rozumu niedoskonałego gdyż ia iednego czasu robiący w kuźni w dzień sobotni y dzieci grały sobie blisko kuźni w orzechy tenże Herszek Oszyiowicz przyszedłszy do tych dzieci y stanął nad niemi zadumiały ręce sobie oglądaiący y drapiący, y iam rzekł do niego Herszku co tako stoisz smutny y zadumiały na to mi nic nie odpowiedział, y przed tym bywało tako wiele razy to czasem zaśpiewał po niemiecku to czasem też prosił mnie y sam abym mu śpiewał, a potym iako wziął iakąś melancholią w głowę choć do niego mówiłem cokolwiek to mi ani słowa nie odpowiedział y owszem się odwracał ani słowa do mnie nie dychnąwszy.\n"
            "Ad 3tium punctum nic nie słyszałem. Ad 4tum to słyszałem że wpadł w sklep był alem tego nie widział. Ad 5tum nie wiem y nie słyszałem. Ad 6tum także nie wiem o niczym.\n"
            "2dus Testis Uczciwy Kazimierz Pilaszkiewicz ad 1mum punctum niewiadomy niczego ani słyszał od nikogo. Ad 2dum punctum powiedział że tego nie mogę miarkować ani pamiętać od którego czasu do głowy przyszedł szaleństwo. Ad 3tium punctum ani wiem ani słyszał. Ad 4tum punctum tego nie wiem z iakiey racyi tylko wiem że wpadł był w piwnicę to go szukali od południa aż przy świecach z piwnice wyciągnęli Żydzi."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "362",
        "pagina": "pag. 176v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Kazimierz Pilaszkiewicz (2dus Testis); Andrzej Strzelecki (Uczciwy, 3tius Testis); "
            "Magdalena Pilaszkiewiczowa (Uczciwa, 4tus Testis); Herszek Oszyiowicz (obwiniony)"
        ),
        "kategoria": "Inkwizycja w sprawie obłąkania Herszka Oszyiowicza (#2 dokończenie, #3–#4 świadkowie)",
        "opis_sprawy": (
            "Dokończenie zeznania 2. świadka Kazimierza Pilaszkiewicza (w sobotę ręce załamywał i pejsaki wydzierał). "
            "3tius Testis Uczciwy Andrzej Strzelecki (był w drodze, gdy Żyd uczynił akcję z Krucyfiksem; po Wielkiej Nocy przyjechał ktoś z Rawicza i mówił do ludzi mieszkających u Oszyi, że ma obłęd w głowie i żeby go posłać do Rawicza do doktorów, ale nie chciał jechać; widział, jak rwał włosy i pejsaki). "
            "4tus Testis Uczciwa Magdalena Pilaszkiewiczowa (szaleństwo zaczęło się dwie niedziele po Wielkiej Nocy)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "176v\n"
            "Ad 5tum punctum nie słyszałem od nikogo. Ad 6tum punctum żeby miał iakie excessa czynić tegom niewidział, ieno tego wiadomy jestem że kiedy chodził do omywania a ile w sobotę to wszystko ręce załamywał y pejsaki wydzierał.\n"
            "3tius Testis Uczciwy Andrzey Strzelecki ad 1mum punctum nic nie zeznaię gdyż w drodze byłem kiedy ten Żyd z Crucifixem uczynił akcyą anim słyszał od kogo z iakiey racyi.\n"
            "Ad 2dum punctum tenże zeznał że iakiś z Rawicza przyiechał po Wielkiey Nocy w roku ninieyszym to zaraz po nim zmiarkował że ma błąd w głowie gdyż ręce załamywał, włosy z głowy rwał, y zaraz mówił do ludzi mieszkających u Oszyi że on iest niespełna rozumu, wyieżdżaiący drugą razą do Rawicza to ociec go chciał posłać do Rawicza do doktorów, a on żadnym sposobem nie chciał iechać. Ad 3tium punctum nie słyszałem ani wiem o tym. Ad 4tum nie wiem z iakiey racyi alem słyszał że wpadł był w sklep. Ad 5tum także nie słyszałem ani wiem. Ad 6tum punctum lubo żadnych excessów nie czynił ale widziałem że ręce łamał za pejsaki darł się ani do nikogo nic nie mówił.\n"
            "4tus Testis Uczciwa Magdalena Pilaszkiewiczowa ad 1mum punctum nic nie zeznaię gdyżem niczego niewiadoma. Ad 2dum punctum zeznała że temu Żydowi szaleństwo poczęło być we dwie niedzieli po Wielkiey Nocy roku teraźnieyszego któregom widziała że chodził..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "363",
        "pagina": "pag. 177",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Magdalena Pilaszkiewiczowa (4tus Testis); Wawrzyniec Zawadzki (Uczciwy, 5tus Testis); "
            "Grzegorz Pilaszkiewicz (Sławetny, 6tus Testis); Herszek Oszyiowicz (syn Oszyi, obwiniony)"
        ),
        "kategoria": "Inkwizycja w sprawie obłąkania Herszka Oszyiowicza (#4 dokończenie, #5–#6 świadkowie)",
        "opis_sprawy": (
            "Dokończenie zeznania 4. świadka Magdaleny Pilaszkiewiczowej (rwał pejsaki, mówił po żydowsku, świecami szukano go w piwnicy, nie chciał się myć mimo próśb żony). "
            "5tus Testis Uczciwy Wawrzyniec Zawadzki (idąc od Oszyi usłyszał krzyk w piwnicy i pomógł Żydom podać drabinę i wyciągnąć Herszka przy świecach). "
            "6tus Testis Sławetny Grzegorz Pilaszkiewicz (gdy przyprowadzono złapanego na bruku syna Oszyi do szpitala, pytał go „coś ty miał za racyą Pana Boga targać”, a ten skubał rękami i milczał, jak wcześniej przed sędzią i osadzonym)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "177\n"
            "do drzwi do chlewa a darł się tak cielsko iako y pejsaki ani do nikogo nic nie mówił a choć do niego mówili aby tego nie robił albo poszedł precz to odpowiadał po żydowsku nie chcę. Ad 3tium punctum odpowiedziała żem o tym nie słyszała. Ad 4tum punctum nie wiem z iakiey racyi wpadł do sklepu alem słyszała że świec dziewięć spalili kiedy go w nocy z piwnice wyciągali. Ad 5tum punctum nie słyszałam o tym. Ad 6tum powiedziała że się tylko drapie y włosy z głowy drze, ani choć mu żona mówi aby się umył to się nie chce umyć.\n"
            "5tus Testis Uczciwy Wawrzyniec Zawadzki ad 1mum punctum niczego niewiadomy. Ad 2dum et 3tium punctum także niewiadomy. Ad 4tum punctum zeznał że ia idący od Oszyi do swey gospody usłyszałem że huczek w piwnicy z kamieniami, ia usłyszawszy głos wróciłem się do Oszyi nazad y dałem znać którego pomogłem wyciągnąć iuż przy świecach temu Żydowi podali drabinę y z drabiny wyciągnęli Żydzi. Ad 5tum nie widziałem anim słyszał. Ad 6tum także niczego niewiadomy.\n"
            "6tus Testis Sławetny Grzegorz Pilaszkiewicz pytalny zeznał będąc przyprowadzonym do Szpitala syn Oszyiów którego złapanego na bruku posadzili, tegoż Żyda spytałem się coś ty miał za racyą Pana Boga targać na to nic nie odpowiedział tylko... skubał rękami y tak rzekłem że ten Żyd dawno szalony potym iuż do sędzącego y osadzonego tak wiele ludzi mówili na coś ty Żydzie naszego Pana Boga targał a on żadnego słowa nie mówił."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "364",
        "pagina": "pag. 177v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Szachna Moskowicz (Starozakonny, 1mus Testis ex Judeis); Nawtole [Naftal] Leyzorowicz (Niewierny, 2dus Testis ex Judeis); "
            "Syn Nawtole Leyzorowicza; Szachna (bakałarz, zięć Chemijowy); Herszek Oszyiowicz (obwiniony)"
        ),
        "kategoria": "Inkwizycja w sprawie obłąkania Herszka Oszyiowicza (#1–#2 świadkowie żydowscy)",
        "opis_sprawy": (
            "Testes ex Judeis: "
            "1mus Testis Starozakonny Szachna Moskowicz (od Wielkiej Nocy miał błąd w głowie, wpadł do sklepu na pół dnia i wyciągnięto go z godziną w noc, w szkole ławkę Mortkową stoigącą łamał i pacierze swoje rzemienne zębami kąsał i targał). "
            "2dus Testis Niewierny Nawtole Leyzorowicz (gotów przysiąc, że uczynił to z szaleństwa; jego syn uczył się u bakałarza Szachny zięcia Chemijowego i widział jak Herszek mówił „sam swoją wolą wskoczyłem w sklep ażebym się z świata zgubił”, a gdy go wyciągano, krzyczał „że się utopić muszę”; ławkę Mortkową w szkole połamał i pacierze z głowy rwał)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "177v\n"
            "Testes ex Judeis\n"
            "1mus Testis Starozakonny Szachna Moskowicz ad 1mum punctum negat żem nie słyszał ani wiem o tym aby miał to uczynić z informacyi Żydów. Ad 2dum punctum zeznał że ieszcze przed Wielką Nocą miał iuż błąd w głowie. Ad 3tium punctum zeznał że oboie wrot zamykali iżby wybiegłszy co złego sobie nie uczynił. Ad 4tum tego nie wiem gdyżem przy tym nie był z iakiey racyi alem słyszał że około południa wpadł a ztamtąd wyciągniony był godzina w noc. Ad 5tum zeznał że w szkole Mortkową ławkę stoigącą łamał y pacierze swoie rzemienne zębami kąsał y targał. Ad 6tum o iego excessach nie słyszałem ale ani z żoną nie gada ani z nikim w domu mieszkającemi.\n"
            "2dus Testis Niewierny Nawtole Leyzorowicz Ad 1mum punctum zeznał że on to z namowy żadney nie uczynił ale to uczynił z szaleństwa y na to gotówem przysiądz. Ad 2dum punctum wiem dobrze że iest szalonym ale tego nie wiem od którego czasu. Ad 3tium et 4tum punctum zeznał że moy syn uczył się u bakałarza Szachny zięcia Chemijowego y to powiedział że ia sam moią wolą wskoczyłem w sklep ażebym się z świata zgubił, tylko wpadłszy zafątałem potym iako na mnie wołali żal mi tego żem się odezwał ale mi do tego przyidzie że się utopić muszę. Ad 5tum zeznał że ławkę Mortkową w szkole połamał y pacierze z głowy rwał. Ad 6tum o iego excessach nie wiem."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "365",
        "pagina": "pag. 178",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Abus Mojżeszowicz (Niewierny, 3tius Testis ex Judeis); Gierszon Calowicz (Niewierny, 4tus Testis ex Judeis); "
            "Chłopiec arendarza wilkołaskiego; Herszek Oszyiowicz (obwiniony)"
        ),
        "kategoria": "Inkwizycje w sprawie obłąkania Herszka Oszyiowicza (#3–#4 świadkowie żydowscy)",
        "opis_sprawy": (
            "3tius Testis Niewierny Abus Mojżeszowicz (nie było go jeszcze z Rawicza w Kraśniku, gdy akcja się stała, ale gdy przyjechał z Łukowa zdrowego go odjechał, a po powrocie był już szalonym; z szaleństwa sam skoczył w piwnicę, mówiąc że spał; ławkę Mortkową w szkole połamał i pacierze rzemienne kąsał zębami; rwał włosy i suknię). "
            "4tus Testis Niewierny Gierszon Calowicz (od Wielkiej Nocy nie przy swoim rozumie; chłopiec arendarza wilkołaskiego szedł za nim, gdy chciał się topić w studni u łaźni i zaczął kamieniami ciskać)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "178\n"
            "3tius Testis Niewierny Abus Moyżeszowicz zeznał ad 1mum punctum żem ia ieszcze nie był z Rawicza w Kraśniku kiedy się ta akcya stanęła. Ad 2dum punctum zeznał że iuż pomieniony Herszek był szalonym gdyż ia przyiechawszy z Łukowa zdrowego go odiechałem a potym ani mowy na nim dopytać się nie mogłem. Ad 3tium nie wiem gdyżem w domu nie był. Ad 4tum punctum zeznał że on z szaleństwa sam wskoczył w piwnicę gdyż się sam przyznał przede mną ażebym ia ztamtąd nie wyszedł ani bym się do was nie odezwał tylko żem się ze snu porwał rozumiejąc że ia w domu śpię y tak się odezwałem, y z teyże piwnicy przy mnie był wyciągniony. Ad 5tum punctum zeznał że ławkę Mortkową w szkole połamał y pacierze swoie rzemienne kąsał zębami. Ad 6tum zeznał że nie raz był widziany iako miał wielką melancholią że na głowie swoiey włosy darł y suknię na sobie ani do nikogo słowa nie mówił.\n"
            "4tus Testis Niewierny Gierszon Calowicz ad 1mum punctum zeznał że on tego nie uczynił z namowy żadney żydowskiey ale uczynił z szaleństwa. Ad 2dum punctum zeznał że iuż od Wielkiey Nocy nie przy swoim rozumie iest. Ad 3tium zeznał że chłopca maiący na stole arendarza wilkołaskiego u siebie ten chłopiec szedł za nim y chciał się topić w studni u łaźni, co on widząc chłopców przy sobie wielu kamieniami począł ciskać za niemi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "366",
        "pagina": "pag. 178v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Gierszon Calowicz (4tus Testis ex Judeis); Morska Abramowicz (5tus Testis ex Judeis); "
            "Berek Maierowicz (Niewierny, 6tus Testis ex Judeis); Herszek Oszyiowicz (obwiniony)"
        ),
        "kategoria": "Dokończenie inkwizycji w sprawie obłąkania Herszka Oszyiowicza (#4–#6 świadkowie żydowscy)",
        "opis_sprawy": (
            "Dokończenie zeznań świadków żydowskich: "
            "4tus Gierszon Calowicz (przyszedłszy w dom Oszyi chciał mu dać porcję gorzałki, a on przed nim wziął i cisnął o ziemię, potem w kołysce leżąc tłukł po bokach). "
            "5tus Testis Morska Abramowicz (uczynił to z szaleństwa i głupstwa blisko roku w głowie; wpadł do sklepu z melancholii; ławkę w szkole połamał i pacierze zębami podarł; nie mieszkał dobrze z żoną). "
            "6tus Testis Niewierny Berek Maierowicz (był w drodze na jarmarku w Piaskach; od blisko roku ma szaleństwo; ławkę na której książki bywają połamał)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "178v\n"
            "Ad 4tum punctum słyszałem od ludzi że tego żałował co się odzywał. Ad 5tum słyszałem że ławkę w szkole Mortkową wywrócił y połamał, ale tom widział że pacierze swoie podarł. Ad 6tum punctum przyszedłszy ia w dom Oszyiów chciałem sobie dać porcyą gorzałki on przede mną wziąwszy cisnął o ziemię y dziecię swoie własne w kołysce leżące począł po bokach tłuc, iam do niego rzekł co robisz na to mi nic nie odpowiedział.\n"
            "5tus Testis Morska Abramowicz zeznał Ad 1mum punctum że tego nie uczynił z żadney namowy ale uczynił z szaleństwa y głupstwa. Ad 2dum że ma ten błąd w głowie blisko roku. Ad 3tium nie wiem ieżeli się miał topić. Ad 4tum wiem że do sklepu wpadł z melancholii. Ad 5tum punctum zeznał że ławkę w szkole połamał y pacierze zębami podarł. Ad 6tum że ia tam w domu Oszyi nie bywam alem słyszał że z żoną żadnego pomieszkania dobrego nie czyni.\n"
            "6tus Testis Niewierny Berek Maierowicz ad 1mum punctum zeznał żem w drodze był na iarmarku w Piaskach ta akcya nie stanęła się przy mnie. Ad 2dum punctum że mu się szaleństwo przylało do głowy blisko roku będzie. Ad 3tium punctum przyiechawszy do domu z drogi słyszałem od swoich domowych że się miał utopić. Ad 4tum punctum widziałem że do piwnice wpadł był, ale nie wiem z iakiey racyi tylko słyszałem że go w nocy wyciągnęli. Ad 5tum punctum zeznał że ławkę na którey książki bywają połamał. Ad 6tum punctum tego nie wiem ażeby miał takie hałasy czynić gdyż nie często w domu mieszkam."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "367",
        "pagina": "pag. 179",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Paweł Świetliński (Uczciwy, aktor); Maciej Frug (Uczciwy, pozwany); Antoni Tokarczyk (Uczciwy, pasierb aktora, pozwany); "
            "Lewkowa (Niewierna, wdowa, obywatelka kraśnicka, zastawniczka); Michał Pefsoniak (Uczciwy, szewc, dłużnik)"
        ),
        "kategoria": "Novus Annus 1744 / Dekret o zabicie wieprzaka / Taksa fantów Michała Pefsoniaka",
        "opis_sprawy": (
            "1) NOVUS ANNUS 1744 (Feria Quarta post Epiphaniam [8 I] 1744): Dekret Uczciwego Pawła Świetlińskiego przeciw Uczciwemu Maciejowi Frugowi i pasierbowi aktorowemu Antoniemu Tokarczykowi o zabicie wieprzaka (otaksowanego na 6 zł): Maciej Frug ma dać 3 zł i 2 zł za szkodę, a Antoni Tokarczyk 1 zł za podanie kija i 1 grzywnę sądowi za zmykanie się przed sądem, oraz obaj mają iść na więzienie po przeczytaniu dekretu. "
            "2) Feria Quarta ante Festum Sanctae Priscae [15 I] 1744: Początek taksy fantów zastawnych u Niewiernej Lewkowej wdowy (kociołek Michała Pefsoniaka szewca za 35 zł, kontusz niebieski za 18 zł, spódnica kramrasowa z passamonami za 8 zł)."
        ),
        "kwoty_i_podatki": "6 zł (wieprzak: 3 zł + 2 zł od Frugi, 1 zł + 1 grzywna od Tokarczyka); 35 zł (kociołek), 18 zł (kontusz), 8 zł (spódnica)",
        "transkrypcja": (
            "179\n"
            "NOVUS ANNUS 1744\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Epiphaniam pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Uczciwym Pawłem Świetlińskim Aktorem Sprawy a Pozwanym Uczciwym Macieiem Frugą oto ratione zabicia wieprzaka aktorowego, tegoż wieprzaka zabicia był powodem Uczciwy Antoni Tokarczyk pasierb aktorów który zawołał na pozwanego... Sąd między stronami sprawy wyrozumiawszy nakazuie pozwanemu ażeby dał aktorowi złotych trzy a Antoni Tokarczyk złoty ieden zato że kiia dał... tego wieprzaka otaxowano złotych sześć na którym ma szkody złotych dwa... a iżby Antoni Tokarczyk zmykać ważył się dawać zato ma dać sądowi grzywnę iednę, a po przeczytanym dekrecie maią Uczciwi Maciey Frug y Antoni Tokarczyk maią iść na więzienie poki nie uspokoią aktora.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Sanctae Priscae Virginis pta Anno Dni 1744.\n"
            "Taxa rzeczy różnych y fantów zastawnych które fanty przyniosła Niewierna Lewkowa Wdowa Obywatelka Kraśnicka do rady: Naprzód kociołek Uczciwego Michała Pefsoniaka Szewca któren kociołek iest otaxowany od kupców którzy miedzią handluią złotych trzydzieści pięć. Item kontusz niebieski dużo zdezolowany y przedarty na rękawach futrem podszyty któren otaxowany z futrem złotych ośmnaście. Item spódnica kramrasowa... podszyta nicowana dużo przechodzona z trzema passamonami iest otaxowana złotych ośm, ta spó-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "368",
        "pagina": "pag. 179v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Truskawińska (Uczciwa, wdowa); Jakub Latoszowicz (Uczciwy); Antoniowa [Truskawińska?] (wdowa); "
            "Tom [Tomasz] Tokarczyk (Uczciwy, wójt z Przedmieścia Góry i Podlesia, protestant); Wojciech Zakowski (Uczciwy, pozwany)"
        ),
        "kategoria": "Dokończenie taksy fantów / Protestacja wójta z Gór i Podlesia o sól",
        "opis_sprawy": (
            "1) Dokończenie taksy fantów (spódnica Uczciwej Truskawińskiej wdowy, spódnica papuża za 7 zł i skóra barania wyprawna za 3 zł Uczciwego Jakuba Latoszowicza, 3 nitki koralików za 5 zł Truskawińskiej wdowy, żupanik biały Antoniowej wdowy za 2 zł 15 gr). "
            "2) Protestacja Uczciwego Toma [Tomasza] Tokarczyka wójta z Przedmieścia Góry i Podlesia przeciw Uczciwemu Wojciechowi Zakowskiemu o nieoddanie 2 miarek soli pańskiej, przez co musiał ciągnąć dworską egzekucję, oraz o zniewagi i porywanie się do bicia."
        ),
        "kwoty_i_podatki": "7 zł (spódnica), 3 zł (skóra barania), 5 zł (koraliki), 2 zł 15 gr (żupanik); 2 miarki soli pańskiej",
        "transkrypcja": (
            "179v\n"
            "dnica iest Uczciwey Truskawińskiey Wdowy. Item spódnica charafowa papuża pilśnią podszyta ale dużo podarta otaxowana iest złotych siedm ta spódnica iest Uczciwego Jakuba Latoszowicza. Item skóra barania wyprawna tegoż Jakuba Latoszowicza iest otaxowana złotych trzy. Item koralików nici trzy są otaxowane złotych pięć krom koralków są Truskawińskiey Wdowy. Item buroczek biały Antoniowey Wdowy który otaxowany złotych dwa y groszy piętnaście.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Tom Tokarczyk solennie się z wielkim żalem protestował się przeciw Uczciwemu Woyciechowi Zakowskiemu iż będąc protestant wóytem z Przedmieścia Góry y Podlesia za którego wóytostwa sól pańską... rozdawano, któren to pomieniony Woyciech Zakowski wziął soli miarek dwie za którą sól płacić nie chciał aż go musiał kazać dworskiey exekucyi protestant pociągać, którą użą... zastawił protestant z exekucyi. Tenże pomieniony Woyciech Zakowski protestanta na spotkaniu na każdym mieyscu beszta, szkaluje y do bicia porywa się mówiąc za coś mi zastawił moię użą ani pieniędzy nie oddaie...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Secundam Dominicam post Epiphaniam pta Anno Dni 1744."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "369",
        "pagina": "pag. 180",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Leybuś Ayzykowicz (Niewierny, aktor); Stanisław Wójcik (Uczciwy, pozwany); "
            "Augustyn Piotrowczyk (Uczciwy, aktor); Stanisław Kilianek (Uczciwy, pozwany); "
            "Boruchowa (Żydówka, wierzycielka)"
        ),
        "kategoria": "Dylacja / Dekret o dług u Żydówki Boruchowej",
        "opis_sprawy": (
            "1) Dylacja do środy w sprawie Niewiernego Leybusia Ayzykowicza przeciw Uczciwemu Stanisławowi Wójcikowi o dług bez dokumentu (porachunek przy dwóch sąsiadach). "
            "2) Dekret Uczciwego Augustyna Piotrowczyka przeciw Uczciwemu Stanisławowi Kiliankowi o 4 zł z prowizji od 8 zł pożyczonych na Kilianka u Żydówki Boruchowej (nakaz zapłaty 3 zł dla Piotrowczyka, aby ten zaspokoił Boruchową). "
            "3) Nagłówek z datą: Feria Quarta post Festum Sanctae Agnetis [22 I] 1744."
        ),
        "kwoty_i_podatki": "8 zł (pożyczka u Boruchowej) + 4 zł (prowizja), zasądzone 3 zł",
        "transkrypcja": (
            "180\n"
            "W sprawie y Akcyi między Niewiernym Leybusiem Ayzykowiczem Aktorem a Pozwanym Uczciwym Stanisławem Wóycikiem oto ratione długu na który dług żadnego słusznego dokumentu przed Sądem nie pokazali, Sąd między stronami daie dyllacyą do środy przyszłey ażeby przy dwóch sąsiadach należycie porachowali się iako gotowemi pieniędzmi brane iako y za trunek, także co dał na to pozwany...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Augustynem Piotrowczykiem Aktorem a Pozwanym Uczciwym Stanisławem Kiliankiem oto ratione złotych czterech o które Żydówka Boruchowa upomina się aktorowi za Stanisława Kilianka gdyż pomieniony aktor pożyczył był na Stanisława Kilianka u teyże Żydówki złotych ośmiu które są oddane a prowizyi narosło od tych ośmiu złotych cztery złote. Więc Sąd... nakazuie tedy ażeby Stanisław Kilianek oddał Augustynowi Piotrowczykowi złotych trzy na niedzielę przyszłą któremi trzema złotemi ma się Żydówka kontentować a po odebraniu od Augustyna Piotrowczyka złotych trzech nie ma iuż więcey turbować Augustyna Piotrowczyka za dług Stanisława Kilianka.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Festum Sanctae Agnetis Virginis pta Anno Dni 1744."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "370",
        "pagina": "pag. 180v",
        "data_rok": "1744 (wzm. 1743)",
        "osoby_i_podmioty": (
            "Maciej Latoszowicz (Uczciwy, manifestant / pozwany); Franciszek Potokowicz (Sławetny, pozwany / manifestant); "
            "X. M. Kowalski (Prepozyt Modliborzycki, autor karty z 9 XII 1743); Szmul Wigdorowicz (Pan, obywatel kraśnicki, pełnomocnik)"
        ),
        "kategoria": "Wzajemne manifestacje Latoszowicza i Potokowicza / Kopia karty ks. Kowalskiego z 1743 r.",
        "opis_sprawy": (
            "1) Manifestacja Uczciwego Macieja Latoszowicza przeciw Sławetnemu Franciszkowi Potokowiczowi o pobicie kułakami w twarz, wargi i jagodę lewą, bicie kijem w plecy i zniewagi („ty złodzieju psie grubianinie”). "
            "2) Feria Quinta ante Festum Conversionis Sancti Pauli [23 I] 1744: Wzajemna manifestacja Sławetnego Franciszka Potokowicza przeciw Maciejowi Latoszowiczowi o najście chałupy i pomówienie o kradzież marchwi z ogrodu. "
            "3) Kopia karty JMci Xiędza M. Kowalskiego Prepozyta Modliborzyckiego z 9 grudnia 1743 r., upoważniającej Pana Szmula Wigdorowicza obywatela kraśnickiego do sprzedaży pary sukien (żupana gradetorowego i kontusza karmazynowego) według taksy wójtowskiej."
        ),
        "kwoty_i_podatki": "brak (taksa na pag. 181)",
        "transkrypcja": (
            "180v\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciey Latoszowicz solennie się z wielkim żalem manifestował przeciw Sławetnemu Franciszkowi Potokowiczowi który zapomniawszy boiaźni Bożey y miłości bliźniego manifestanta bez dania okazyi kułakami razów trzy w twarz dał, dwa razy w wargi aż do krwi poprzebijał a trzeci raz w iagodę lewą od którego bardzo napuchła, tenże manifestant zalił się y utyskiwał na plecy że go razów trzy trzciną uderzył y słowami nieuczciwemi zbeształ ty złodzieju psie grubianinie ludzkie cię piniądze rozbadaią na co świadectwo ma.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta ante Festum Conversionis Sancti Pauli Apo. pta Anno Dni 1744.\n"
            "Vicissim Manifestationis Famosi Francisci Potokowicz contra Honestum Mathiam Latoszowicz o naście chałupy y zadania manifestantowi żem z ogrodu marchew nie tylko co na swoię potrzebę bierzesz ale y przedaiesz.\n"
            "Kopia karty JMci Xiędza Kowalskiego:\n"
            "Ja niżey wyrażony daię tę moię kartę iako wolno Panu Szmulowi Wigdorowiczowi Obywatelowi Kraśnickiemu do sprzedania pary sukien żupana gradetorowego y kontusza karmazynowego według taxy albo sobie to waruię aby przy Urzędzie Wóytowskim Kraśnickim na co się podpisuię Ano 1743 d. 9 Xbris. X. M. Kowalski P. Modliborzycki."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "371",
        "pagina": "pag. 181",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Szymon Szankiewicz (Sławetny, Pan Wójt); X. M. Kowalski (właśc. sukien); "
            "Szymon Eliaszowicz (Niewierny, aktor); Maciej Latoszowicz (Sławetny, pozwany); "
            "Franciszek Jazdzyk (Uczciwy, zbywca); Agnieszka Jazdzykowa (małżonka Franciszka, zbywczyni); "
            "Józef Gąska (Uczciwy, nabywca); Małżonka Józefa Gąski (nabywczyni)"
        ),
        "kategoria": "Taksa sukien ks. Kowalskiego / Dekret o dług / Intromisja niwki Jazdzykowskiej",
        "opis_sprawy": (
            "1) Feria Quinta ante Festum Sancti Valentini [13 II] 1744: Taksa żupana gradetorowego niebieskiego ze srebrnymi guziczkami (17 zł 8 gr) oraz kontusza karmazynowego (16 zł), dokonana w domu Sławetnego Szymona Szankiewicza Wójta. "
            "2) Feria Sexta Reminiscere [28 II] 1744: Dekret Niewiernego Szymona Eliaszowicza przeciw Sławetnemu Maciejowi Latoszowiczowi o 12 zł 15 gr długu (sąd nakazuje zapłacić 6 zł 15 gr po tutejszym jarmarku, unikając obrazy Pana Boga). "
            "3) Die Sabbathi ante Dominicam Reminiscere [29 II] 1744: Początek intromisji do niwki Jazdzykowskiej z chałupą sprzedanej przez Uczciwego Franciszka Jazdzyka i Agnieszkę małżonkę Uczciwemu Józefowi Gąsce z małżonką za 95 zł."
        ),
        "kwoty_i_podatki": "17 zł 8 gr (żupan) + 16 zł (kontusz); 12 zł 15 gr (zasądzone 6 zł 15 gr); 95 zł (niwka Jazdzykowska)",
        "transkrypcja": (
            "181\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta ante Festum Sancti Valentini Confessoris pta Anno Dni 1744.\n"
            "Taxa żupana gradetorowego niebieskiego płótnem moskiewskim podszytego ze dwoma guziczkami małemi srebrnemi okrągłemi pozłacanemi któren w rękawach dużo podarty około piersków y poplamiony iest otaxowany z guziczkami złotych siedmnaście y groszy ośm. Kontusz karmazynowy dużo przechodzony poprzecierany na piersiach y w tyle we dwóch mieyscach zaprawiany któren otaxowany złotych szesnaście przy którey taxie był Sławetny Pan Szymon Szankiewicz Wóyt y w jego domu taxowano.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta Reminiscere pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Niewiernym Szymonem Eliaszowiczem Aktorem a Pozwanym Sławetnym Macieiem Latoszowiczem oto ratione złotych dwanaście y groszy 15 które aktor pretenduie u pozwanego, których pozwany nieguie mówiąc żem niewinien... Sąd między stronami sprawy wyrozumiawszy nakazuie unikaiąc obrazy Pana Boga ażeby pozwany dał aktorowi po tutejszym iarmarku złotych sześć y groszy piętnaście po których oddaniu nie ma mieć iuż pretensyi w tymże długu aktor do pozwanego.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Die Sabbathi ante Dominicam Reminiscere pta Anno Dni 1744.\n"
            "Intromissya do niwki Jazdzykowskiey na którey chałupa stoi, tę niwkę y z chałupą Uczciwy Franciszek Jazdzyk y Agnieszka małżonka iego Uczciwemu Józefowi Gąsce y małżonce iego y ich sukcesorom przedali za summę złotych..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "372",
        "pagina": "pag. 181v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Stanisław Kilianek (Uczciwy, aktor); Augustyn Piotrowczyk (Uczciwy, pozwany); "
            "Kazimierz Kilianek (nieboszczyk, brat aktora); Katarzyna Kiliankowa [Piotrowczykowa] (małżonka Kazimierza, potem żona Augustyna); "
            "Maryna (córka z małżeństwa Kilianków, zaginiona); "
            "Józef Gąska (nabywca); Franciszek Jazdzyk (zbywca)"
        ),
        "kategoria": "Dokończenie intromisji / Dekret o ćwierć Szadzikowską na Zarzeczu",
        "opis_sprawy": (
            "1) Dokończenie kwoty intromisji niwki Jazdzykowskiej (95 zł wiecznemi czasy). "
            "2) Feria Quinta ante Dominicam Laetare [12 III] 1744: Dekret Uczciwego Stanisława Kilianka przeciw Uczciwemu Augustynowi Piotrowczykowi o ćwierć pola zwaną Szadzikowską na Przedmieściu Zarzeczu (kupioną wcześniej przez nieboszczyka brata Kazimierza Kilianka i żonę jego Katarzynę, po której została jedyna córka Maryna, o której nie słychać gdzie się obraca). Sąd przysądza tę ćwierć Augustynowi Piotrowczykowi po spłaceniu Stanisławowi Kiliankowi 25 zł (z sumy 66 zł z zapisu), z zastrzeżeniem zwrotu w razie powrotu córki Maryny."
        ),
        "kwoty_i_podatki": "95 zł (wieczyście); 66 zł (wartość ćwierci Szadzikowskiej), 25 zł (do zapłaty Kiliankowi)",
        "transkrypcja": (
            "181v\n"
            "dziewięćdziesiąt pięć wiecznemi czasy.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta ante Dominicam Laetare pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Uczciwym Stanisławem Kiliankiem Aktorem Sprawy a Pozwanym Uczciwym Augustynem Piotrowczykiem oto ratione ćwierci pola nazwaney Szadzikowska na Przedmieściu Zarzeczu leżącey którą ćwierć pola nieboszczyk Kazimierz Kilianek z Katarzyną do dziś Piotrowczykową małżonką swoią kupili za dowodne pieniądze, z których zmarłych Kilianków małżonków została córka iedna Maryna którey tu w Kraśniku nie masz y nie słychać o niey gdzie się obraca, którą ćwierć pomienioną Szadzikowską chciał przedać aktor iako po bracie swym rodzonym, pozwany zaś do tego przedania nie przypuszcza mówiąc że się mnie tey ćwierci połowa należy iako po siostrze rodzoney a oboie się dorabiali za tę y za dowodne pieniądze kupili... a co zaś za tę ćwierć dał nieboszczykowie Kiliankowie małżonkowie zł 66 iako zapis świadczy... Więc Sąd nakazuie pozwanemu ażeby dał aktorowi złotych dwadzieścia pięć w niedzielę przyszłą śródopostną a tę ćwierć pola ażeby trzymał pozwany iako własną. A ieżeli by zaś swego czasu taż Maryna sukcesorka przybliżyła się do tey ćwierci więc te złotych pieniędzy powinny bydź wrócone tak od Stanisława Kilianka iako y od Augustyna Piotrowczyka in quantum by ią Augustyn przedał."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "373",
        "pagina": "pag. 182",
        "data_rok": "1744 (wzm. 1741)",
        "osoby_i_podmioty": (
            "Stanisław Kilianek (Uczciwy, zbywca); Augustyn Piotrowczyk (Uczciwy, zbywca); Kazimierz Ćwieka (Uczciwy, nabywca); "
            "Nawtole [Naftal] Leyzorowicz (Niewierny, aktor); Jakub Latoszowicz (Uczciwy, pozwany); "
            "Augustyn Piasecki (Uczciwy, aktor); Małżonka Augustyna Piaseckiego (aktorka); "
            "Jan Garczyński (Uczciwy, pozwany); Małżonka Jana Garczyńskiego (pozwana)"
        ),
        "kategoria": "Zgoda na sprzedaż ćwierci Szadzikowskiej / Dylacja o chałupę z 1741 r. / Dylacja na komplanację",
        "opis_sprawy": (
            "1) Zgoda Stanisława Kilianka i Augustyna Piotrowczyka na sprzedaż ćwierci Szadzikowskiej Uczciwemu Kazimierzowi Ćwiece za 42 zł (25 zł wziął Stanisław Kilianek, 17 zł Augustyn Piotrowczyk; podpisy krzyżami: Stanisław Kilianek +, Augustyn Piotrowczyk +). "
            "2) Feria Quarta ante Dominicam Passionis [18 III] 1744: Dylacja do piątku w sprawie Niewiernego Nawtolego Leyzorowicza przeciw Uczciwemu Jakubowi Latoszowiczowi o 67 zł 15 gr ze skryptu z 1741 r. na św. Franciszek (sprawdzenie przez ludzi wiarygodnych kosztów pobudowania chałupy). "
            "3) Dylacja na komplanację po dwóch ludzi w sprawie Uczciwych Augustyna Piaseckiego z małżonką przeciw Uczciwemu Janowi Garczyńskiemu z małżonką o ćwierć pola."
        ),
        "kwoty_i_podatki": "42 zł (sprzedaż ćwierci: 25 zł + 17 zł); 67 zł 15 gr (skrypt z 1741 r.)",
        "transkrypcja": (
            "182\n"
            "Sub eodem Actu\n"
            "Po przeczytanym dekrecie wyżey wyrażonym pomienieni Stanisław Kilianek y Augustyn Piotrowczyk ręce sobie obadwa dawszy zezwolili na przedanie ćwierci pomienioney Szadzikowskiey Uczciwemu Kazimierzowi Ćwiece za złotych czterdzieści dwa krom kosztów z których pieniędzy wziął Uczciwy Stanisław Kilianek zł dwadzieścia pięć a Uczciwy Augustyn Piotrowczyk wziął złotych siedmnaście na czego odebranie iako pisać nieumieiętni swemi rękami znaki krzyża świętego położyli: Stanisław Kilianek +, Augustyn Piotrowczyk +.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Dominicam Passionis pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Niewiernym Nawtolim Leyzorowiczem Aktorem a Pozwanym Uczciwym Jakubem Latoszowiczem oto ratione złotych sześćdziesiąt siedm y groszy 15 które mu aktor według opisania w roku 1741 na Święty Franciszek a do tych czas pozwany nie oddał, w tey sprawie daie Sąd dyllacyą do piątku blisko przyszłego ażeby wziąwszy z sobą strony ludzi wiary godnych ażeby ci ludzie uznali przybudowanie około chałupy y ieżeli czego w chałupie nie zruinował według opisania...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Augustynem Piaseckim z małżonką iego aktorami a pozwanymi Uczciwym Janem Garczyńskim y małżonką iego oto ratione ćwierci pola na którey ćwierci pozwani siedzą y oney używaią w tey sprawie daie Sąd dyllacyą do piątku blisko przyszłego ażeby strony obiedwie ludzi sobie po dwóch..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "374",
        "pagina": "pag. 182v",
        "data_rok": "1744 (wzm. 1717)",
        "osoby_i_podmioty": (
            "Augustyn Piasecki (aktor); Jan Garczyński (pozwany); "
            "Leyba Czapnik (Niewierny, aktor); Maciej Frug (Uczciwy, pozwany); Wojciech Zakowski (wzm. dług); "
            "Jan Kępa (nieboszczyk, ojciec, płatnik w 1717 r.); Jan Kępa (syn, posiadacz połowy niwki); "
            "Marcin Ćwiek (zeznający, mąż); Zofia Ćwiekowa (małżonka Marcina, zeznająca); "
            "Michał Zminda (nieboszczyk); Andrzej Boryszowski (Pan, dzierżawca kraśnicki w 1717 r.); "
            "Szymon Szankiewicz (Sławetny, Wójt Kraśnicki, nabywca); Zofia Szankiewiczowa (małżonka Szymona)"
        ),
        "kategoria": "Dekret o czapkę dla pachołka / Sprzedaż połowy niwki Żmindińskiej (wzm. 1717)",
        "opis_sprawy": (
            "1) Dokończenie dylacji Piaseckiego vs Garczyński. "
            "2) Dekret Niewiernego Leyby Czapnika przeciw Uczciwemu Maciejowi Frugowi o 2 zł 10 gr za czapkę wziętą na pachołka i 20 gr za odrobotę (nakaz zapłaty w niedzielę; Frug ma prawo dochodzić długu pachołka od Wojciecha Zakowskiego). "
            "3) Feria Sexta ante Dominicam Passionis [20 III] 1744: Skrypt Marcina i Zofii Ćwieków o sprzedaży połowy niwki Żmindińskiej (druga połowa należy do Jana Kępy, po spłacie 65 zł długu nieboszczyka Michała Zmindy przez ojca Jana Kępę w 1717 r. dzierżawcy kraśnickiemu Panu Andrzejowi Boryszowskiemu) Sławetnemu Szymonowi Szankiewiczowi Wójtowi Kraśnickiemu i jego żonie Zofii (ciąg dalszy kwoty na pag. 183)."
        ),
        "kwoty_i_podatki": "2 zł 10 gr + 20 gr (czapka i odrobota); 65 zł (dług z 1717 r.)",
        "transkrypcja": (
            "182v\n"
            "wzięli ludzi ażeby ich pokomplanowali według zdrowey uwagi na gruncie z któremi komplanatorami maią strony stanąć do zeznania Sądowi.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Leybą Czapnikiem Aktorem a Pozwanym Uczciwym Macieiem Frugą oto ratione złotych dwóch y groszy dziesięciu za czapkę którą wziął pozwany u aktora dla pacholika służącego u niego na ten czas, także y o groszy 20 które ma aktor u pozwanego od roboty. Sąd nakazuie ażeby pozwany oddał w niedzielę przyszłą aktorowi za czapkę y odroboty iako się między sobą ugodzili, pozwany zaś ma wolne prawo z Woyciechem Zakowskim o teyże dług co winien pacholikowi.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Passionis proxima Anno Domini 1744.\n"
            "My niżey na podpisie wyrażeni znamy skryptem naszym iż się dostawszy się niwka Żmindińska na dwie części podzielona Janowi Kępie połowa, a nam niżey wyrażonym Ćwiekom małżonkom druga połowa, na którą niwkę zapłacił długu nieboszczyka Michała Zmindy nieboszczykowi Panu Andrzeiowi Boryszowskiemu dzierżawcy kraśnickiemu w roku 1717 złotych sześćdziesiąt y pięć o którym długu wiadomi są po dziś dzień tak wiele ludzi iako nieboszczyk Jan Kępa ociec nasz zapłacił. Więc my teraz potrzebni pieniędzy tę połowę niwki przedaiemy Sławetnemu Panu Szymonowi Szankiewiczowi Wóytowi Kraśnickiemu takowym..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "375",
        "pagina": "pag. 183",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Marcin Ćwiek (zeznający); Zofia Ćwiekowa (małżonka Marcina, zeznająca); "
            "Szymon Szankiewicz (Sławetny, Wójt, nabywca); Zofia Szankiewiczowa (małżonka Szymona, nabywczyni); "
            "Augustyn Piasecki (Uczciwy, strona komplanacji); Maryanna Bartoszkówna [Bartoszka] (małżonka Augustyna, z domu Bartoszków); "
            "Jan Garczyński (Uczciwy, strona komplanacji); Gertruda Garczyńska (primo voto Sebastianowa Bartoszkowa, małżonka Jana); "
            "Sebastian Bartoszek (nieboszczyk, pierwszy mąż Gertrudy); Sześcioro dziatek Bartoszkowych (zmarłych)"
        ),
        "kategoria": "Dokończenie sprzedaży niwki Żmindińskiej / Komplanacja o ćwierć pola Bartoszkowską",
        "opis_sprawy": (
            "1) Dokończenie sprzedaży połowy niwki Żmindińskiej Sławetnemu Szymonowi Szankiewiczowi i Zofii za 32 zł 15 gr (podpisy krzyżami: Marcin Ćwiek +, Zofia Ćwiekowa +). "
            "2) Początek komplanacji między Uczciwym Augustynem Piaseckim i Maryanną z rodu Bartoszkową a Uczciwym Janem Garczyńskim i Gertrudą (primo voto za Sebastianem Bartoszkiem) o ćwierć pola zwaną Bartoszkowską na Rzeczycy (należącą do dwojga dzieci: Sebastiana Bartoszka i Maryanny za Augustynem Piaseckim; Gertruda miała z Sebastianem sześcioro dziatek, które wszystkie pomarły, a sam Sebastian zmarł bez testamentu)."
        ),
        "kwoty_i_podatki": "32 zł 15 gr (połowa niwki Żmindińskiej)",
        "transkrypcja": (
            "183\n"
            "prawem iakośmy ią sami trzymali, od któregośmy odebrali złotych trzydzieści dwa y groszy piętnaście z których odebrania kwituiemy pomienionego Pana Szymona Szankiewicza y Zofią małżonkę iego, do którey połowy niwki ani my Ćwiekowie małżonkowie ani sukcesorowie nasi wiecznemi czasy interesować się nie powinni... kładziemy znaki krzyża świętego: Marcin Ćwiek +, Zofia Ćwiekowa +.\n"
            "Sub eodem Actu\n"
            "Między Uczciwym Augustynem Piaseckim y Maryanną z rodu Bartoszkową małżonką iego a między Uczciwym Janem Garczyńskim y Gertrudą małżonką iego z drugiey strony stała się pewna komplanacya z dekretu Urzędu Oboynego naznaczona aby sobie ludzi obydwie pomienione strony wzięli na komplanacyą... względem ćwierci pola nazwaney Bartoszkowska na Rzeczycy, która ćwierć pola należała się dwoygu dzieciom Sebastianowi Bartoszkowi y pomienioney Maryannie teraz za Augustynem Piaseckim. Na teyże ćwierci będąc na ten czas pustey y naymnieyszey rzeczy ani gnoioney ani uprawney ale od ludzi wywłóconey y chwastami różnemi zaprawioney. Tenże nieboszczyk Sebastian Bartoszek ożeniwszy się z pomienioną Gertrudą de gente... lat kilkanaście z sobą mieszkaiący spłodzili sobie dziatek sześcioro które wszystkie pomarły, y sam tenże Bartoszek bez żadnego rozporządzenia umarł, z którym to Sebastianem Bartoszkiem pomieniona Gertruda małżon..."
        ),
        "link_swa": LINK_SWA,
    },
]

merged = part14 + records_part15
out_path = "/home/ubuntu/workspace/Gen/main_data_j31_part15.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(merged, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(merged)} rekordów (skany 1-{len(merged)}).")
