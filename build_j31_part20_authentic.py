#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 20 (końcowa) Jednostki 31 (skany 476-497 z 497, pag. 233r-243r + metryka końcowa, rok 1745, atestacja 1827, mikrofilm 1959).
Łączy rekordy Partii 1-19 (#1-#475) z nowymi rekordami (#476-#497) do main_data_j31_part20.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part19.json", "r", encoding="utf-8") as f:
    part19 = json.load(f)

records_part20 = [
    {
        "nr_skanu": "476",
        "pagina": "pag. 233",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jan Szubartowski (młynarz podmłyński, pozwany); Krzysztof Grzymek (Uczciwy, aktor); Mikołaj Grzymek (Sławetny, brat Krzysztofa, protestant); "
            "Jakub Troyczak (Uczciwy, obwiniony); "
            "Icek Jarosławski (Niewierny, aktor); Kazimierzowa Tokarczykowa Wdowa (Uczciwa, pozwana); "
            "Jędrzej Strzelecki (Uczciwy, aktor); Kazimierzowa Pilaszkiewiczowa (Uczciwa, pozwana)"
        ),
        "kategoria": "Dylacja Młynarza Szubartowskiego / Protestacja Grzymka vs Troyczak / Dekrety Jarosławskiego i Strzeleckiego",
        "opis_sprawy": (
            "1) Dokończenie dekretu w sprawie Grzymka vs Jan Młynarz: z powodu słabości Krzysztofa Grzymka dylacja do piątku przyszłego, a Jan Młynarz ma mieć pieczę nad Grzymkiem i jego dobytkiem. "
            "2) Protestacja Sławetnego Mikołaja Grzymka przeciw Uczciwemu Jakubowi Troyczakowi o rozsiewanie pogłosek przed Janem Młynarzem, że protestanta na drodze publicznej zbito i na nosidłach zaniesiono. "
            "3) Sprawa Niewiernego Icka Jarosławskiego przeciw Uczciwej Kazimierzowej Tokarczykowej wdowie o 23 zł długu zaciągniętego jeszcze za życia męża (dylacja do piątku). "
            "4) Początek dekretu w sprawie Uczciwego Jędrzeja Strzeleckiego przeciw Uczciwej Kazimierzowej Pilaszkiewiczowej o okaleczenie nad okiem i na chrzciku [chrząstce?] garnkiem."
        ),
        "kwoty_i_podatki": "23 zł (dług Tokarczyków u Icka Jarosławskiego)",
        "transkrypcja": (
            "233.\n"
            "do tey sprawy y rozsądzenia się, lubo Inkwizycye są wysłuchane z obu stron dla wielkiey słabości stanąć niemoże. Zaczym Sąd daie dyllacyi do Piątku przyszłego pomimo aż się może podnieść Aktor y stanąć do sprawy. Pomienionemu zaś Janowi Młynarzowi Sąd nakazuie ażeby przez ten tydzień miał wszelką pieczą tak o pomienionym Krzysztofie Grzymku iako y o jego dobytku gdyż czeladzi nie ma aby się iego dobytek w niwecz nieobracał tudy niema bez uwagi siedzieć któremu to Janowi Młynarzowi Sąd y powtarzać nakazuie.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Mikołaj Grzymek solennie z wielkim żalem protestował się przeciw Uczciwemu Jakubowi Troyczakowi że wspomniał takie czasy y powiedział przed Janem Młynarzem że mnie protestant na drodze publiczney zbito aż mnie na nosidłach zanieśli, a protestant tego niepamięta czy mu to darował to pobicie czyli się o nie sądził o co się iterum atque iterum protestant protestuie że po gospodach protestanta publikuie y brata iego.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Ickiem Jarosławskim Aktorem sprawy a Pozwaną Uczciwą Kazimierzową Tokarczykową Wdową oto ratione długu zło: 23 które Aktor pretenduie u Aktorki y w oczy iey mówił przy sądzie żeś z nieboszczykiem mężem u mnie pożyczyła y wzięła którego długu Pozwana neguie y powiada że mi niewinna anim bratu z mężem swym u ciebie pieniądze. W tey sprawie Sąd daie dyllacyi do piątku przyszłego aby tak Aktor mógł sobie przypomnieć przy kim dawał albo też przy kim prosiła się pozwana aby iey czekał, tak y Pozwana aby się z sumnieniem reflektowała aby obrazy Pana Boga niebyło.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Die Sabbathi ante Dominicam Quadragesimam Proxima 1745\n"
            "W sprawie y Akcyi między Uczciwym Jędrzejem Strzeleckim Aktorem a Pozwaną Uczciwą Kazimierzową Pilaszkiewiczową oto ratione okaleczenia nad okiem garnkiem temu iest niedziel pięć a do tych czas jeszcze rana niezagoiona i radość [słabość?] z chrząstki [chrzcika?] oblała z bólu. A lubo to okaleczenie stało się z okazyi Aktora że on pierwey pobił syna pozwany po plecach aż siniaki miała które prezentowała przed Urzędem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "477",
        "pagina": "pag. 233v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jędrzej Strzelecki (aktor); Kazimierzowa Pilaszkiewiczowa (pozwana); "
            "Maciej Baryczek (Uczciwy, protestant); Jakub Bielecki (Uczciwy, obwiniony); "
            "Rafał Leyzorowicz (Niewierny, obywatel kraśnicki, manifestant); Feydza Saulowa Wigdorowiczowa (Niewierna, obywatelka kraśnicka, obwiniona); "
            "Szymon Marszałek (Zacnie Sławetny, Wójt kraśnicki); Imć Pan Kamiński (Administrator klucza kraśnickiego)"
        ),
        "kategoria": "Dekret Strzeleckiego vs Pilaszkiewiczowa / Protestacja Baryczka o poszczucie psami / Manifestacja Rafała Leyzorowicza",
        "opis_sprawy": (
            "1) Dokończenie dekretu Strzeleckiego vs Pilaszkiewiczowa (pozwana za uderzenie garnkiem w głowę i zranienie nad okiem ma dać aktorowi 5 zł i siedzieć w więzieniu do zapłaty lub zaręczenia). "
            "2) Protestacja Uczciwego Macieja Baryczka przeciw Uczciwemu Jakubowi Bieleckiemu o poszczucie przechodzącego koło domu dwoma psami i żoną, które pogryzły mu rękę lewą w palcach i na dłoni. "
            "3) Manifestacja Niewiernego Rafała Leyzorowicza przeciw Niewiernej Feydzy Saulowej Wigdorowiczowej o publiczne zniesławienie go w domu wójta Szymona Marszałka w obecności administratora Kamińskiego i wielu szlachty („tyś iest niepoczciwy y z dziada niepoczciwy, móy syn niepóydzie do sądów kommissarskich Zamku Zamoyskiego”)."
        ),
        "kwoty_i_podatki": "5 zł (odszkodowanie dla Strzeleckiego)",
        "transkrypcja": (
            "233v\n"
            "pobicie powinna się była skarżyć a które pobicie syna wszakże miała by to nagrodę, a że zaś tak sobie upornie postąpiła że bez żadney uwagi garnkiem w głowę gołą uderzyła y uraniła nad okiem a broń Boże było w oczy uderzyć to by na wieki była oślepiła. Więc za to okaleczenie Sąd nakazuie aby Pozwana dała Aktorowi złotych pięć y do więzienia ma iść z którego dotąd niewynidzie poko Aktorowi złotych pięciu nieodda albo się niezaręczy iako uspokoi.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciej Baryczek solennie się z wielkim żalem protestował przeciw Uczciwemu Jakubowi Bieleckiemu który maiąc sobakę sczenną y wiedząc dobrze że się lud przechodzi we dnie y w nocy. Zaczym protestant idąc około tego domu tegoż pomienionego Jakuba Bieleckiego poszczuł Baryczka żoną y dwiema psy poszczwali, temuż protestantowi uczyniła dziur w ręce lewey po palcach y po ręce na wierzchu dziur pięć na spodzie ręki dziur dwie między temi dwiema dziurami w samey dłoni iedna głęboko przeżarta y druga na członek o co y powtóre tenże obdukant protestuie się.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Dominicam Quadragesimam Proxima Anno Dni 1745\n"
            "Przed Urzędem y Aktami Wójtowskiemi y Ławniczemi Kraśnickiemi osobiście stanąwszy Niewierny Rafał Leyzorowicz Obywatel Kraśnicki solennie z wielkim żalem manifestował się przeciw Niewierney Feydzy Saulowey Wigdorowiczowey Obywatelce Kraśnickiey iż ona zapomniawszy boiaźni Bożey y miłości bliźniego manifestantowi publice w oczy w dzień niedzielny w domu Zacnie Sławetnego Szymona Marszałka Wójta Kraśnickiego przy bytności Jmci Pana Kamińskiego Administratora klucza kraśnickiego y przy bytności szlachty tak wielu na ten czas u Jmci Pana Kamińskiego będących tudzież przy bytności mężów urzędnych niepoczciwość zadała mówiąc żeś iest niepoczciwy y z dziada niepoczciwy móy syn niepóydzie do sądów kommissarskich Zamku Zamoyskiego, to y powtórnie idąc przez Miasto za Jmć Panem Kamińskim y przy szlachcie powtórnie tę samę niepoczciwość zadała..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "478",
        "pagina": "pag. 234",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Rafał Leyzorowicz (manifestant); Feydza Saulowa Wigdorowiczowa (obwiniona); "
            "Maciej Fruga (Uczciwy, winiarz); Berek Markowicz (Niewierny, obywatel kraśnicki); "
            "Wielmożny Imć Pan Blumberg [Blumdorf?] (Marszałek Sądów Komisarskich Zamku Zamoyskiego); "
            "Imć Pan Kamiński (Administrator klucza kraśnickiego); Szymon Marszałek (Sławetny, Wójt); Antoni Petrykowski (Sławetny, Burmistrz); "
            "Mordka Abramowicz (Arendarz); Mosiek Herszkowicz (komisarz żydowski)"
        ),
        "kategoria": "Sąd kompromisowy W. Imć Pana Blumberga w sprawie Macieja Frugi z Berkiem Markowiczem",
        "opis_sprawy": (
            "1) Zakończenie manifestacji Rafała Leyzorowicza. "
            "2) Rozstrzygnięcie sprawy winiarskiej między Uczciwym Maciejem Frugą a Niewiernym Berkiem Markowiczem: Fruga suplikował do Marszałka Sądów Komisarskich Zamku Zamoyskiego W. Imć Pana Blumberga [Blumdorfa?], skarżąc się na uprzedni kompromis (z udziałem wójta Sz. Marszałka, burmistrza A. Petrykowskiego, arendarza Mordki Abramowicza i Mośka Herszkowicza). Po zjeździe Blumberga do Kraśnika i inkwizycji winiarzy (chrześcijan i Żydów) zatwierdzono punkty kompromisu i nakazano Frudze przysiąc na oddanie 2 korców i 1 ćwierci słodu piwnego Berkowi (po czym Berek może upominać się tylko o 2 korce jęczmienia)."
        ),
        "kwoty_i_podatki": "4 korce i 1 ćwierć (zakład); 2 korce i 1 ćwierć słodu jęczmiennego",
        "transkrypcja": (
            "234.\n"
            "...o tęże niepoczciwość zadanie Manifestant iterum atque iterum manifestuie się.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Tertia post Dominicam Quadragesimam Proxima Anno Dni 1745\n"
            "W sprawie swoiey którą ma Uczciwy Maciej Fruga z Niewiernym Berkiem Markowiczem Obywatelem Kraśnickim supplikował do W. Imci Pana Blumberga [Blumdorfa?] Marszałka Sądów Kommissarskich Zamku Zamoyskiego że iest ukrzywdzony Sądem kommissyonalnym na który byli destynowani z woli Imci Pana Kamińskiego Administratora klucza kraśnickiego sławetni mężowie Szymon Marszałek Wójt i Antoni Petrykowski Burmistrz. Z swey zaś strony pomieniony Berek Markowicz przybrał sobie na tenże kompromis Mordkę Abramowicza Arendarza y Mośka Herszkowicza którzy przesłuchawszy między stronami pretensye kompromissem opisali. A że zaś w tey sprawie zaszła powtórna rekwizycyia W. Imci Pana Blumberga do Imci Pana Kamińskiego aby zjechawszy do Kraśnika z całym Urzędem rozsądził tę sprawę według słuszności. Co uczyniwszy powtórną inkwizycyą z winiarzów tak katolików iako y Żydów którzy na wydawkę robią iako y Maciej Fruga na wydawkę robił ciż winiarze to zeznali że podpisaną y do bryły spusty oddaiemy, a gdy się nam gorzałka nieuda to musimy dodawać albo za spusty płacić. Więc my to zeznanie wyrozumiawszy y w kompromisie punkta zrewidowawszy tenże kompromis we wszystkim approbuiemy krom piątego punktu że sobie Berek zakłada korcy cztery y ćwierć iedną, a Maciej Fruga powiada żem dał Berkowi słodu jęczmiennego korcy dwa y ćwierć iedną, których Berek neguie mówiąc żem niewziął. Więc nakazuiemy Maciejowi Frudze aby przysiągł iako dał słodu piwnego Berkowi korcy dwa y ćwierć iedną a po wykonaney przysiędze nie ma się iuż Berek upominać u Frugi tylko o dwa korca jęczmienia y o to co między sobą w kompromissie naznaczono.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "479",
        "pagina": "pag. 234v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Ksiądz Proboszcz Kraśnicki (W. Imć, pokrzywdzony); Imć Ksiądz Józef Pałkowski (Przeor Konwentu Kraśnickiego, skarżący); "
            "Wielmożny Imć Pan Blumberg (Marszałek Sądów Komisarskich); Imć Pan Kamiński (Administrator klucza kraśnickiego); Szymon Marszałek (Wójt); Starsi Synagogi Kraśnickiej; "
            "Czarna Żydówka (obwiniona); Itusia Żydówka (obwiniona); Gorayski Rzeźnik (Niewierny, obwiniony); Chłopiec klasztorny (kradnący)"
        ),
        "kategoria": "Dekret Imć Pana Blumberga i Wójta z Starszymi Synagogi o kradzież czerwonych złotych i krzyżyka diamentowego Księdza Proboszcza",
        "opis_sprawy": (
            "Sąd mieszany (W. Imć Pan Blumberg marszałek sądów komisarskich, Imć Pan Kamiński administrator, wójt Szymon Marszałek i Starsi Synagogi Kraśnickiej) rozpatrzył skargę przeora ks. Józefa Pałkowskiego w imieniu W. Imć Księdza Proboszcza Kraśnickiego przeciw Żydówkom Czarnej i Itusi oraz rzeźnikowi Gorayskiemu o przyjmowanie od chłopca klasztornego skradzionych proboszczowi 4 czerwonych złotych (u Czarnej 2, u Itusi 1, u Gorayskiego 1 — odebrany) oraz diamentami sadzonego krzyżyka. Sąd nakazał Czarnej oddać 1 czerwony złoty i 4 grzywny sądowi, Itusi 9 zł i 2 grzywny sądowi, Gorayskiemu 2 grzywny i 1 dzień w kunie przy bożnicy, a Żydówkom przysiąc w bożnicy na rodał, że o kradzieży i krzyżyku nie wiedziały."
        ),
        "kwoty_i_podatki": "4 czerwone złote + diamentowy krzyżyk (przedmiot kradzieży); Czarna: 1 czerwony zł + 4 grzywny; Itusia: 9 zł + 2 grzywny; Gorayski: 2 grzywny",
        "transkrypcja": (
            "234v\n"
            "W zachodzącey sprawie ratione szkody klasztorney od W. Imci Księdza Proboszcza Kraśnickiego do Wiel. Imci Pana Blumberga Marszałka Sądów Kommissarskich Zamku Zamoyskiego który listownie uprasza Imć Pana Kamińskiego Administratora klucza kraśnickiego aby po wysłuchaney Inkwizycyi uczynił do sprawiedliwości na kogo co pokaże uczynić. Na którą sprawę zjechawszy do Kraśnika zasiadłszy z Sławetnym Wójtem kraśnickim y Starszemi Synagogi kraśnickiey wniesioną skargę przez Imci Księdza Pałkowskiego Przeora Konwentu Kraśnickiego przeciwko Żydówkom dwiema to iest przeciw Czarney y Itusi y Gorayskiemu Rzeźnikowi o trzy [cztery] Czerwone Złote u Czarney... które Imć Księdzu Proboszczowi ukradłszy pomieniony chłopiec u Czarney czerwonych złotych dwa u Itusi ieden, Gorayskiemu tenże chłopiec pożyczył iednego Czerwonego Złotego którego iest odebrany, na które to żydówki pokazało się iako y same przyznały że iedno trunkiem a druga y pieniędzmi tenże chłopiec wybrał, które to żydówki takową exkuzę dały żeśmy my nie wiedziały to powiedział że to ma za zasługi od Imci Księdza Proboszcza a do tego że w dzień biały y przy klasztornych ludziach nie kryiomo o czym wiedzieli klasztorni słudzy. A że zaś przy tych Czerwonych Złotych ukradziono Imci Księdzu Proboszczowi Krzyżyk dyamentami sadzony zastawny, o który krzyżyk Imć Ksiądz Pałkowski wnosi skargę że gdzie się iedno pokazało tam y krzyżyk może być o któren krzyżyk te żydówki będąc pytane odpowiedziały żeśmy ani kupiły ani widziały y tych pieniędzy to byśmy niezmieniały gdyby był nie publice przy klasztornych sługach niezmieniał. Sąd między stronami wniesioną skargę wyrozumiawszy nakazuie sądem swoim lubo by się należało ażeby te żydówki przez połowę traciły na tych Czerwonych Złotych oddały Imci Księdzu Proboszczowi to iest Czarna aby dała Czerwony Złoty ieden, Itusia aby dała Zło: 9, drugiey zaś połowy ma rekwirować Imć Ksiądz Proboszcz na sługach klasztornych ponieważ widzieli a niedonieśli. Tymże żydówkom nakazuie Sąd aby Jurament wykonały w Bożnicy na Rodale według roty w zakonie opisaney iako niewiedziały o tych Czerwonych Złotych że są skradzione Imci Proboszczowi ani krzyżyka niekupowały ani go widziały ani wiedzą o takowym kto by go kupił. Zabiegaiąc zaś podobnym okazyom aby ostrożnieysze były na dalsze czasy więc dla lepszey pamięci za tę winę co zmieniały Czerwone Złote Czarna ma dać Sądowi Grzywien 4 Itusia Grzywien 2..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "480",
        "pagina": "pag. 235",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Gorayski Rzeźnik (pozwany); Czarna Żydówka; Itusia Żydówka; Imć Pan Blumberg (Marszałek Sądów Komisarskich); "
            "M. S. Kamiński (Administrator); X. J. Pałkowski (Przeor Konwentu Kraśnickiego); "
            "Jan Cielej (Uczciwy, aktor); Herszko Baran (Niewierny, rzeźnik, pozwany); "
            "Wojciech Nowicki (pracowity, z Goliszowa? ze wsi, aktor); Maciej Wilczyński (Uczciwy, pozwany) z córką"
        ),
        "kategoria": "Podpisy pod dekretem (Kamiński, X. Pałkowski) / Dekret Cieleja vs Herszko Baran / Sprawa Nowickiego vs Wilczyński",
        "opis_sprawy": (
            "1) Dokończenie dekretu Imć Pana Blumberga: Gorayski za pożyczenie czerwonego złotego od chłopca ma dać 2 grzywny i dzień siedzieć w kunie przy bożnicy; podpisy własnoręczne `M. S. Kamiński`, `X. J. Pałkowski` oraz pokwitowanie z odbioru od Żydówek i Gorayskiego. "
            "2) Dekret w sprawie Uczciwego Jana Cieleja przeciw Niewiernemu Herszkowi Baranowi rzeźnikowi o 7 talarów bitych (Herszko produkował rejestry mięsa na 76 zł, a aktor przyznał tylko 5 zł 15 gr; sąd nakazał Herszkowi przysiąc samo trzec z dwoma godnymi ludźmi w bożnicy na rodał; po przysiędze 26 zł do rozrachowania). "
            "3) Dekret w sprawie pracowitego Wojciecha Nowickiego przeciw Uczciwemu Maciejowi Wilczyńskiemu o odejście ze służby córki pozwanego (sąd oddala pretensję, bo córka odeszła z głodu bez opowiedzi, ale za wymyślanie i porwanie starych nart/suchej? na aktora ma dać sądowi 1 grzywnę i przeprosić)."
        ),
        "kwoty_i_podatki": "2 grzywny (Gorayski); 7 talarów bitych vs 76 zł mięsem (26 zł po przysiędze); 1 grzywna sądowi (Wilczyński)",
        "transkrypcja": (
            "235.\n"
            "Gorayski grzywien dwie y dzień ma siedzieć w kunie przy Bożnicy za tę winę że będąc rzeźnikiem klasztornym ważył się pożyczać Czerwonego Złotego u chłopca Imci Księdza Proboszcza y znać niedał które pieniądze tak Imci Księdzu Proboszczowi co instrans to żydówki iako maią oddać tak y Sądowi grzywny. Na ten Dekret zasiadaiąc y decyduiąc z Dyspozycyi W. Imci Pana Blumberga Marszałka Sądów Kommissarskich Zamku Zamoyskiego podpisuię się M. S. Kamiński. Według Dekretu nakazanego oddały pomienione Żydówki zadość iako y Gorayski czego iako odebrał podpisuię się X. J. Pałkowski mpp.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta ante Dominicam Reminiscere Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Uczciwym Janem Cielejem Aktorem sprawy a Pozwanym Niewiernym Herszkiem Rzeźnikiem oto ratione siedmiu talarów bitych które wziął pożyczanym sposobem Pozwany od Aktora temu iuż iest półtrzecia roku na te siedm talerów bitych pozwany regestrzyki produkował że przez ten czas wydał mięsem złotych siedmdziesiąt sześć czego Aktor neguie mówiąc żem tego niebrał tak wiele na to mu przyznał tylko zło: 5 y gr 15. Sąd między stronami sprawy wyrozumiawszy nakazuie żeby ten Herszek przysiągł samo trzec z godnemi ludźmi dwiema tacto w Bożnicy na Rodale według roty w zakonie opisaney iako prawdziwie to wydał pozwanemu co regestrzykami produkował iak się nic nieprzypisał którą przysięgę ma wykonać dnia iutrzeyszego, iednak lubo przysięgę wykona to zło: 26 powinny będą rachowane zapisawszy których niema oddawać Jan Cielej Pozwanemu y kartę oddać którą ma daną Aktor od Pozwanego na siedm talerów bitych.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Reminiscere Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między pracowitym Wojciechem Nowickim gościnnym z Pasieki Aktorem a Pozwanym Uczciwym Maciejem Wilczyńskim oto ratione córki pozwanego którą dał na służbę do Aktora od którego uciekła swey woli bez opowiedzi do oyca poszła niemaiąc racyi słuszney do odprawy bez opowiedni tylko pozwany powiada że iako by głodu poczęła zażywać że razu iednego dawano a po tym głodem poczęli morzyć. Sąd między stronami zważywszy nakazuie ponieważ pozwanego córka niemaiąc słuszney racyi uszła oddana na więc ma Aktorowi wrócić skotem [szkodę?] y kosztem próżno, zaś że pozwany z Aktorem nierozmówiwszy się czy prawda czy nie tako by zły gęstem mówił y niewypravił nazad na służbę córkę do Aktora więc ma dać Sądowi za tę parę grzywnę iednę y Aktora przeprosić.\n"
            "Sub Eodem Actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "481",
        "pagina": "pag. 235v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Maciej Paździyk [Paździk?] (Uczciwy, aktor); Jakub Bielecki (Uczciwy, pozwany) z pasierbami; "
            "Bartłomiej Rzadkowski (Uczciwy, rękomitant); Kazimierz Łysak (Uczciwy, rękomitant); Adam (czeladnik Jana Szubartowskiego); "
            "Wojciech Żakowski (Uczciwy, instancyonujący); Jan Gurski (1mus Testis); Jan Morel (obwiniony) z żoną i synem"
        ),
        "kategoria": "Dekret Paździka vs Bielecki (poszczucie psami) / Rękojmia za Adama / Inkwizycja Żakowskiego vs Morel",
        "opis_sprawy": (
            "1) Dekret w sprawie Uczciwego Macieja Paździka przeciw Uczciwemu Jakubowi Bieleckiemu o pogryzienie przez psy koło młyna (Bielecki twierdził, że aktor uderzył psa workiem żyta; sąd nakazał aktorowi przysiąc na dwa punkty, a potem pozwany ma mu dać 14 zł za cierpliwość i cyrulikowi). "
            "2) Wpis dotyczący rękomitantów Bartłomieja Rzadkowskiego i Kazimierza Łysaka, którzy nie stawili na termin Adama czeladnika Jana Szubartowskiego (nakazano im siedzieć w więzieniu do zaręczenia czterema sąsiadami, że go stawią na poniedziałek). "
            "3) Inkwizycja z instancji Uczciwego Wojciecha Żakowskiego przeciw Janowi Morelowi (1mus Testis Jan Gurski zeznał o spotkaniu pod Bramą, wołaniu o chleb, rzuceniu kamieniem przez Morelową i uderzeniu w piersi przez Morela i dwóch synów)."
        ),
        "kwoty_i_podatki": "14 zł (za cierpliwość i dla cyrulika)",
        "transkrypcja": (
            "235v\n"
            "W sprawie y Akcyi między Uczciwym Maciejem Paździykiem Aktorem sprawy a Pozwanym Uczciwym Jakubem Bieleckim oto ratione okaleczenia w rękę idącego na drodze w dzień sobotni ku wieczorowi około młyna w który dzień był na sądzie śmiecia y kazał Aktor powiada żem się odegnał worek na głowę y wtym psy dwa małe wypadłszy z pozwanego chałupy po Aktor powiadał żem założył worek żyłowy y broniłem się im, przybiegłszy sobaka z pod ławy tak prędko przybiegłszy y uchwyciła za rękę któremu w ręce uczyniła dziur ośm. A dlatego powiada Aktor żeby psy niewadziły były rzucić go gdyby byli niesczwali pasierbowie Pozwanego, Pozwany zaś powiada żeby były psy niemyśliły szczekać na niego ale on worek weźmiwszy żyłowy w psy się ku nimi psy straszył. Sąd między stronami sprawy wyrozumiawszy a ponieważ Aktor świadectwa niema iako workiem psów niestraszył ani się z niemi drażnił więc Aktorowi Sąd nakazuie Aktorowi aby przysiągł w przyszły Poniedziałek na dwa punkta pierwszy punkt iako psów niestraszył ani drażnił drugi punkt iako go temi psami pasierbowie Pozwanego sczowali mówiąc iu iu po wykonaney przysiędze ma dać Pozwany Aktorowi za iego cierpliwość koszt omieszkanie y na cerulika złotych czternaście.\n"
            "Sub Eodem Actu\n"
            "A ponieważ Uczciwi Bartłomiej Rzadkowski y Kazimierz Łysak wyręczyli z więzienia Adama Czeladnika Uczciwego Jana Szubartowskiego y mieli go stawić według rozkazu urzędnego na dzień dzisieyszy którego Sąd niema żadney racyi według opisania się za rękomitantów na Sąd niestawili. Więc Sąd tymże Rękomitantom nakazuie aby w więzieniu zasiedli y poko z więzienia wychodzić niemaią poko się niezaręczą czterema sąsiadami iako go powinni będą stawić na Poniedziałek do sprawy y sami stanąć pod temi terminami bez pozwu.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Reminiscere Proxima Anno Dni 1745\n"
            "Na Instancyą Uczciwego Wojciecha Żakowskiego wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Jan Gurski Żołnierz zeznał iż idąc ia z miasta żem widział że Jan Morel szedł ku Bramie z żoną a za niemi szedł Żakowski a wołał odday mi chleb w tym Morelowa pochwyciła kamień y uderzyła go w piersi przybiegłszy Morel y z synem pochwy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "482",
        "pagina": "pag. 236",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jan Morel (Sławetny, aktor) z małżonką i córką; Wojciech Żakowski (Uczciwy, pozwany); "
            "Krzysztof Grzymek (Uczciwy, aktor); Jan Szubartowski (Uczciwy, młynarz podmłyński, pozwany); Adam (czeladnik młynarski, pozwany); Tomasz Kępka (szwagier K. Grzymka, wzm.)"
        ),
        "kategoria": "Dekret Morela vs Żakowski (o chleb i wyzywanie) / Początek wielkiego dekretu Grzymka vs Szubartowski",
        "opis_sprawy": (
            "1) Dokończenie zeznań J. Gurskiego i dekret w sprawie Sławetnego Jana Morela przeciw Uczciwemu Wojciechowi Żakowskiemu: sąd ukarał Morela (2 grzywny pozwanemu, 1 grzywnę sądowi za pobicie zamiast skargi do sądu) oraz Żakowskiego (3 grzywny aktorowi, 1 grzywnę sądowi i przeprosiny w domu Morela za publiczne wyzywanie od złodzieja, gdyż spór o bochenek chleba do szycia/wypieku w cechu nie był złodziejstwem). "
            "2) Początek wielkiego dekretu w sprawie Uczciwego Krzysztofa Grzymka przeciw Uczciwemu Janowi Szubartowskiemu i jego czeladnikowi Adamowi o krwawe pobicie najpierw na gospodzie (gdzie Tomasz Kępka ujął się za szwagrem), a potem na drodze publicznej (dokończenie na #483)."
        ),
        "kwoty_i_podatki": "Morel: 2 grzywny + 1 grzywna; Żakowski: 3 grzywny + 1 grzywna + oddanie bochenka chleba",
        "transkrypcja": (
            "236.\n"
            "o ziemię uderzyli y za czuprynę y obydwa bili targali.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Janem Morelem Aktorem sprawy a Pozwanym Uczciwym Wojciechem Żakowskim oto ratione złodzieystwa po kilka razy zadania Aktorowi y Małżonce któren to hałas stał się między niemi o chleb bochna któren był posłał pozwany Aktorowi przy przedaży po który chleb posyłał pozwany córkę swoię w dom Aktora któremu tego chleba nieoddano, do tych czas Sąd między stronami sprawy wyrozumiawszy nakazuie a lubo się zeznało na Pozwanego że wołał na Aktora ty złodzieiu, o które zadanie złodzieystwa powinien się był skarżyć przed Sądem na niego a nie bić samo trzec pozwanego y za czuprynę nie włożyć, za którą parę Sąd nakazuie Aktorowi aby dał Pozwanemu grzywien dwie y Sądowi grzywnę iednę, Pozwany zaś że się ważył nieraz ale po kilka razy na gospodzie y na ulicy wołać na Aktora ty złodzieiu a niewielka rzecz że mu butki chleba do razu nieoddał y to się był powinien skarżyć w cechu kiedy oddać niechciał a złodzieystwa niewywoływać gdyż mu go niekradł ale sam przy przedaży przyniósł, za które wołanie ma dać pozwany aktorowi grzywien trzy y Sądowi grzywnę iednę y więzieniu siedzieć poko nieuspokoi stronę y Sąd o co zaś wielka rzecz o zadanie złodzieystwa ile rzemieślnikowi więc Sąd nakazuie pozwanemu aby Aktora przeprosił ludźmi godnemi w domu iego. Aktorowi także Sąd przykazuie aby takową butę chleba oddał pozwanemu iaką mu dał pozwany.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Krzysztofem Grzymkiem Aktorem sprawy a Pozwanym Uczciwym Janem Szubartowskim y Adamem Czeladnikiem iego oto ratione pobicia Aktora iako obdukcya świadczy które pobicie według świadectwa stało się na gospodzie z okazyi Aktora że słowami beształ Pozwanego, których słów pozwany niecierpiwszy porwał się do garca y piwo wylał nań chcąc garcem uderzyć tegoż Aktora, za którym pomierzeniem się garcem skoczywszy Tomasz Kępka y zaraz uchwycił Pozwanego za czuprynę przy tymże Kępce pomywszy się tak wiele darli pozwanego za czuprynę y czeladnika iego, tenże pozwany wykradłszy się z czeladnikiem swoim z między nich uciekli. Po małej chwili przyszli z kijmi na tęż gospodę, pozwany po kilka razy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "483",
        "pagina": "pag. 236v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Krzysztof Grzymek (aktor); Jan Szubartowski (młynarz podmłyński, pozwany); Adam (czeladnik młynarski, pozwany); "
            "Tomasz Kępka (szwagier aktora, wzm.); Tomasz Potokowicz (właściciel domu, wzm.); "
            "Sąd Radziecki (apelacja)"
        ),
        "kategoria": "Dokończenie dekretu Grzymka vs Szubartowski (30 grzywien + 10 grzywien; apelacja do Sądu Radzieckiego)",
        "opis_sprawy": (
            "Dokończenie dekretu Krzysztofa Grzymka przeciw Janowi Szubartowskiemu i czeladnikowi Adamowi: za zasadzkę nocną z kijami pod kościołem parafialnym, pobicie Tomasza Kępki oraz ściganie Grzymka pod stodołę i pod dom Potokowicza sąd skazał Szubartowskiego na 30 grzywien dla aktora, 10 grzywien dla sądu i tydzień więzienia, a czeladnika Adama na 10 grzywien dla aktora, 4 grzywny dla sądu i 3 dni więzienia. Strona pozwana nie kontentowała się dekretem i apelowała do Sądu Radzieckiego."
        ),
        "kwoty_i_podatki": "Szubartowski: 30 grzywien (aktorowi) + 10 grzywien (sądowi); Adam: 10 grzywien (aktorowi) + 4 grzywny (sądowi)",
        "transkrypcja": (
            "236v\n"
            "żeby wybiegał wpadał a za każdym razem to po iednemu kijem uderzał w którym razie uderzył Aktora w rękę któren od sąsiadów do tych czas nic a nic nierobi. Tenże pozwany tym się niekontentuiąc że iuż na gospodzie kijem dobrze kilku potłukł idącemu Aktorowi z miasta z Tomaszem Kępką z szwagrem swoim y z żoną swoią, tenże pozwany y z swoim czeladnikiem Orymkę [w Rynku?] pomienieni na drodze w nocy pod kościołem parafialney zasadzili się kijmi Aktora stłukli y Tomasza Kępkę któren niebędąc pijanym z razami uciekł gwałtu wołaiąc za którym zrazu młynarz y z czeladnikiem swoim pognali się, a tym czasem Aktor też ledwo niedaleko z tego mieysca uszedłszy układał się pod stodołą którego szukali y do domu Potokowicza kijmi we drzwi kołatali rozumieiąc że Aktor tam uszedł, w tym razie Tomaszową Kępczyną dostała uderzyć czeladnik raz kijem mówiąc pozwany niekazał bić więcey mówiąc day iey pokój co ci winna. Temuż Aktorowi w tym razie na drodze razy pozadawali po rękach bokach y plecach iako są teraz zapisane. Sąd między stronami sprawy wyrozumiawszy y Inkwizycye przesłuchane zważywszy a lubo okazyia wszczęta się z Aktora na gospodzie to się był powinien pozwany na niego skarżyć, a niemścić się kijmi ludzi naraziwszy y Aktorowi, tudzież na drodze publiczney niezastępować ani gwałtu pod czas nocy nieczynić przeciw prawu iż takowy gwałtownik powinien by być śmiercią karany. Za którą lekkomyślność y zastępowanie na drodze za cierpliwość omieszkanie w gospodarstwie y koszta ma dać Pozwany Aktorowi Grzywien Trzydzieści, y Sądowi Grzywien Dziesięć, Czeladnik zaś że był motorem do większey zwadki gdyż kijów gospodarzowi dodawał y na drodze zastępował za to ma dać Aktorowi Grzywien dziesięć y Sądowi cztery w więzieniu ma siedzieć Pozwany tydzień po łow [połowę?] stronie y sądowi y Czeladnik trzy dni. Po uczynieniu zadość w grzywnach Aktorowi y Sądowi tudzież y po odsiedzeniu więzienia maią Aktora przeprosić. Tymże Dekretem Pozwana strona nie kontentowała się zaappellowała do Sądu Radzieckiego."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "484",
        "pagina": "pag. 237",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Antoni Tokarczyk (Uczciwy, aktor); Janowa Tokarczykowa (Uczciwa, pozwana); "
            "Mikołaj Truskawka (nieboszczyk); Maciej Laroszowicz (Sławetny, taksator); Jan Ćwik (Uczciwy, taksator); Wojciech Kozos (Uczciwy, taksator); Tomasz Młynarczyk (Uczciwy, taksator); "
            "Wojciech Buś (Uczciwy, aktor); Maciej Wilczyński (Uczciwy, pozwany); Szymon Truskawka (nieboszczyk, ojciec Maryanny); Maryanna Wilczyńska (żona Macieja, córka Szymona Truskawki); Matka Macieja Wilczyńskiego (wzm.)"
        ),
        "kategoria": "Dekret Tokarczyka vs Tokarczykowa o kopaninę / Taksa gruntów po M. Truskawce / Spór Busia vs Wilczyński o dziedzictwo Truskawców",
        "opis_sprawy": (
            "1) Dekret w sprawie Uczciwego Antoniego Tokarczyka przeciw Uczciwej Janowej Tokarczykowej o 8 staiek kopaniny i siewu: sąd nakazał pozwanej zostawić 3 staika, za pracę żniwną i kopaninę aktor ma dać 1 zł 21 gr (a po resztę ma upominać się u chłopa, który zasiewał). "
            "2) Taksa gruntów pozostałych po nieboszczyku Mikołaju Truskawce przez Sławetnego Macieja Laroszowicza oraz Uczciwych Jana Ćwika, Wojciecha Kozosa i Tomasza Młynarczyka: ćwierć pola Truskawińskiego zarośniętego bez nawozu (16 zł) i niwka na Długim? przy ćwierci (20 zł). "
            "3) Początek dekretu w sprawie Uczciwego Wojciecha Busia przeciw Uczciwemu Maciejowi Wilczyńskiemu o 20 zł długu zapłaconego Żydom za nieboszczyka Szymona Truskawkę oraz 11 zł 15 gr za Mikołaja Truskawkę i podział gruntów (ogród Hawryłkowski i 5 zagonów)."
        ),
        "kwoty_i_podatki": "1 zł 21 gr (Tokarczyk); taksa: 16 zł + 20 zł = 36 zł; 20 zł + 11 zł 15 gr + 8 zł 15 gr (spadek Truskawców)",
        "transkrypcja": (
            "237.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabbathi ante Dominicam Oculi Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Uczciwym Antonim Tokarczykiem Aktorem a Pozwaną Uczciwą Janową Tokarczykową oto ratione złotych pięciu winy y kopaniny ośmiorga staiek które Aktor wykopał y iuż na tey kopaninie dwa roki siał w tych zaś złotych pięciu siał staie roli w nawozie. Sąd między stronami sprawy wyrozumiawszy nakazuie pozwany ażeby Aktorowi zło: trzech [przekreślone] puściła staie roli nie domówią na którey [zasiał?] Aktor niepowinien iey będzie dać czynszu ani podatku przykładać się ponieważ unicy ma Aktor ieszcze złotych 12, a dwa złotych potrąca za staie iedno które siał w roku przeszłym. Te zaś kopaninę ma Aktor ieszcze rok ieden zasiać o którey kopaninie niema upominać pozwany Aktorowi o żadną zapłatę ponieważ za pracę wyimie y zasiewa z którey kopaniny ma dać Aktor pozwaney nie więcey groszy 21 z łęki [?] zimowey Tokarczykowa gr 30 tęże pozwany ażeby dała reszty zaś ma się upominać u chłopa który tam zasiewał.\n"
            "Sub Eodem Actu\n"
            "Taxa gruntów pozostałych po nieboszczyku Mikołaiu Truskawce: Ćwierć pola Truskawińskiego która zarosła y bez nawozu otaxowana tylko za świadcze [dobre?] złotych szesnaście, niwka na Strony [Długim?] tylko iest staika ćwierci złotych dwadzieścia. Na którey taxie byli Sławetny Maciej Laroszowicz Uczciwi Jan Ćwik Wojciech Kozos y Tomasz Młynarczyk.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Wojciechem Busiem Aktorem a Pozwanym Uczciwym Maciejem Wilczyńskim oto ratione długu złotych dwudziestu [dwadzieścia] Żydom po nieboszczyku Szymonie Truskawce oycu nieboszczyków Szymona y Mikołaia Truskawców y Maryanny Wilczyńskiey małżonki które dług wypłacił Szymon Truskawka złotych ośm y groszy piętnaście. Item długu tenże Szymon Truskawka zapłacił za Mikołaia brata swego złotych iedenaście y groszy piętnaście także y ratione pozostałych gruntów po Mikołaiu Truskawce legowanych te które grunta szacowali sąsiedzi iako to ćwierć pola Truskawińskiego która bez nawozu y zarosła złotych 16. Niwkę staie pięciu zagonów otaxowana zło: 20 tak też y złotych dziesięć które miał Maciej Wilczyński iako w testamencie wyrażone za pięć zagonów w Ogrodzie Hawryłkowskim których niedał. Sąd między stronami sprawy wyrozumiawszy ponieważ będąc bliższey Maryanna Wilczyńska sukcessorką aniżeli pomieniony Wojciech Buś y z matką żony iego ma tedy z tych gruntów po Mikołaiu Truskawce pozostałych naprzód Wojciechowi Busiowi co ociec płacił żony iego długu za rodziców swoich zło: 8 y gr 15 więc te zło: ośm y groszy 15 Sąd rozcina..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "485",
        "pagina": "pag. 237v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Wojciech Buś (aktor); Maciej Wilczyński (pozwany); Maryanna Wilczyńska (sukcessorka); "
            "Benedykt Strzałkowski (nieboszczyk); Maryanna Strzałkowska (nieboszczka); Maciej Laroszowicz (Sławetny, ławnik, taksator); Jakub Bielecki (taksator); Augustyn Piotrowczyk (taksator); Wojciech Wilczyński (taksator); Mikołaj Pasczek (taksator); Szymon Koton (taksator); "
            "Jan Kępa (Uczciwy, aktor); Wojciech Wilczyński (Sławetny, pozwany) z Anną małżonką"
        ),
        "kategoria": "Dokończenie dekretu Busia vs Wilczyński / Taksa chałupy Strzałkowskich (120 zł) / Sprawa Jana Kępy vs Wilczyński",
        "opis_sprawy": (
            "1) Dokończenie dekretu Busia vs Wilczyński: sąd zasądził od Macieja Wilczyńskiego na rzecz Wojciecha Busia 15 zł 22 gr i 2 szelągi oraz 2 zł 3 gr i 2 szelągi od niwki (łącznie 18 zł 26 gr 1 szeląg do oddania w poniedziałek), zezwolił na intromisję i podzielił ogród Hawryłkowski po połowie. "
            "2) Taksa chałupy, stodoły i pobudynków nieboszczyków Benedykta i Maryanny Strzałkowskich na 120 zł (taksatorzy: Sławetny Maciej Laroszowicz ławnik, Jakub Bielecki, Augustyn Piotrowczyk, Wojciech Wilczyński, Mikołaj Pasczek i Szymon Koton). "
            "3) Sprawa Uczciwego Jana Kępy przeciw Sławetnemu Wojciechowi Wilczyńskiemu i Annie małżonce o 44 zł z dekretu (sąd nakazuje pozwanym oddać 44 zł po jarmarku kwietnim)."
        ),
        "kwoty_i_podatki": "18 zł 26 gr 1 szeląg (Buś vs Wilczyński); 120 zł (taksa chałupy Strzałkowskich); 44 zł (Kępa vs Wilczyński)",
        "transkrypcja": (
            "237v\n"
            "...na to złotych ośm y groszy 15 ma dać Maciej Wilczyński per medium zło: 4 y gr 7 szeląg 1 z tey racyi że ten dług był za rodziców płacony. Item ten dług który płacony za Mikołaia Truskawkę płacony ten powinien być w cale oddany Wojciechowi Busiowi co uczyni do oddania złotych piętnaście y groszy dwadzieścia dwa y szelągów dwa, które ma oddać Maciej Wilczyński Wojciechowi Busiowi w Poniedziałek przyszły zostanie się od niwki według rady złotych cztery y gr 7 szeląg ieden z tych złotych czterech ma dać Maciej Wilczyński Wojciechowi Busiowi zło: 2 y gr: 3 szelągów dwa które to wszystko ma razem oddać w Poniedziałek zło: Nro 18 [17?] y gr: 26 y sz: 1 po oddaniu tych pieniędzy ma sobie wziąć Intromissyą urzędną na niwkę. Ćwierć zaś Truskawińską ma się starać Maciej Wilczyński o kupca którą przedawszy na długi a co od długów zostanie to się maią dzielić z Wojciechem Busiem. Pretensye zaś które ma Maciej Wilczyński do matki żoniney Wojciecha Busia te Sąd umarza we wszystkim, także y te złotych dziesięć które miał Maciej Wilczyński z pięciu zagonów w ogrodzie Hawryłkowskim y te Sąd umarza że iuż ich niema oddawać, a ogrodem Hawryłkowskim maią sobie urząd wziąć y podzielić się po połowie, ratione zaś gruntów innych testamentem opisanych nieboszczki matki ich według testamentu ma każdy swoie odebrać y trzymać iako swoie własne.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Dominicam Passionis Proxima Anno Dni 1745\n"
            "Taxa Chałupy y Stodoły y pobudynków nieboszczyków Benedykta y Maryanny Strzałkowskich małżonków którey chałupa iest oszacowana na złotych sto dwadzieścia y z gruntem y ze wszystkiemi pobudynkami na tey taxie byli Sławetni Maciej Laroszowicz Ławnik kraśnicki Jakub Bielecki Augustyn Piotrowczyk Wojciech Wilczyński Mikołaj Pasczek Szymon Koton.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Janem Kępą Aktorem sprawy a Pozwanymi Sławetnym Wojciechem Wilczyńskim y Anną małżonką iego oto ratione złotych 44 dekretem przysądzonych Aktorowi które pozwany dawno oddać deklarował oddać a do tych czas nieoddaią. Sąd tedy zważywszy sprawę między stronami nakazuie ażeby zaraz po jarmarku... do chałupy pozwanym ażeby te zło: 44..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "486",
        "pagina": "pag. 238",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Jan Kępa (aktor); Wojciech Wilczyński (pozwany); "
            "Łukasz Trzeczowski [Strzeżowski?] (tkacz z Rzeszowa); Szymon Trzeczowski [Strzeżowski?] (tkacz z Rzeszowa); "
            "Mikołaj Biegay (Sławetny, opiekun bracki); Marcin Morel (Uczciwy, nabywca); Helena Ruchoniówna [Duchoniówna?] (małżonka Marcina Morela); "
            "Franciszek Potokowicz (Sławetny, ławnik); Antoni Petrykowski (Sławetny, ławnik); Grzegorz Pilaszkiewicz (Sławetny, ławnik); Jan Morel (burmistrz); Mikołaj Grzymek (ławnik); Maciej Laroszowicz (ławnik); Andrzej Jukowski (ławnik); Jan Jarosz; Wojciech Płaza (sługa miejski); "
            "Tomasz Młynarczyk (Uczciwy, mieszczanin kraśnicki)"
        ),
        "kategoria": "Świadectwo tkaczy z Rzeszowa / Intromisja chałupy Strzałkowskich za 120 zł / Podanie o siew na ćwierci Piorunkowskiej",
        "opis_sprawy": (
            "1) Dokończenie dekretu J. Kępy vs W. Wilczyński (nakaz oddania 44 zł po jarmarku kwietnim). "
            "2) Świadectwo rzemieślnicze Łukasza i Szymona Trzeczowskich [Strzeżowskich?] urodzonych w mieście Rzeszowie, rzemieślników kunsztu tkackiego, którzy wędrując po świecie upodobali sobie mieszkać w Kraśniku i zobowiązali się tu osiąść. "
            "3) Intromisja do chałupy, stodoły, chlewów i gruntu za Bramą Sandomierską po nieboszczykach Strzałkowskich (należących do Bractwa Różańca Świętego na pogrzeb), które opiekun bracki Sławetny Mikołaj Biegay sprzedał za 120 zł Uczciwemu Marcinowi Morelowi i Helenie Ruchoniównie małżonkom; w intromisji asystowali ławnicy i sługa miejski Wojciech Płaza. "
            "4) Wniosek Uczciwego Tomasza Młynarczyka o pozwolenie na siew na ćwierci Piorunkowskiej z podatku."
        ),
        "kwoty_i_podatki": "44 zł (dług Wilczyńskiego); 120 zł (sprzedaż chałupy Strzałkowskich Marcinowi Morelowi)",
        "transkrypcja": (
            "238.\n"
            "oddali Aktorowi po kwietnim Jarmarku. A inquantum według dekretu tego pozwany nieoddadzą więc ma iść zaraz do chałupy... do tąd nieustępować poko zadość według dekretu nieuczyni... y ma zastawać ażeby wszelkie powinności tak skarbowe iako y mieyskie nie... uspokoiwszy zaś Aktora oprócz tych które kolwiek mać do siebie ma strony wolne prawo.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Passionis Proxima Anno Dni 1745\n"
            "Niżey na podpisach naszych zeznawamy skryptem naszym iż my będąc z Antecessorów naszych urodzeni w Mieście Rzeszowie y tamże swoie grunta mamy. A że zaś my będąc rzemieślnikami kunsztu tkackiego teraz za robotą po świecie wędruiąc gdzie w mieście Kraśniku nam się upodobało mieszkać na to iako się obliguiemy sprowadzić do Kraśnika iako pisać nieumieiętni swemi rękami znaki krzyża świętego kładziemy Łukasz Trzeczowski [Strzeżowski?] + Szymon Trzeczowski [Strzeżowski?] +\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Dominicam Palmarum Proxima Anno Dni 1745\n"
            "Intromissya do chałupy stodoły chlewów y z gruntem na którym te pobudynki stoią za Bramą Sandomierską po nieboszczykach zmarłych Strzałkowskich małżonkach na którey iest bracki dług y co na pogrzeb zaciągnął. Sławetny Mikołaj Biegay więc iako opiekunem stawając się z miłosierdzia ten dług bracki deklarował wypłacić z tey chałupy y pobudynków które to pobudynki y grunt za długi przedał wiecznemi czasy Uczciwemu Marcinowi Morelowi y Helenie de gente Ruchoniównie y ich sukcessorom summą zł 120 na którą intromissyą konie [koniec] cedowali Sławetni mężowie Franciszek Potokowicz Antoni Petrykowski Grzegorz Pilaszkiewicz Burmistrz Jan Morel Mikołaj Grzymek Maciej Laroszowicz Ławnicy Andrzej Jukowski Jan Jarosz według Prawa Maydeburskiego przez dwa [trzy] kroć obwoławszy przez... tegoż Wojciecha Płazę sługę mieyskiego pod zieloną rózgą oddali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Palmarum Proxima Anno Dni 1745\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Tomasz Młynarczyk mieszczanin kraśnicki żądał od pomienionego Urzędu ażeby mu... na pustą pozwolił siać z podatku co urząd..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "487",
        "pagina": "pag. 238v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Tomasz Młynarczyk (Uczciwy); Jonasz Młynarczyk (sukcessor ojca); "
            "Jan Kępa (kwitujący); Wojciech Wilczyński (Sławetny) z Anną małżonką; "
            "Mikołaj Biegay (kwitujący opiekun bracki); Marcin Morel (Uczciwy, nabywca); "
            "Maryanna Strzałkowska (nieboszczka); Lewkowa Białka Wdowa (Niewierna, wierzycielka zastawna); "
            "Adam Tokarczyk (obwiniony) z żoną; Wojciech Wilczyński (Sławetny, obdukcja) z Anną małżonką"
        ),
        "kategoria": "Siew na ćwierci Piorunkowskiej / Kwitacja Jana Kępy (44 zł 10 gr) / Kwitacja Mikołaja Biegaya (120 zł) / Taksa zastawów Strzałkowskiej / Obdukcja Tokarczyka",
        "opis_sprawy": (
            "1) Dokończenie wpisu dla Tomasza Młynarczyka (zgoda na zasiew ćwierci Piorunkowskiej, chyba że syn Jonasz Młynarczyk przyjdzie po sukcesję ojcowską). "
            "2) Kwitacja Jana Kępy z odbioru 44 zł 10 gr od Sławetnego Wojciecha Wilczyńskiego i Anny z działu po zmarłym żydzie/z podziału. "
            "3) Kwitacja Mikołaja Biegaya z odbioru od Uczciwego Marcina Morela 120 zł za chałupę Strzałkowskich (z czego 16 zł spłacono Żydom na pogrzeb, 13 zł 28 gr na światło i usługi do Bractwa Różańca Świętego). "
            "4) Taksa fantów zastawionych przez nieboszczkę Maryannę Strzałkowską u Niewiernej Lewkowej Białki wdowy: żupan sukienny z węgierska robiony z miedzianymi guzikami (20 zł), pas kalamajkowy (5 zł), spodnie granatowe z futerkiem karmazynowym (8 zł). "
            "5) Początek obdukcji Adama [lub Ewy?] Tokarczyka pobitego po głowie i łopatkach przez Wojciecha Wilczyńskiego i jego żonę Annę."
        ),
        "kwoty_i_podatki": "44 zł 10 gr (Kępa); 120 zł (Morel: 16 zł Żydom, 13 zł 28 gr Bractwu Różańca Św.); taksa: 20 + 5 + 8 = 33 zł",
        "transkrypcja": (
            "238v\n"
            "...[nie]może tylko skarbowe tudzież y mieyskie podatki nieginęły. Więc temuż pomienionemu Tomaszowi Młynarczykowi tę ćwierć Piorunkowską puszczą y pozwalą siać ażeby się szkoda ludziom niedziała tak y iemu, a inquantum pomieniony Jonasz Młynarczyk będzie pretendował sukcessorką oycowską to go iey niema Tomasz Młynarczyk odbierać.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Tertia ante Pascha Proxima Anno Dni 1745\n"
            "Niżey na podpisie wyrażony znaię tym skryptem moim żem odebrał z rąk Sławetnego Wojciecha Wilczyńskiego y Anny małżonki iego z podziału po nieboszczyku Żydzie [współwłaścicielu?] mnie od mężów przedmieszczan kraśnickich przysądzonych sub Actu Feria Quarta post Pentecosten Anno Dni 1744 złotych czterdzieści cztery y groszy dziesięć z których odebrania pomienionych Wilczyńskich małżonków kwituię na co dla lepszey wagi iako pisać nieumieiętny kładę Znak Krzyża Świętego Jan Kępa +\n"
            "Sub Eodem Actu\n"
            "Niżey na podpisie wyrażony żem odebrał do rąk moich od Uczciwego Marcina Morela ad rationem którey kupił chałupę według taxy złotych czterdzieści z których pieniędzy oddałem com był zaciągnął na pogrzeb u Żydów złotych szesnaście z tychże pieniędzy Bractwu Różańca Świętego Kraśnickiego na świecę y wyiechot aż do chałupy także na światło przy ciele y posługi y do kościoła złotych trzynaście groszy dwadzieścia ośm na co krzyż kładę Mikołaj Biegay +\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia ante Festum Sanctorum Jacobi et Philippi Apostolorum Proxima Anno Dni 1745\n"
            "Taxa Żupana sukiennego niebieskiego z węgierska robionego z miedzianemi guzikami przodki podszytego w tyle y w rękawach suknem szaraczkowym na korona otaxowany zło: dwadzieścia, Item pas kalamaykowy promienisty otaxowany zło: pięć, Item spodnie granatowe nowe y niezażywane oblamowane bez rozporze y u kieszeni suknem karmazynowym otaxowane zło: ośm te fanty zastawiła nieboszczka Maryanna Strzałkowska u Niewierney Lewkowey Białki Wdowy.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Tertia post Festum Inventionis Sanctae Crucis Proxima Anno Dni 1745\n"
            "Obdukcya Ewy [Adama?] Tokarczykowey która pokazała takowe razy na głowie nad uchem raz przecięty do krwi po łopatkach po plecach y bokach sinich..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "488",
        "pagina": "pag. 239",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Ewa Tokarczykowa (obdukantka); Wojciech Wilczyński (Sławetny, obwiniony) z Anną małżonką; "
            "Jędrzej Przybylski (Uczciwy, aktor); Augustyn Piotrowczyk (Uczciwy, pozwany); Jan Jasiewicz (nieboszczyk, szwagier pozwanego); Wawrzyniec Brzoskowski (wzm.); "
            "Augustyn Piasecki (Uczciwy, aktor); Jan Garczyński (Uczciwy, pozwany)"
        ),
        "kategoria": "Obdukcja Tokarczykowej / Dekret Przybylskiego vs Piotrowczyk o dług z 1713 i 1727 r. / Sprawa Piaseckiego vs Garczyński",
        "opis_sprawy": (
            "1) Dokończenie obdukcji Ewy Tokarczykowej (12 ran zaszłych na łopatkach i plecach zadanych kijem przez Sławetnego Wojciecha Wilczyńskiego i jego żonę Annę). "
            "2) Dekret w sprawie Uczciwego Jędrzeja Przybylskiego przeciw Uczciwemu Augustynowi Piotrowczykowi o ćwierć Jasiewiczowską i dług 20 zł (pozwany okazał kartę z `3 czerwca 1713 r.` od szwagra Jana Jasiewicza i dekret z `1727 r.` oraz dekret z `1742 r.`, na mocy których aktor miał oddać 20 zł w dwóch ratach po 10 zł; ponieważ nie oddał, sąd nakazał oddać 16 zł po jarmarku w Niedźwiedzie? NMP). "
            "3) Początek dekretu w sprawie Uczciwego Augustyna Piaseckiego przeciw Uczciwemu Janowi Garczyńskiemu o 20 zł z kontraktu."
        ),
        "kwoty_i_podatki": "20 zł (dług z 1713 r., dekret z 1727 i 1742 r. — 2 x 10 zł) -> zasądzone 16 zł; 20 zł (Piasecki vs Garczyński)",
        "transkrypcja": (
            "239.\n"
            "...krwią zaszłych y zapuchłych dwanaście między niemi kilka razów... na chromą piędź długich któremu pobiciu daie winę Sławetnemu Wojciechowi Wilczyńskiemu y Annie małżonce iego którzy obdukantkę... kijem bili a małżonka iego kijonką.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Festum Sancti Stanislai Episcopi Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Uczciwym Jędrzeiem Przybylskim Aktorem a Pozwanym Uczciwym Augustynem Piotrowczykiem oto ratione dwoyga staiek zwierzchnich na ćwierci Jasiewiczowskiey na których staykach miał pozwany dług na któren dług pozwany prezentował kartę na złotych dwadzieścia od nieboszczyka Jana Jasiewicza nieboszczykowi Kazimierzowi Kiliankowi szwagrowi pisanego dany które pożyczanym sposobem zaciągnął w roku 1713 dnia 3 czerwca. Item tenże pozwany pokazał inkwizycyą per extractum wyiętą sub Actu Feria Sexta post Festum Resurrectionis Christi Anno Dni 1727 iako przyniósł niegdy zmarły Jan Jasiewicz do chałupy Wawrzyńca Brzoskowskiego żyta ćwierć trzyskorowe żyto wziął pomieniony Jan Jasiewicz od pozwanego a na ten czas żyto było korzec po złotych 13 y po groszy dziesięć. Sąd między stronami sprawy wyrozumiawszy a ponieważ o te grunta mieli między sobą Dekret pomieniony Aktor z pozwanym sub Actu Feria Quarta ante Dominicam Trinitatis proxima Anno Dni 1742 w którym dekrecie nakazano Aktorowi ażeby oddał pozwanemu zło: 10 dwiema ratami po zło: 5 iedną ratę po przeczytanym dekrecie a drugą ratę po Świętym Franciszku wyznawcy nazaiutrz a na drugie złotych dziesięć była dyllacya do czasu pewnego poko pozwany dokumenta w Aktach niewynaydzie. A że zaś do tych czas Aktor tych złotych dziesięciu Aktorowi przy sądzie niechciał oddać więc Sąd niniejszym dekretem nakazuie Aktorowi lubo by się należało złotych dwadzieścia oddać według pokazanych dokumentów ale uważaiąc Sąd że pozwany zasiewał a nieprzykładał się do Aktora zaczym tenże Aktor aby oddał pozwanemu złotych szesnaście po święcie w Niedźwiedziu [Nawiedzeniu?] Nayświętszey Panny Maryi nazaiutrz.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Augustynem Piaseckim Aktorem a Pozwanym Uczciwym Janem Garczyńskim oto ratione złotych dwudziestu które miał oddać według kontraktu na święty..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "489",
        "pagina": "pag. 239v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Augustyn Piasecki (aktor); Jan Garczyński (pozwany); "
            "Marcin Kozioł (Uczciwy, obdukcja); Wojciech Kozioł (brat Marcina, obwiniony); "
            "Ewa Starczewna [Starówna?] Panna (Uczciwa, aktorka); Wojciech Wilczyński (Sławetny, pozwany) z małżonką; "
            "Stanisław Kilianek (Uczciwy, zeznający); Grzegorz Stadnik (nieboszczyk); Michał Stadnicki; Jakub Wargacki"
        ),
        "kategoria": "Dekret Piaseckiego vs Garczyński / Obdukcja M. Kozła / Dekret Ewy Starczewnej vs Wilczyński / Zeznanie Kilianka o półsznurkach",
        "opis_sprawy": (
            "1) Dokończenie dekretu Piaseckiego vs Garczyński (Garczyński ma sprzedać krowę i oddać 20 zł nazajutrz po św. Franciszku). "
            "2) Obdukcja Uczciwego Marcina Kozła pobitego przez brata Wojciecha Kozła (zbite prawe oko, wybity palec u lewej ręki). "
            "3) Dekret w sprawie Uczciwej Ewy Starczewnej panny przeciw Sławetnemu Wojciechowi Wilczyńskiemu i jego żonie o 55 zł z zastawnej ćwierci Smękowskiej (sąd nakazał oddać aktorce 5 zł na pożywienie z uwagi na głodne czasy, a w sprawie pobicia dał dylację do środy). "
            "4) Zeznanie Uczciwego Stanisława Kilianka o półsznurkach na przeciwieństwie Góreckiego i Zarzyckiego między Michałem Stadnickim a Jakubem Wargackim po nieboszczyku Grzegorzu Stadniku."
        ),
        "kwoty_i_podatki": "20 zł (Garczyński); 55 zł / 44 zł 16 gr (ćwierć Smękowska), 5 zł (dla Ewy Starczewnej)",
        "transkrypcja": (
            "239v\n"
            "ten pozwany prawie z płaczem odpowiada że niemam skąd się poratować gdyżem podupadł któren y przy sądzie prosił się temuż Augustynowi Piaseckiemu o poczekaniu do jesieni że iak krowę przedam to zaraz te złotych dwadzieścia oddam. Sąd tedy uważaiąc na teraznieyszy czas temuż Janowi Garczyńskiemu nakazuie ażeby te zło: 20 oddał na zaiutrz po Świętym Franciszku wyznawcy.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Dominicam Jubilate Proxima Anno Dni 1745\n"
            "Obdukcya Uczciwego Marcina Kozy który takowe pokazał razy na głowie dwa razy z skory zbite oko prawe na tymże oku białek krwią zaszły u lewey ręki na palcu głównym członek z skory zbity do krwi tenże obdukant przysięże za tenże palec że w członek wybity któremu pobiciu daie winę bratu swemu Wojciechowi Kozie na co świadectwo ma.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Dominicam Jubilate Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Uczciwą Ewą Starczewną [Starówną?] Panną Aktorką a Pozwanymi Sławetnym Wojciechem Wilczyńskim y Małżonką iego oto ratione pieniędzy wziętych które są z woli małżonków w wieliczey ćwierci pola y zastawy to iest za ćwierć Smękowską zło: 55 za półczwarta zło: 44 y gr: 16. Sąd między stronami sprawy wyrozumiawszy uważaiąc na teraznieysze czasy głodne więc nakazuie Pozwanym małżonkom ażeby Aktorce dali tym czasem zło: pięć na pożywienie, o pobicie zaś Sąd daie dyllacyi do środy przyszłey aby świadectwa stawiły strony ponieważ przy tym pobiciu byli białogłowy na który termin wyżey wyrażony pozwani maią stanąć bez pozwu z świadkami.\n"
            "Sub Eodem Actu\n"
            "Zeznanie Uczciwego Stanisława Kilianka ratione półsznurków na przeciwieństwie Góreckim y Zarzyckim iż miał chałupkę nieboszczyk Grzegorz Stadnik między Michałem Stadnickim y między Jakubem Wargackim do którey ćwierci tenże Grzegorz Stadnik miał półsznurek na budzyńskiej zarzece, któren Stadnik podupadł był y zaniedbał opatrzyć półsznurka gdyż go niemiał czym zasiewać tenże półsznurek po swoich półsznurków na puście rozdzieliwszy przygrodzili Jakub Wargacki y Michał Stadnicki y do tych czas ten półsznurek między sobą trzymaią."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "490",
        "pagina": "pag. 240",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Tomasz Kępa (Uczciwy, przedmieszczanin kraśnicki, manifestant); Jan Szubartowski (Uczciwy, młynarz podmłyński, obwiniony / manifestant); "
            "Katarzyna Kępina (Uczciwa, przedmieszczanka kraśnicka, obwiniona); "
            "Adam Pefsoniak (Sławetny, starszy cechowy / manifestant); Wawrzyniec Pefsoniak (Uczciwy, brat rodzony Adama, obwiniony)"
        ),
        "kategoria": "Manifestacje Kępy vs Szubartowski i Szubartowskiego vs Kępina / Manifestacja Adama Pefsoniaka vs brat Wawrzyniec o zniewagę cechu",
        "opis_sprawy": (
            "1) Manifestacja Uczciwego Tomasza Kępy przedmieszczanina kraśnickiego przeciw Uczciwemu Janowi Szubartowskiemu młynarzowi podmłyńskiemu o niesłuszne podanie go do Sądu Radzieckiego bez wiadomości urzędu wójtowskiego. "
            "2) Kontrmanifestacja Uczciwego Jana Szubartowskiego przeciw Uczciwej Katarzynie Kępinie o niesłuszne posądzenie w domu wójta. "
            "3) Manifestacja Sławetnego Adama Pefsoniaka przeciw bratu swemu Uczciwemu Wawrzyńcowi Pefsoniakowi o zniesławienie go na sesji cechu szewskiego w domu cechmistrza (przy czytaniu praw nadanych przez Dziedziców Miasta Kraśnika), groźby i wyzywanie publicznie przy prywacie i w domu."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "240.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Dominicam Cantate Proxima Anno Dni 1745\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Tomasz Kępa Przedmieszczanin kraśnicki solennie manifestował się przeciw Uczciwemu Janowi Szubartowskiemu Młynarzowi Podmłyńskiemu który bez wiadomości ani wójtowskiey ani radzieckiey Manifestantowi dał pozew do Sądu Radzieckiego o co Manifestant iterum atque iterum manifestuie się że niewinnie do innego Sądu nie winnego przywodzi.\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem osobiście stanąwszy Uczciwy Jan Szubartowski Młynarz Podmłyński z wielkim żalem się manifestował przeciw Uczciwey Katarzynie Kępiney Przedmieszczance kraśnickiey która bez dania okazyi Manifestantowi zadała y mówiła niema winy co się działo w domu Zacnie Sławetnego Wójta kraśnickiego o które zadanie zniewagi Manifestant iterum atque iterum manifestuie się.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Adam Pefsoniak solennie się z wielkim żalem protestował przeciw Uczciwemu Wawrzyńcowi Pefsoniakowi bratu swemu rodzonemu że protestant stanąwszy za cechą cechową kunsztu szewskiego do cechu sub obędz [posłuszeństwem?] cechy dał pomieniony Wawrzyniec skazać za którem obesłaniem protestant stanął tamże w cechu przy kongregacyi braci w domu cechmistrzowskim, przy tego bytności według zwyczaiów brata cechowego wyniesiono prawa od JW. IchMciów PP. Dziedziców Miasta Kraśnika nadanych, temuż pomienionemu Wawrzyńcowi Pefsoniakowi kazano swoię skargę wnieść przeciw protestantowi a bratu swemu iako y wniósł y opowiedział swoie dolegliwości, w czym mu protestant y naymnieyszego słowa nieprzeszkadzał, aż się wymówił y opowiedział, po tym skończywszy swoię skargę protestant począł się iustyfikować y wymawiać pomieniony Wawrzyniec Pefsoniak tego wymówy niesłuchaiąc publice przy prywacie z skarbu brackiego wybiegał y otworzonych temuż protestantowi zadał słowa mową y słowami nieuczciwemi zelżył nietylko przy prywacie y przy kongregacyi braterskiey w izbie ale y w sieni y na dworze wołaiąc ty złodzieiu chmielu iarmark [?] szelmo o co protestant iterum atque iterum przeciw bratu protestuie się na którą deklamacyą słysząc protestant ma świadectwo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "491",
        "pagina": "pag. 240v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Wojciech Potokowicz (Sławetny, Starszy Cechmistrz kunsztu szewskiego); Michał Grzymek (Sławetny, Młodszy Cechmistrz kunsztu szewskiego); "
            "Michał Sołoniak; Adam Sołoniak; Grzegorz Sołoniak (z dekretu); Wawrzyniec Pefsoniak (brat starszy? wzm.); "
            "Wojciech Koza (Uczciwy, instancyonujący / pozwany); Stanisław Wyzga (1mus Testis); Marcin Koza (Uczciwy, aktor); Grzegorz Grymuza (chłopiec, wzm.); "
            "Imć Pan Kamiński (Administrator, wzm.)"
        ),
        "kategoria": "Doniesienie cechmistrzów o podkopaniu się Sołoniaków do komory / Inkwizycja i sprawa braci Kozów o bójkę i nawóz na półsznurku",
        "opis_sprawy": (
            "1) Doniesienie Sławetnych Wojciecha Potokowicza (Starszego) i Michała Grzymka (Młodszego) cechmistrzów kunsztu szewskiego z braćmi cechu, że Michał i Adam Sołoniacy podkopali się byli do komory Soleckiej i tam pokradli leguminy, a Grzegorz wydał z sekretu (na co Wawrzyniec Pefsoniak brat ich...). "
            "2) Inkwizycja z instancji Uczciwego Wojciecha Kozy (1mus Testis Stanisław Wyzga zeznał o zwadzie braci Marcina i Wojciecha Kozów przy wożeniu gnoju na półsznurek, rzuceniu siekierą, uderzeniu nogą i wepchnięciu w wodę przez Grzegorza Grymuzę). "
            "3) Początek dekretu w sprawie Uczciwego Marcina Kozy przeciw bratu Wojciechowi Kozie o pobicie na łowiskach i prawo do półsznurka na mocy dawnego pozwolenia komisarza Janiszowskiego i administratora Kamińskiego."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "240v\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Dominicam Cantate Proxima Anno Dni 1745\n"
            "Przed Urzędem osobiście stanąwszy Sławetni Wojciech Potokowicz y Michał Grzymek Starsi y Młodszy Cechmistrze kunsztu szewskiego tudzież bracia tegoż cechu oświadczyli y donieśli do Urzędu że Michał y Adam Sołoniacy podkopali się byli do komory Soleckiego y tamże pokradli leguminy, Grzegorz wydał z sekretu Wawrzyniec Pefsoniak brat ich.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Dominicam Cantate Proxima Anno Dni 1745\n"
            "Na Instancyą Uczciwego Wojciecha Kozy wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Stanisław Wyzga to zeznał że kem Marcin woził gnój na półsznurek a Wojciech Koza z miasta z ulica za nim przyszedł do przyłazu kędy gnój woził mówiąc gnoiu nie rzuć tylko przyłaz y rów wybrał, w tym Marcin Koza widząc gnój wjechał moim przyłazem y rzuciwszy gnój na półsznurku uchał prędko do pierwszego przyłazu w tym Wojciech Koza trzymaiąc siekierę w rękach mówił iż swoiey pracy niedam nikomu, w tym Marcin Koza rzekł mu po razu tę siekierę wszak nie swoią tylko naszą mamy prawo w tym się długo przemawiali, a Wojciech siekierę niechciał oddać, przy skoczywszy do niego Marcin Koza wydarł mu siekierę y odrzucił precz od siebie a potym się za czupryny uchwycili y o ziemię uderzyli y rękami się darli y tłukli potym przyszedłszy Wojciechowa Kozina z chłopcem uderzyła Marcina Kozę nogą w krzyże Grzegorz Grymuza zaś przybiegł od wozu y wziął Wojtkową za ręce y odwrócił ią od nich a tenże to swar przybiegłszy do niego w nogę uderzył Marcina syn Wojciechów Marcina bijąc, Grzegorz Grymuza pochwyciwszy Wojtka wepchnął go w wodę po tym obydwa Kozów wziąwszy wepchnęli w wodę także wciągnął y dopiero się wodzić puścili.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Marcinem Kozą Aktorem a Pozwanym Uczciwym Wojciechem Kozą oto ratione pobicia Aktora na łowiskach iako iego obdukcya świadczy które pobicie stało się że woził gnój na półsznurek Aktor gdyż miał pozwolenie od W. Imci Pana Kommissarza podczas bytnosci kommissaryi [komisarza] ten odebrał który się przedtym... lat do ćwierci Janiszowskiey ieszcze w roku przeszłym także y teraz Aktor za pozwoleniem tak Imci Pana Kamińskiego Administratora kraśnickiego iako y urzędnym woził na tenże półsznurek gnój..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "492",
        "pagina": "pag. 241",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Marcin Koza (aktor); Wojciech Koza (pozwany); "
            "Wojciech Koza (aktor); Stanisław Wojcik [Woycik?] (Uczciwy, pozwany); Ksiądz Proboszcz (wzm.); "
            "Maryanna Solecka (Sławetna, wdowa, okradziona); Mateusz Furman (nieboszczyk); Agnieszka Furmanowa (żona Mateusza, okradziona); Michał Sołoniak (złodziej); Adam Sołoniak (złodziej); "
            "Tomasz Kępka (Uczciwy, aktor); Jan Szubartowski (Uczciwy, pozwany); Krzysztof Grzymek (wzm.)"
        ),
        "kategoria": "Dokończenie dekretu Kozów / Spór o staika na ćwierci Szafrankowskiej / Rejestr kradzieży Sołoniaków / Dekret Kępki vs Szubartowski",
        "opis_sprawy": (
            "1) Dokończenie dekretu Marcina Kozy vs Wojciech Koza (pozwany ma dać bratu 3 grzywny, sądowi 2 grzywny, 3 dni więzienia i przeprosić; półsznurek zostaje przy aktorze do dyspozycji dworskiej). "
            "2) Sprawa Uczciwego Wojciecha Kozy przeciw Uczciwemu Stanisławowi Wojcikowi o 6 staiek na ćwierci Szafrankowskiej (odesłanie na grunt po dwóch sąsiadów, bo w sprawę zamieszane są też zeznania dla ks. proboszcza i rządu szpitalnego). "
            "3) Zeznanie Sławetnej Maryanny Soleckiej wdowy o szkodach z kradzieży z komory (połcie słoniny za 20 zł, sadło 6 zł, kiełbas 8, cztery garnce masła, pięć garncy soli, mąka, chleb wołyński, jagły) oraz skarga żony Mateusza Furmana o kradzież z komory tejże samej nocy. "
            "4) Początek dekretu Uczciwego Tomasza Kępki przeciw Uczciwemu Janowi Szubartowskiemu o pobicie na gospodzie i na drodze wraz z Krzysztofem Grzymkiem."
        ),
        "kwoty_i_podatki": "3 grzywny + 2 grzywny (Koza); szkoda Soleckiej: 20 zł (słonina), 6 zł (sadło), inne prowianty",
        "transkrypcja": (
            "241.\n"
            "ćwierci niemoże gdyż do dwora wszystkie sznury należą y dwór może jednemu wziąć a drugiemu dać. Więc Sąd między stronami sprawy wyrozumiawszy y Inkwizycyą... nakazuie pozwanemu ażeby za pobicie iego dał Aktorowi grzywien trzy a Sądowi grzywien dwie y więzienia trzy dni aby siedział z którego wypuszczony niebędzie poko nieuspokoi Aktora w grzywnach y Sąd a po wyjściu z więzienia maią się spólnie iako bracia przeprosić, na półsznurek zaś iako zaczął Aktor gnój wozić tak ma y uwieźć y zasiać co będzie chciał do którego się niema Wojciech Koza interessować gdyż to do dyspozycyi Pańskiey y Dworskiey należy.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Wojciechem Kozą Aktorem a Pozwanym Uczciwym Stanisławem Woycikiem oto ratione sześciorga staiek które pozwany dworaki zasiewa na ćwierci Szafrankowskiey, na co pozwany takową wymówkę przed Sądem uczynił że ia te stayka kopaiąc pracą wielką y kosztem niemało podjął mimo... y pożytku żadnego przez dwa roki niemiał. Sąd między stronami sprawy wyrozumiawszy nakazuie stronom aby sobie wzięli sąsiadów po dwóch na uwagę aby zmiarkowali tamże iaka tam była kopanina z obydwoma małą do Sądu przychodzić dla zeznania na Kępkę zaś znowu się skarżyć przed Imcią Księdzem Proboszczem iako na rządcę szpitalnego który do Sądu nienależy.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetna Maryanna Solecka Wdowa będąc pytana od Sądu iaka iey szkoda pokazała się może być lat ośmnaście która takową opowiedziała szkodę że mi w ten czas ukradziono z komory połciów słoniny dwa valoris złotych dwadzieścia sadło zło: sześć kiełbas ośm serów cztery workowych dużych masła półgarca soli białey garncy pięć chlebów troie gospodarskiego mąki niepomnię iak wiele było. Przy ze pomienioney Soleckiey mieszkaiąc nieboszczyk Mateusz Furman y Agnieszka żona swoia którym to małżonkom także z komory teyż samey nocy połętek słoniny chlebów wołyńskiego dziewięcioro, iagieł mogło być garcy pięć.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Tomaszem Kępką Aktorem a Pozwanym Uczciwym Janem Szubartowskim oto ratione pobicia Aktora iako obdukcya świadczy Aktorowa iest opisana tenże Aktor żalił się przed Sądem że go pozwany bił po dwa razy na gospodzie y w nocy w ten czas kiedy na drodze zastąpił z Krzysztofem Grzymkiem czego pozwany... że lubo w nocy zastąpił alem pozwanego y razu na drodze nieuderzył tylko co na gospodzie y to z iego okazyi to wszystko poszło że mnie naypierwey za czuprynę uchwycił y pięścią w głowę uderzył."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "493",
        "pagina": "pag. 241v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Tomasz Kępka (aktor); Jan Szubartowski (pozwany); Krzysztof Grzymek (wzm.); "
            "Michał Sołoniak (złodziej, zeznający); Bartłomiej Zdyb (obwiniony); Adam Sołoniak (złodziej); Maryanna Solecka (okradziona); "
            "Jan Politanski (Pan, aktor); Maciej Janiszewski (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret Kępki vs Szubartowski / Zeznanie Michała Sołoniaka o kradzieży z komory Soleckiej / Kwitacja Grzymka, Szubartowskiego i Kępki / Sprawa Politanskiego vs Janiszewski",
        "opis_sprawy": (
            "1) Dokończenie dekretu Kępki vs Szubartowski: sąd skazał Szubartowskiego na 3 grzywny dla Kępki, 2 grzywny dla sądu i 2 dni więzienia, a po wyjściu na przeprosiny. "
            "2) Dobrowolne przyznanie się Michała Sołoniaka do kradzieży sprzed lat u Maryanny Soleckiej (wzmianka o zmowie z Bartłomiejem Zdybem i bratem Adamem, wykopaniu dziury pod przyciesią komory). "
            "3) Wspólna kwitacja Krzysztofa Grzymka, Jana Szubartowskiego i Tomasza Kępki ze wszelkich wzajemnych pretensji z dekretów wójtowskich i radzieckich (`Feria Quinta ante Dominicam Rogationum 1745`). "
            "4) Sprawa Pana Jana Politanskiego przeciw Uczciwemu Maciejowi Janiszewskiemu o ćwierć pola po zmarłym ojcu (sąd nakazał stronom powołać ludzi wiadomych testamentu)."
        ),
        "kwoty_i_podatki": "3 grzywny (Kępce) + 2 grzywny (sądowi)",
        "transkrypcja": (
            "241v\n"
            "sprawy wyrozumiawszy y Inkwizycyą skonfrontowawszy nakazuie pozwanemu ażeby dał Aktorowi za czuprynę y koszta omieszkania grzywien trzy a Sądowi grzywien dwie y w więzieniu tak Aktor iako y pozwany za to co mu na drodze zastąpił grzywien dwie y w więzieniu zasieść aby po dwa dni siedzieli a po wyjściu z więzienia aby się przy godnych ludziach przeprosili.\n"
            "Sub Eodem Actu\n"
            "Przyznanie dobrowolne Michała Sołoniaka ratione zguby y pokradzenia Soleckiey. Zgaduiący się u Bartosza Zdybia w iego chałupie że się zaraz użalić na śmiecie wdowa Solecka y chorowny że niemamy okrasi ani owiec. Słowa Bartosz Zdyb rzekł suidy by ich iako podeyść. Bartosz Zdyb woyno iakim sposobem namówił Adama y tę wszystko wynieśli z komory Bartosz Zdyb te słowa powiedział że lubo li pierwszą razą nieprzyznaią się ale przyznać y zeznać żeśmy wszyscy trzech to uczynili Adama dla... y otworzył nam brat potym do nas przyszedł y Michał.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta ante Dominicam Rogationum Proxima Anno Dni 1745\n"
            "My na podpisie wyrażeni zeznawamy skryptami naszemi iż nam według Dekretów tak w urzędzie wójtowskim iako y radzieckim na nią ferowanych stało się zadosyć za stronę stronie ad minimum wypłaciła y iuż do siebie niemamy żadney pretensyi z których pretensyi do siebie maiących tak o pobicie iako y publiki tudzież o zastępowania kwituiemy iako pisać nieumieiętni swemi rękami znaki Krzyża Świętego położyliśmy Krzysztof Grzymek + Jan Szubartowski + Tomasz Kępka +\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Rogationum Proxima Anno Dni 1745\n"
            "W sprawie y Akcyi między Panem Janem Politanskim Aktorem a Pozwanym Uczciwym Maciejem Janiszewskim oto ratione ćwierci pola którą trzyma pozwany y powiada że mu ociec nieboszczyk testamentem... przy ludziach legował a Aktor... więc w tey sprawie daie Sąd między stronami sprawy wyrozumiawszy nakazuie aby obiedwie strony wzięły po ludzi wiadomych którzy mogli być przy testamencie ażeby adic rozporządziły.\n"
            "Sub Eodem Actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "494",
        "pagina": "pag. 242",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Maryanna Jasińska [Sowińska?] (Uczciwa, aktorka); Wojciech Wardęga (Uczciwy, pozwany) z Agnieszką małżonką; Wojciech Tokarz (nieboszczyk, ojciec?); "
            "Maryanna Solecka (Sławetna, wdowa, aktorka); Agnieszka Furmanowa (aktorka); Michał Sołoniak (obwiniony); Adam Sołoniak (obwiniony); Bartłomiej Zdyb (obwiniony); "
            "Wawrzyniec Pefsoniak (Uczciwy, donosiciel braci); Adam Pefsoniak (starszy brat, wzm.)"
        ),
        "kategoria": "Dekret Jasińskiej vs Wardęga (16 zł) / Wielki wyrok na złodziejską szajkę Sołoniaków i Bartłomieja Zdyba",
        "opis_sprawy": (
            "1) Dekret w sprawie Uczciwej Maryanny Jasińskiej [Sowińskiej?] przeciw Uczciwemu Wojciechowi Wardędze i Agnieszce małżonce o 16 zł zapisane na kwaterze przez nieboszczyka Wojciecha Tokarza testamentem (z `1738 r.`). "
            "2) Proces Sławetnej Maryanny Soleckiej wdowy i Agnieszki Furmanowej przeciw Michałowi i Adamowi Sołoniakom oraz Bartłomiejowi Zdybowi o nocne podkopanie się pod przyciesią do komory i kradzież słoniny (`20 zł`), sadła (`6 zł`), kiełbas, masła, soli i chlebów (łącznie szkoda `31 zł 28 gr` u Soleckiej i `4 zł` u Furmanowej). Sprawę do cechu szewskiego i urzędu doniósł Wawrzyniec Pefsoniak. Sąd wyznaczył kary finansowe na rzecz aktorek, cechu (za zelżenie czci rzemiosła) i sądu (dokończenie wyroku na #495)."
        ),
        "kwoty_i_podatki": "16 zł (Wardęga); szkoda Soleckiej: 31 zł 28 gr (słonina 20 zł, sadło 6 zł, sery 1 zł 10 gr, masło 1 zł, sól 1 zł 20 gr, kiełbasy 28 gr, chleby 1 zł?); Furmanowej: 4 zł",
        "transkrypcja": (
            "242.\n"
            "W sprawie y Akcyi między Uczciwą Maryanną Jasińską [Sowińską?] Aktorką a Pozwanym Uczciwym Wojciechem Wardęgą y Agnieszką małżonką iego oto ratione złotych szesnastu które nieboszczyk Wojciech Tokarz kwaterą piłą trzymał y te zło: 16 swoiey żonie na teyże kwaterze testamentem legował wraz z dotropionym [dekretem?] przywiedzionym sub Actu Die Sabbathi ante Festum Sanctae Margarithae Virginis et Martyris proxima Anno 1738. Sąd między stronami sprawy wyrozumiawszy nakazuie Aktorce ponieważ Pozwani małżonkowie nie myślą o oddaniu tych zło: 16 więc aby Aktorka uprosiła sąsiadów dwóch którzy ażeby tę kwaterę oszacowali y otaxowali, lub Aktorka ażeby Pozwanym spłaciła lubo też obcemu sprzedała y od tegoż kupca swe zło: 16 odebrała a resztę aby Pozwani odbierali.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetną Maryanną Solecką Wdową y Agnieszką Furmanową Aktorkami y między obwinionemi Michałem y Adamem Sołoniakami y Bartłomiejem Zdybem oto ratione pokradzenia z komory do którey w nocy dziurą pod przycieś wykopali y Adama... którymi drzwi otworzył y wynieśli Soleckiey słoniny połci dwa valoris zł 20 sadło zł 6 kiełbas ośm zło: 1 y gr 28 serów cztery workowych zł 1 y gr 10 masła półgarca zł 1 soli białey garcy pięć gr 20 chleba troie zł 1 facit złotych trzydzieści ieden y groszy dwadzieścia ośm. Agnieszce Furmanowey teyże samey nocy z komory wzięli słoniny za zł 5 chleba dziewięcioro wołyńskiego na liściach pieczonego... iagieł garcy pięć zło: 4 facit zł 4? które to złodzieystwo wołał na nich y doniósł braci wszystkim Kunsztu Szewskiego Uczciwy Wawrzyniec Pefsoniak brat rodzony pomienionych Sołoniaków. Sąd tedy z Panowie Cechmistrze z bracią tegoż cechu donieśli do Urzędu y Sądu których szukawszy y sprowadziwszy pomienionych Sołoniaków y Zdyba do tegoż złodzieystwa przyznali się, którym Sąd za to złodzieystwo takowy dekret naznacza: naprzód Michałowi Sołoniakowi który będąc iuż Magistrem a do tego złodzieystwa przystępował y prawie podbudził y partyi był więc ma dać pomienioney Soleckiey za tę szkodę złotych dwadzieścia grzywien cechowi sześć sądowi grzywien pięć a rzemiosła poko w Kraśniku będzie robić niema, Sąd zaś maiąc wzgląd na Adama Sołoniaka lubo on kradł ale że na ten czas ieszcze niemiał doskonałego rozumu gdyż się rzemiosła dopiero począł uczyć iednak takową winę ma ponieść ażeby cały rok rzemiosła nierobił a po wyjściu roku do cechu do prawa bratem stołowym tylko naymłodszym..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "495",
        "pagina": "pag. 242v",
        "data_rok": "1745",
        "osoby_i_podmioty": (
            "Michał Sołoniak; Adam Sołoniak; Bartłomiej Zdyb; Wawrzyniec Pefsoniak; Adam Pefsoniak; Maryanna Solecka; Agnieszka Furmanowa; "
            "Stanisław Kilianek (Uczciwy, komplanator); Augustyn [Piotrowczyk?] (komplanator); Jan Cielej (komplanator); Maciej Jaroszłowicz [Jaraszekiewicz?] (Uczciwy); Maryanna Jaroszłowiczowa (małżonka Macieja); "
            "Maryanna Konopkówna (córka Wojciecha Konopki); Wojciech Konopka (nieboszczyk); Mikołaj Nowaczek (Uczciwy, spłacający)"
        ),
        "kategoria": "Dokończenie wyroku na Sołoniaków i Zdyba / Komplanacja po spaleniu chałupy Jaroszłowiczów (15 zł) / Kwitacja Konopkówny (16 zł)",
        "opis_sprawy": (
            "1) Dokończenie wyroku na szajkę: Michał Sołoniak płaci Soleckiej 10 zł 18 gr, Bartłomiej Zdyb płaci 13 zł i 6 grzywien cechowi, Wawrzyniec Pefsoniak za zatajenie kradzieży 18 dni? / 18 zł i 6 grzywien cechowi + 4 grzywny sądowi i 3 dni więzienia; Adam Pefsoniak ma złożyć 12 zł na konto cechu. "
            "2) Komplanacja za udziałem Stanisława Kilianka, Augustyna i Jana Cieleja między Maciejem Jaroszłowiczem a żoną Maryanną po spaleniu chałupy (złożenie 15 zł). "
            "3) Kwitacja Maryanny Konopkówny (córki nieboszczyka Wojciecha Konopki z przedmieścia Piasek) z odbioru 16 zł z kwatery pola od Uczciwego Mikołaja Nowaczka."
        ),
        "kwoty_i_podatki": "10 zł 18 gr (Michał Sołoniak); 13 zł + 6 grzywien (Zdyb); 12 zł (Adam Pefsoniak); 15 zł (komplanacja Jaroszłowiczów); 16 zł (Konopkówna)",
        "transkrypcja": (
            "242v\n"
            "...[do]kładać złotych 10 y groszy 18 cechowi grzywien siedm. Bartosz Zdyb ma dać tymże Aktorkom zł 13 grzywien sześć, Wawrzyniec zaś Pefsoniak że o tym złodzieystwie wiedział... od lat ośmnastu a niedoniosł tylko był przez ten czas dać do cechu grzywien sześć sądowi grzywien cztery y więzienia trzy dni [cztery dni], ci zaś obwinieni póty z więzienia niewynidą poko nieuspokoią to wszystko co iest w dekrecie opisane, Adama Pefsoniaka maiąc rzekomo z kommissarskiey rzeczy dać cechowi złotych dwanaście a do tych czas nieoddał przeto każą maią oszacować y sprzedać y te złotych dwanaście...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Rogationum Proxima Anno Dni 1745\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwi Stanisław Kilianek Augustyn [Piotrowczyk?] y Jan Cielej będący proszeni na komplanacyą... między Maciejem Jaroszłowiczem [Jaraszekiewiczem?] a żoną iego Maryanną Jaroszłowiczową miał chałupę która zgorzała. Więc ciż pomienieni swoią komplanacyą uczynili ażeby od... zło: 15 na ręce Jaroszłowicza złożyli piętnaście na tychże... tych zło: 15 nie maią się iuż do kwatery pola interesować ani sukcessorowie ich.\n"
            "Sub Eodem Actu\n"
            "Niżey na podpisie wyrażona zeznawam skryptem moim iż legowany dług od nieboszczyka oyca mego Wojciecha Konopki na kwaterze pola na przedmieściu Piasku leżącey... na którey iest sukcessorką naturalną Maryanna Konopkówna... widząc przed sobą męża nieboszczyka z... swoimi dekretami mnie do odebrania przyśpiesza... tego długu niemogąc odebrać a do tego będąc podupadłą w gospodarstwie moim. Zaczym ia za pozwoleniem Urzędu... przyszłego na toż sumę kwaterę oddawam... od Uczciwego Mikołaia Nowaczka któren... pomieniony mocen będzie tey kwatery pola... poko mu złotych szesnaście odda... Mikołaia Nowaczka z odebranych złotych szesnastu kwituię iako pisać nieumieiętna swą ręką kładę Znak Krzyża Świętego Maryanna Konopkówna +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "496",
        "pagina": "pag. 243",
        "data_rok": "1827 (atestacja księgi 1738–1745)",
        "osoby_i_podmioty": (
            "Sąd Pokoju Powiatu Kraśnickiego (atestacja urzędowa); Trybunał Cywilny Województwa Lubelskiego (wzm.); "
            "Doliński (podpis urzędowy Sądu Pokoju Powiatu Kraśnickiego)"
        ),
        "kategoria": "Urzędowa atestacja Sądu Pokoju Powiatu Kraśnickiego z 1827 r. (zamykająca księgę)",
        "opis_sprawy": (
            "Urzędowa atestacja zamknięcia i paginacji Księgi Nr 15 Miasta Kraśnika z lat 1738–1745, sporządzona w wykonaniu polecenia Wysokiego Trybunału Cywilnego Województwa Lubelskiego z dnia 14 lipca 1827 r. (Nr 3076) przez Sąd Pokoju Powiatu Kraśnickiego (podpis: Doliński, z odciśniętą pieczęcią Sądu Pokoju). Stwierdza, że księga obejmuje karty od 1 do 242 włącznie, nowo w półsztuk oprawiona, przy końcu trzy karty po rogach obszarpane i nadbutwiałe, jednak całe."
        ),
        "kwoty_i_podatki": "Brak (atestacja archiwalno-sądowa z 14 VII 1827 r., Nr 3076)",
        "transkrypcja": (
            "243\n"
            "Ninieyszą Księgę Nro 15. Miasta Kraśnika Dekreta Manifesta Wizye Intromissye y rezygnacye do Bractwa Różańca Świętego od Roku 1738. do 1745. Obeymuiącą Karty od 1. do Nro 242. włącznie liczbą oznaczyłem z tym nadmienieniem iż karty w tey księdze nadbutwiałe, iednak całe, tylko przy końcu kart trzy po rogach obszarpane Nowo w półsztuk oprawne (wskutek polecenia Wysokiego Trybunału Cywilnego Woiewództwa Lubelskiego z daty 14. Lipca 1827 Nro 3076. przy podpisaniu y przyciśnieniu Pieczęci Sądu Pokoiu Powiatu Kraśnickiego dopełniono\n"
            "fx [?] Doliński S. P. P. Kraś\n"
            "[Pieczęć tuszowa Sądu Pokoju Powiatu Kraśnickiego]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "497",
        "pagina": "Metryka końcowa (1959)",
        "data_rok": "1959 (mikrofilm)",
        "osoby_i_podmioty": "Brak podmiotów historycznych (metryka końcowa mikrofilmu WAP Lublin z 22 X 1959 r.)",
        "kategoria": "Metryka końcowa mikrofilmu (AP Lublin)",
        "opis_sprawy": (
            "Karta końcowa mikrofilmu nr 110364 sporządzonego przez Laboratorium Mikrofilmowe Archiwum Dokumentacji Mechanicznej dla Wojewódzkiego Archiwum Państwowego w Lublinie dnia 22 października 1959 r. (Akta Miasta Kraśnika, nr tomu 15)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "WOJEWÓDZKIE\n"
            "ARCHIWUM PAŃSTWOWE\n"
            "LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 15\n"
            "NR MIKROFILMU 110364\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\n"
            "Koniec\n"
            "DN. 22 M-C 10 ROK 1959 r."
        ),
        "link_swa": LINK_SWA,
    },
]

data = part19 + records_part20
out_path = "/home/ubuntu/workspace/Gen/main_data_j31_part20.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(data)} rekordów (skany 1-{len(data)}).")
