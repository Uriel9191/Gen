#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 5 Jednostki 27 (skany 101-125 z 157, fol. 49v-61v, rok 1701).
Dopisuje 25 skanow (#101-#125) do main_data_j27_part4.json -> main_data_j27_part5.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990213"

with open("main_data_j27_part4.json", "r", encoding="utf-8") as f:
    records = json.load(f)

assert len(records) == 100, f"Oczekiwano 100 rekordow z Partii 4, jest {len(records)}"

new_records = [
    {
        "nr_skanu": "101",
        "pagina": "fol. 49v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Franciszek Smoczek], [Stanisław Maziarzyk], [Marianna Maziarzykowa], [Kazimierz Maziarzyk], [Jan Posoniak?], [Stanisław Łaskowski?], [Sławetny Pan Wojciech Grzymałowski Rezydent Kraśnicki], [Katarzyna Nowacka], [Wojciech Nowacki Lentwójt Kraśnicki], [Niewierny Herszko Arendarz Obywatel Kraśnicki]",
        "kategoria": "Inkwizycja / Kwitacja",
        "opis_sprawy": "Dokończenie zeznania Franciszka Smoczka z Wyżnicy w sprawie bójki Stanisława Maziarzyka i Jana Posoniaka?. Poniżej Sub Eodem Actu: rezydent Wojciech Grzymałowski i Katarzyna Nowacka (wdowa po lentwójcie Wojciechu Nowackim) kwitują arendarza Żyda Herszka z sumy 2230 zł z dawnego kontraktu i dekretu pod zakładem 400 grzywien.",
        "kwoty_i_podatki": "2230 zł (kwitacja), zakład 400 grzywien",
        "transkrypcja": (
            "[fol. 49v]\n"
            "...[Franciszka Smoczka]... Stanisława Maziarzyka, [Jana Posoniaka?]... Ultra nihil Juramento corporali.\n\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi Sławetny Pan Wojciech Grzymałowski "
            "Rezydent Kraśnicki y Katarzyna Nowacka niegdy Sławetnego Pana Wojciecha Nowackiego Lentwójta Kraśnickiego "
            "małżonka... domu... w mieście Kraśniku sukcesorowie jasnie, jawnie, dobrowolnie zeznali... "
            "Niewiernego Herszka Arendarza Obywatela Kraśnickiego w sprawie summy dwóch tysięcy dwóchset i trzydziestu "
            "złotych... z kontraktu między sobą... pod zakładem czterechset grzywien..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "102",
        "pagina": "fol. 50r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Wojciech Grzymałowski], [Katarzyna Nowacka], [Żyd Herszko], [Pracowity Grzegorz Parobek?], [Stanisław Maziarzyk], [Kazimierz Maziarzyk], [Uczciwy Wojciech Kłopot], [Szymon Justek], [Uczciwy Stanisław Luterak mieszczanin Kraśnicki]",
        "kategoria": "Kwitacja / Dekret / Manifestacja",
        "opis_sprawy": "Zakończenie kwitacji W. Grzymałowskiego i K. Nowackiej z Żydem Herszkiem. Dekret w sprawie Grzegorza Parobka? przeciw Kazimierzowi Maziarzykowi (nakaz opłaty abusu i grzywien). Manifestacja Wojciecha Kłopota o złożenie do sekwestru 10 zł z komplanacji z Szymonem Justkiem. Początek protestacji Stanisława Luteraka.",
        "kwoty_i_podatki": "10 zł do sekwestru",
        "transkrypcja": (
            "[50.]\n"
            "...in decretis specificatis quam plenissima et perfectissima.\n\n"
            "W sprawie z Aktów między Pracowitym [Grzegorzem Parobkiem?] u Stanisława Maziarzyka Obywatela "
            "Kraśnickiego... a Kazimierzem Maziarzykiem pozwanym... aby pro abusu... oddał... sub poenis Officii Arbitrariis.\n\n"
            "Do Urzędu y Akt niniejszych w osobie swojej stanąwszy Uczciwy Wojciech Kłopot... manifestował się "
            "iż złotych dziesięć według komplanacji między sobą a Szymonem Justkiem... do sekwestru złożył.\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobach swych przyszedłszy "
            "Uczciwy Stanisław Luterak mieszczanin Kraśnicki..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "103",
        "pagina": "fol. 50v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Stanisław Luterak], [Szymon Zdeba?], [Katarzyna Zdebowa], [Uczciwy Jan Strawiński Obywatel Kraśnicki], [Katarzyna Strawińska], [Uczciwy Tomasz Kowalczyk mieszczanin Kraśnicki], [Honestus Joseph Wilk młynarz Kraśnicki], [Szymon Justek], [Moszko Żyd], [Jan Barankowicz Wójt Kraśnicki], [Wojciech Kłopot]",
        "kategoria": "Protestacja i obdukcja / Oblig / Areszt",
        "opis_sprawy": "Dokończenie protestacji S. Luteraka i Szymona Zdeby? w imieniu żony Katarzyny przeciw Janowi Strawińskiemu i jego żonie Katarzynie o pobicie (z obdukcją ran na łopatce, ręce, czole i ustach). Wpis długu Tomasza Kowalczyka na św. Jana 1701. Areszt położony przez bedela na dobrach młynarza Józefa Wilka na rzecz Szymona Justka i Żyda Moszka (15 zł i 10 zł).",
        "kwoty_i_podatki": "areszt na 15 zł i 10 zł",
        "transkrypcja": (
            "[50v]\n"
            "...[Stanisław Luterak] y Szymon [Zdeba?]... przeciwko Uczciwemu Janowi Strawińskiemu Obywatelowi "
            "Kraśnickiemu y Katarzynie małżonkom... o pobicie żony... na łopatce stłuczony, na ręce... raz krwawy wzdłuż...\n\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej stanąwszy "
            "Uczciwy Tomasz Kowalczyk mieszczanin Kraśnicki zeznał iż przy nim zostaje długu... "
            "na święto świętego Jana 1701 gotowym być declarował.\n\n"
            "Videatur hoc loco Arrestum per Bedellum Juratum Civitatis imposita ex parte Honesti Josephi Wilka "
            "młynarza Kraśnickiego... na rzecz Uczciwego Szymona Justka y Żyda Moszka... złotych piętnaście... "
            "Uczciwego Pana Jana Barankowicza... złotych dziesięć... Wojciecha Kłopota..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "104",
        "pagina": "fol. 51r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Honestus Simon Zdeba?], [Honestus Thomas Wójtowicz?], [Bartłomiej Kłopot?], [Jan Strawiński], [Janek Starzyna], [Anna Macałowa], [Marianna Starzyna]",
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Actum z 9 V 1701 (poniedziałek nazajutrz po św. Stanisławie): zeznania trzech świadków (Bartłomiej Kłopot?, Anna Macałowa i Marianna Starzyna) z instancji Szymona Zdeby? o gwałtownej bójce w chałupie Jana Strawińskiego na ogrodzie Kowalikowskim, gdzie Zdebowa była wypychana z izby i bita gałęzią wierzbową.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[51.]\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Secunda in Crastino Festi "
            "Sancti Stanislai Episcopi Anno Domini Millesimo Septingentesimo Primo.\n"
            "1mus Testis: Ex Instantia Honesti Simonis [Zdeba?] et Honesti Thomae [Wójtowicz?]: "
            "[Bartłomiej Kłopot?]... widziałem płot na ogrodzie Kowalikowskim niedaleko chałupki... "
            "gdzie Strawiński mieszka... hałas... Janek Starzyna wyrwał gałąź y bił po różnych częściach ciała... tacto pectore.\n"
            "2dus Testis: Ex Instantia Eiusdem: Anna Macałowa... Recognovit: rok przed tym... słyszałam hałas "
            "w chałupie u Strawińskiego... że Zdebowa wypychali y uderzył kijem kilka razy... tacto pectore.\n"
            "3tius Testis: Marianna Starzyna Recognovit: w piątek niedawno przeszły wyszedłszy z domu swego "
            "słyszałam hałas gwałtowny u Pana Strawińskiego... gałęzią wierzbową bił..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "105",
        "pagina": "fol. 51v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Marianna Starzyna], [Andrzej Kowalik?], [Uczciwy Jan Strawiński rzeźnik Kraśnicki], [Szymonowa Zdebowa], [Szymon Zdeba], [Stachowicz], [Matkowicz], [Uczciwy Szymon Surtek? winiarz], [Jadwiga Surtkowa]",
        "kategoria": "Inkwizycja / Protestacja / Dylacja / Zapis",
        "opis_sprawy": "Dokończenie zeznania Marianny Starzyny oraz 4. świadek Andrzej Kowalik? z instancji Jana Strawińskiego. Protestacja rzeźnika Jana Strawińskiego przeciw Szymonowej Zdebowej. Odroczenie sprawy Szymona Zdeby z Janem Strawińskim oraz kontumacja Stachowicza z instancji Matkowicza. Poniżej Actum z 10 V 1701 (wtorek po św. Stanisławie): początek zapisu Szymona Surtka? i jego żony Jadwigi.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[51v]\n"
            "...tacto pectore.\n"
            "4tus Testis: Ex Instantia Joannis Strawiński: [Andrzej Kowalik?] Recognovit w piątek niedawno przeszły "
            "przyszła chałupniczka Szymonowa Zdebowa do Strawińskiego...\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych w osobie swojej stanąwszy Uczciwy Jan Strawiński rzeźnik Kraśnicki "
            "protestował się przeciwko pomienionej Szymonowej Zdebowej...\n"
            "Między Uczciwym Szymonem Zdebą aktorem o krzywdę żony swojej a Janem Strawińskim pozwanym... terminum conservatur.\n"
            "Honestus Stachowicz ex Instantia Honesti Matkowicz Contumax.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Tertia post Festum Sancti "
            "Stanislai Episcopi proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi w osobach swoich stanąwszy "
            "Uczciwy Szymon [Surtek?] winiarz Przedmieszczanin Kraśnicki y Jadwiga małżonkowie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "106",
        "pagina": "fol. 52r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Szymon Surtek], [Jadwiga Surtkowa], [Wojciech Kłopot], [Szymon Kłopot], [Krystyna Furklina wdowa], [Stefan Cieszkowic Ławnik], [Adam Chmielowicz Pisarz], [Agnieszka Zdebowa], [Szymon Zdeba], [Jan Strawiński]",
        "kategoria": "Zapis / Obdukcja lekarska",
        "opis_sprawy": "Dokończenie zapisu Szymona Surtka i Jadwigi (wzmiankowani Wojciech Kłopot, Szymon Kłopot i wdowa Krystyna Furklina, odwołanie do aktu z czerwca 1700 r.). Poniżej Actum z 11 V 1701 (środa po św. Stanisławie): oględziny ciężko pobitej Agnieszki Zdebowej w izbie szpitalnej przez ławnika Stefana Cieszkowica i pisarza Adama Chmielowicza. Na dole nagłówek z 12 V 1701 (czwartek przed Zielonymi Świątkami).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[52.]\n"
            "...[Wojciecha Kłopota]... [Szymona Kłopota]... Krystyny Furkliny wdowy... Anno 1700...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quarta post Festum Sancti "
            "Stanislai Episcopi et Martyris proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Videatur hoc loco Visio Aegritudinis et Valetudinis Honestae Agnetis Zdebina [Szymonowej Zdebowej] "
            "per Famatos Stephanum Cieszkowic Scabinum et Adamum Chmielowicz Notarium Juratum... "
            "w izbie szpitalnej leżącej pomienionej Agnieszki Zdebowej... przez Jana Strawińskiego pobitej...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quinta Ante Festum Solennia Sacri "
            "Pentecosten Anno Domini Millesimo Septingentesimo Primo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "107",
        "pagina": "fol. 52v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Andrzej Panek], [Honestus Thomas Zdebik?], [Uczciwy Szymon Łęcki?], [Katarzyna z Wyżnicy], [Jan Bartosz?]",
        "kategoria": "Protestacja i obdukcja",
        "opis_sprawy": "Protestacja Andrzeja Panka przeciw Tomaszowi Zdebikowi? o pobicie wraz z obdukcją ran (krwawe sińce na lewej ręce, ramieniu, piersiach, boku i głowie). Poniżej Actum z 13 V 1701 (piątek przed Zielonymi Świątkami): protestacja Szymona Łęckiego? i Katarzyny z Wyżnicy przeciw Janowi Bartoszowi? o niedotrzymanie umowy, oraz początek protestacji Tomasza.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[52v]\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Uczciwy Andrzej Panek solennie protestował się przeciwko Honestum [Thomam Zdebik?]... "
            "na lewej ręce raz krwawy wzdłuż, na ramieniu lewej ręki dwie rany sine spuchłe...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Sexta Ante Festum Solennia Sacri "
            "Pentecosten Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Uczciwy Szymon [Łęcki?] z Katarzyną z [Wyżnicy?] małżonką solennie protestował się przeciwko "
            "Uczciwemu Janowi [Bartoszowi?]...\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy Uczciwy Tomasz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "108",
        "pagina": "fol. 53r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Tomasz], [Wawrzyniec Cieszkowicz?], [Uczciwa Zofia Skibina wdowa], [Adam Skiba], [Uczciwa Krystyna Łopatka?], [Anna Ropina], [Jan Ropa], [Uczciwa Krystyna]",
        "kategoria": "Protestacja i obdukcja",
        "opis_sprawy": "Dokończenie protestacji Tomasza przeciw Wawrzyńcowi Cieszkowiczowi? o łąkę i grunt. Poniżej Sub Eodem Actu: Zofia Skibina (wdowa po Adamie Skibie) protestuje przeciw Krystynie Łopatce? i jej córce Annie (żonie Jana Ropy) o pobicie i podrapanie (obdukcja ran na twarzy, ręce i łopatce). Na dole początek protestacji wdowy Krystyny.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[53.]\n"
            "...[Wawrzyńcowi Cieszkowiczowi?]... o grunt...\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej stanąwszy "
            "Uczciwa Zofia niegdy Adama [Skiby?] mieszczanina Kraśnickiego wdowa solennie protestowała się "
            "przeciwko Uczciwej [Krystynie Łopatce?] matce y córce Annie Uczciwego Jana [Ropy?] małżonce... "
            "na prawej stronie gęby raz krwawy... na ręce lewej raz spuchły siny...\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Uczciwa Krystyna... wdowa mieszczka Kraśnicka solennie protest..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "109",
        "pagina": "fol. 53v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Krystyna], [Tomasz], [Spectabilis ac Honoratus Albertus Grzymałowski Consul Crasnicensis], [Infidelis Herszko Herszkowicz incola Crasnicensis], [Laboriosus Mathias Barniak? de Villa Rzeczyca], [Wojciech Chmiel]",
        "kategoria": "Protestacja i obdukcja",
        "opis_sprawy": "Dokończenie protestacji wdowy Krystyny o bochenek chleba i pobicie. Wpis protestacji burmistrza Wojciecha Grzymałowskiego przeciw Żydowi Herszkowi Herszkowiczowi o znieważenie i pobicie w mieście. Poniżej Sub Eodem Actu: pracowity Maciej Barniak? ze wsi Rzeczyca protestuje przeciw Wojciechowi Chmielowi o najście i pobicie.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[53v]\n"
            "...o bochenek chleba... na piersiach... tacto pectore...\n\n"
            "Sub Eodem Actu.\n"
            "Videatur hoc loco Spectabilis ac Honorati Alberti Grzymałowski Consulis Crasnicensis contra Infidelem "
            "Herszko Herszkowicz incolam Crasnicensem protestatio cum visione facta...\n\n"
            "Sub Eodem Actu.\n"
            "Laboriosus Mathias [Barniak?] de Villa Rzeczyca przyszedłszy protestował się przeciwko [Wojciechowi Chmielowi?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "110",
        "pagina": "fol. 54r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Maciej Barniak?], [Pracowity Wojciech Ambrozik? de Villa Wierzbica?], [Jan Chmiel?], [Honesta Anna Wójtówna? de Wilkołaz], [Marina Chmielowa?], [Uczciwy Adam Zdeb mieszczanin Kraśnicki], [Zofia Zdebowa], [Uczciwa Krystyna Lenartka wdowa], [Anna Lenartka]",
        "kategoria": "Protestacja i obdukcja",
        "opis_sprawy": "Dokończenie obdukcji Macieja Barniaka?. Protestacja Wojciecha Ambrozika? z Wierzbicy? przeciw Janowi Chmielowi?. Odesłanie do obdukcji Anny Wójtówny? z Wilkołaza przeciw Chmielowej?. Poniżej Actum z 18 V 1701 (środa po Zielonych Świątkach): Adam Zdeb w imieniu żony Zofii prosi o wysłanie woźnego na obdukcję ran zadanych przez Krystynę Lenartkę i jej córkę Annę.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[54.]\n"
            "...na głowie, na prawej ręce...\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Pracowity Wojciech [Ambrozik?] de Villa [Wierzbica?] solennie protestował się przeciwko [Janowi Chmielowi?]...\n\n"
            "Videatur hoc loco Obductio facta Honestae [Annae Wójtówny?] de Wilkołaz contra [Marinam Chmielową?]...\n\n"
            "Actum Feria Quarta post Festum Solennia Sacri Pentecosten proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Uczciwy Adam Zdeb mieszczanin Kraśnicki... żony swej Zofiej... przeciwko Uczciwej Krystynie [Lenartce?] "
            "wdowie matce y Annie córce jej..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "111",
        "pagina": "fol. 54v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Stefan Cieszkowic Ławnik], [Adam Michał Chmielowicz Pisarz], [Zofia Zdebowa], [Krystyna Lenartka], [Anna Lenartka], [Laboriosus Albertus Anczarek de Wilkołaz], [Honestus Jacobus Sobol suburbanus Crasnicensis], [Jakub Dąbrowski], [Piotr Sienkiewicz?], [Chmiel], [Honestus Jacobus Młynarczyk]",
        "kategoria": "Obdukcja / Inkwizycja",
        "opis_sprawy": "Obdukcja ran Zofii Zdebowej dokonana przez ławnika Stefana Cieszkowica i pisarza Adama Michała Chmielowicza. Poniżej Sub Eodem Actu: zeznania świadków Jakuba Sobola i Jakuba Młynarczyka z instancji Wojciecha Anczarka z Wilkołaza w sprawie porąbania go szablą przez Chmiela przed domem Piotra Sienkiewicza? podczas jarmarku.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[54v]\n"
            "...Sławetnego Pana Stefana Cieszkowica Ławnika, Adama Michała Chmielowicza Pisarza... "
            "dłonie spuchnięte, sine znaki...\n\n"
            "Sub Eodem Actu.\n"
            "1. Ex Instantia Laboriosi Alberti Anczarek de Wilkołaz. Testis: Honestus Jacobus Sobol suburbanus Crasnicensis "
            "Recognovit: w jarmark przed domem stanęliśmy z młynarzem Jakubem Dąbrowskim przed [Piotrem Sienkiewiczem?]... "
            "wyszedł Wojciech Anczarek y Chmiel z domu... dobywszy szabli rąbnął Chmiel... Ultra nihil sciens.\n"
            "2dus Testis ex Instantia Eiusdem: Honestus Jacobus Młynarczyk Recognovit: widziałem kiedy Wojciech Anczarek "
            "wyszedł od [Piotra Sienkiewicza?] z Chmielem... porwał się Chmiel z szablą... Ultra nihil."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "112",
        "pagina": "fol. 55r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Jakub Młynarczyk], [Piotr Barankowicz?], [Uczciwy Tomasz Jagiełka Przedmieszczanin Kraśnicki], [Antoni Jagiełka], [Uczciwy Augustyn Pielaszkowicz mieszczanin Kraśnicki]",
        "kategoria": "Inkwizycja / Protestacja i obdukcja",
        "opis_sprawy": "Dokończenie zeznania Jakuba Młynarczyka. Poniżej Sub Eodem Actu: Tomasz Jagiełka w imieniu syna Antoniego protestuje przeciwko mieszczaninowi Augustynowi Pielaszkowiczowi o pobicie syna we wtorek w Zielone Świątki na polu koło Kopanin (z obdukcją ran na ręce, kciuku, za uchem, na twarzy i na lewej nodze).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[55.]\n"
            "...przy chlebie na rynku przed [Piotrem Barankowiczem?]... Ultra nihil sciens.\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Uczciwy Tomasz Jagiełka Przedmieszczanin Kraśnicki imieniem syna swego Antoniego protestował się... "
            "przeciwko Uczciwemu Augustynowi Pielaszkowiczowi mieszczaninowi Kraśnickiemu, iż on we wtorek świąteczny "
            "w polu koło Kopanin pobił... na lewej ręce, w kciuku, za uchem lewym raz stłuczony y siny, "
            "na prawej stronie gęby spuchła, w lewej nodze stłuczenie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "113",
        "pagina": "fol. 55v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Tomasz Jagiełka], [Augustyn Pielaszkowicz], [Uczciwy Andrzej Panek], [Tomasz Zdebik], [Zofia Zdebowa], [Adam Zdeb], [Krystyna Lenartka], [Anna Lenartka], [Jan Konieczek], [Sebastian Konieczek], [Elżbieta Skibowa? wdowa], [Stanisław Dańkowski?], [Jan Rycerski?]",
        "kategoria": "Dylacja / Protestacja",
        "opis_sprawy": "Dokończenie protestacji T. Jagiełki. Cztery wpisy procesowe: 1) Andrzej Panek przeciw Tomaszowi Zdebikowi o wymierzenie gruntu (dylacja inkwizycji); 2) Zofia Zdebowa (z mężem Adamem Zdebem) przeciw Krystynie i Annie Lenartkom o pobicie; 3) Jan Konieczek (syn Sebastiana) przeciw Elżbiecie Skibowej? wdowie o ogród; 4) Tomasz Jagiełka przeciw Augustynowi Pielaszkowiczowi (dylacja obdukcji). Na dole protestacja Stanisława Dańkowskiego? przeciw Janowi Rycerskiemu?.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[55v]\n"
            "...protestatur, offerens se.\n\n"
            "W sprawie z Aktów między Uczciwym Andrzejem Pankiem Przedmieszczaninem Kraśnickim aktorem z jednej "
            "a Tomaszem Zdebikiem... datur dilatio inkwizycji, terminum conservatur peremptorius.\n\n"
            "W sprawie z Aktów między Uczciwą Zdebową Adama Zdeba małżonką... a Krystyną Lenartką matką y córką jej Anną "
            "pozwanymi o pobicie... datur dilatio inkwizycji.\n\n"
            "W sprawie z Aktów między [Janem Konieczkiem] niegdy Sebastiana Konieczka synem a Uczciwą [Elżbietą Skibową?] "
            "wdową o ogród...\n\n"
            "W sprawie z Aktów między Uczciwym Tomaszem Jagiełkiem aktorem o pobicie syna swego a Augustynem Pielaszkowiczem "
            "datur dilatio productionis obductionis.\n\n"
            "Videatur hoc loco Protestatio facta per Stanislaum [Dańkowski?] contra Joannem [Rycerski?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "114",
        "pagina": "fol. 56r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Tomasz Zdebik Przedmieszczanin Kraśnicki], [Wojciech Kurdup], [Uczciwy Andrzej Panek], [Jakub Lis], [Jakub Młynarczyk], [Wojciech Skibka?]",
        "kategoria": "Protestacja",
        "opis_sprawy": "Sub Eodem Actu: Tomasz Zdebik przedmieszczanin kraśnicki, dziedzic roli na Przedmieściu Góra po Wojciechu Kurdupie i Andrzeju Panku (z komplanacji na 160 zł), protestuje przeciw Andrzejowi Pankowi o naruszenie miedzy i płotu w obecności sąsiadów Jakuba Lisa, Jakuba Młynarczyka i Wojciecha Skibki?.",
        "kwoty_i_podatki": "160 zł (wzmianka dawnej komplanacji)",
        "transkrypcja": (
            "[56.]\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Uczciwy Tomasz Zdebik Przedmieszczanin Kraśnicki na Przedmieściu Góra nazwanym... niegdy Wojciecha Kurdupa... "
            "po dekrecie komplanacji na złotych sto sześćdziesiąt... solennie protestował się przeciwko Uczciwemu "
            "Andrzejowi Pankowi Przedmieszczaninowi Kraśnickiemu... o miedzę y płot... przy sąsiadach: "
            "Jakuba Lisa, Jakuba Młynarczyka, Wojciecha [Skibki?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "115",
        "pagina": "fol. 56v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Honestus Stanislaus Dudek], [Honestus Stanislaus Szafranek], [Uczciwy Jan Rycerski?], [Honestus Thomas Kępka?], [Honesta Christina Lenartka Mater], [Anna Lenartka Filia], [Adamowa Zdebowa], [Honesta Eva Laskowska? vidua], [Pan Barankowicz], [Petronella Foxowa?]",
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Actum z 23 V 1701 (poniedziałek nazajutrz po św. Trójcy): zeznanie Stanisława Szafranka w sprawie Stanisława Dudka przeciw Janowi Rycerskiemu?. Następnie zeznania trzech świadków (Tomasz Kępka?, Ewa Laskowska? wdowa, Petronella Foxowa?) w sprawie bójki na rynku między Krystyną i Anną Lenartkami a Adamową Zdebową o bochenek chleba.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[56v]\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Secunda in Crastino Festi "
            "Sanctissimae et Individuae Trinitatis Anno Domini Millesimo Septingentesimo Primo.\n"
            "Ex Instantia Honesti Stanislai Dudek: Honestus Stanislaus Szafranek Recognovit: "
            "w niedzielę przyszedłszy... kiedy Uczciwy Jan [Rycerski?]...\n\n"
            "1mus Testis Honestus Thomas [Kępka?] ex Instantia Honestae Christinae Lenartka Matris et Filiae Annae "
            "Recognovit: w jarmark podczas święta św. Trójcy w rynku... Adamowa Zdebowa z Lenartką przy chlebie... "
            "tacto pectore. Ultra nihil sciens.\n"
            "2dus Testis Honesta Eva [Laskowska?] vidua Recognovit: siedząc na rynku pod domem Pana Barankowicza "
            "widziałam że Lenartka upominała się bochenka chleba u Zdebowej...\n"
            "3tius Testis Petronella [Foxowa?] ex Instantia Adamowej Zdebowej Recognovit: w piątek przed świątkami "
            "na rynku widziałam kiedy Lenartka przyszła..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "116",
        "pagina": "fol. 57r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Petronella Foxowa?], [Lenartka], [Adamowa Zdebowa], [Thomas Zdeb], [Honestus Joannes Jasiewicz?], [Panek], [Kurdup], [Marianna Sołtysówna służebnica Tomasza Zdeba]",
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Dokończenie zeznania Petronelli Foxowej w sprawie o bochenek chleba. Następnie zeznania Jana Jasiewicza? i służebnicy Marianny Sołtysówny z instancji Tomasza Zdeba w sprawie zwady i bójki z Andrzejem Pankiem nad górką (z udziałem Kurdupa). Na dole początek dekretu między Andrzejem Pankiem a Tomaszem Zdebem o płot i granicę.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[57.]\n"
            "...[Petronella Foxowa?]... od matki od córki... żadnej rany nie ma.\n\n"
            "Ex Instantia Thomae Zdeb: Honestus Joannes [Jasiewicz?] Recognovit: "
            "we wtorek przed świątkami idąc do górki słyszałem gwałt y swady między Pankiem y Tomaszem Zdebem... "
            "Panek raz czy dwa uderzył, Pan Kurdup przyszedł...\n"
            "Marianna Sołtysówna służebnica Tomasza Zdeba Recognovit: biegnąc Panek pognał nazad... Zdeb trzy razy biczyskiem uderzył...\n\n"
            "W sprawie z Aktów między Uczciwym Andrzejem Pankiem Przedmieszczaninem Kraśnickim z jednej "
            "a Tomaszem Zdebem o naruszenie płotu y granicy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "117",
        "pagina": "fol. 57v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Andrzej Panek], [Tomasz Zdeb], [Marcin Panek], [Marina służebnica Zagórskiego], [Zofia Zdebowa], [Krystyna Lenartka], [Anna Lenartka], [Tomasz Jagiełka], [Augustyn Pielaszkowicz]",
        "kategoria": "Dekret",
        "opis_sprawy": "Dokończenie dekretu Andrzeja Panka z Tomaszem Zdebem (nakaz kompromisu w 14 dni pod zakładem). Dekret w sprawie Andrzeja Panka (ojca) z synem Marcinem Pankiem o 30 zł ze sprzedaży dóbr. Wpis zeznań Mariny służebnicy Zagórskiego. Odesłanie sprawy Zdebów z Lenartkami do zgody oraz nakaz kary w sprawie Tomasza Jagiełki przeciw Augustynowi Pielaszkowiczowi. Na dole nagłówek z 25 V 1701 (środa przed Bożym Ciałem).",
        "kwoty_i_podatki": "30 zł (Andrzej vs Marcin Panek)",
        "transkrypcja": (
            "[57v]\n"
            "...kompromis przed czternastoma dniami... Decreti praesentis vigore.\n\n"
            "W sprawie z Aktów między Uczciwym Andrzejem Pankiem ojcem a Marcinem Pankiem synem pozwanym... "
            "złotych trzydzieści z summy zbytych dóbr od Tomasza Zdeba...\n\n"
            "Ex Instantia Zdebowa Audita Marina Służebnica Zagórskiego jako y Foxowa.\n"
            "Sprawa między Uczciwymi Tomaszem Zdebem y Zofią małżonkami aktorami, a Krystyną Lenartką matką y córką jej [Anną]... "
            "ob spem concordiae remittitur ad primam Juris.\n\n"
            "W sprawie z Aktów między Uczciwym Tomaszem Jagiełkiem o pobicie syna swego aktorem a Augustynem Pielaszkowiczem "
            "pozwanym... aby dał grzywny y koszta prawne...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quarta Pridie Festi Sanctissimi "
            "Corporis Christi Anno Domini Millesimo Septingentesimo Primo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "118",
        "pagina": "fol. 58r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Stanisław Dudek], [Jan Rycerski?], [Uczciwy Andrzej Panek], [Marcin Panek], [Uczciwy Maciej Kłopot Obywatel Kraśnicki], [Sebastian Kłopot], [Zofia z Mazurków Kłopotowa], [Jan Pielaszkowicz], [Paweł Mazurek], [Sławetny Pan Jan Majowski Wójt Kraśnicki]",
        "kategoria": "Dylacja / Zgoda / Kontrakt kupna-sprzedaży",
        "opis_sprawy": "Dylacja inkwizycji w sprawie Stanisława Dudka z Janem Rycerskim?. Ugoda Andrzeja Panka z synem Marcinem (30 zł i 2 zł na piwo). Poniżej Actum z 27 V 1701 (piątek w oktawie Bożego Ciała): początek sprzedaży części dziedzicznej w ćwierci roli Kłopotowskiej (między Janem Pielaszkowiczem a Pawłem Mazurkiem ku granicy Budzynia, z obciążeniem 15 zł u wójta Jana Majowskiego) przez Macieja Kłopota (syna Sebastiana i Zofii z Mazurków).",
        "kwoty_i_podatki": "30 zł i 2 zł; 15 zł długu u wójta J. Majowskiego",
        "transkrypcja": (
            "[58.]\n"
            "W sprawie z Aktów między Uczciwym Stanisławem Dudkiem aktorem a Janem [Rycerskim?] pozwanym... "
            "datur dilatio inkwizycji, terminum conservatur peremptorius.\n\n"
            "W sprawie z Aktów między Uczciwym Andrzejem Pankiem Przedmieszczaninem Kraśnickim ojcem, a Marcinem Pankiem synem "
            "zgoda między sobą... złotych 30 y na piwo złotych 2...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Sexta infra Octavas Sacratissimi "
            "Corporis Christi Anno Domini Millesimo Septingentesimo Primo.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi w osobie swojej stanąwszy "
            "Uczciwy Maciej Kłopot w stanie młodzieńskim będący Obywatel Kraśnicki, niegdy Uczciwego Sebastiana Kłopota "
            "z niegdy Uczciwej Zofiej de gente Mazurkowej spłodzony syn... część swoją dziedziczną w ćwierci roli "
            "Kłopotowska nazwanej między miedzami z jednej Jana Pielaszkowicza a z drugiej Pawła Mazurka do granicy wsi "
            "Budzyń nazwanej... excepto złotych piętnastu od Sławetnego Pana Jana Majowskiego Wójta Kraśnickiego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "119",
        "pagina": "fol. 58v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Maciej Kłopot], [Uczciwy Jan Młynarczyk?], [Anna Kłopotowa siostra], [Honestus Stanislaus Dudek incola Crasnicensis], [Honestus Albertus Machowicz?], [Jan Rycerski?]",
        "kategoria": "Kontrakt kupna-sprzedaży / Inkwizycja",
        "opis_sprawy": "Dokończenie sprzedaży części roli Kłopotowskiej przez Macieja Kłopota siostrze rodzonej Annie Kłopotowej i jej mężowi Janowi Młynarczykowi? za 33 zł polskie. Poniżej Actum z 30 V 1701 (poniedziałek w oktawie Bożego Ciała): zeznanie Wojciecha Machowicza? z instancji Stanisława Dudka o kłótni w kościele podczas kazania między Dudkiem a Rycerskim?.",
        "kwoty_i_podatki": "33 zł polskie",
        "transkrypcja": (
            "[58v]\n"
            "...[Janowi Młynarczykowi?] mieszczaninowi y Annie Kłopotowej siostrze swej rodzonej obojgu małżonkom "
            "za summę złotych polskich trzydzieści y trzy... Venditio quam plenissima et perfectissima.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Secunda infra Octavas Sacratissimi "
            "Corporis Christi Anno Domini Millesimo Septingentesimo Primo.\n"
            "Ex Instantia Honesti Stanislai Dudek incolae Crasnicensis Recognovit Honestus Albertus [Machowicz?] "
            "huc formatus: będąc w kościele w niedzielę na kazaniu Dudek pomieniony gadał... [Rycerski?] rzekł mu cicho... "
            "od diabła jesteś bratem... przy chwale Boskiej..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "120",
        "pagina": "fol. 59r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Stanisław Dudek], [Jan Rycerski?], [Marcin Chudek], [Uczciwy Jan Smółka], [Tomasz Nowaczek], [Uczciwy Jan Grymuza Mieszczanin Kraśnicki]",
        "kategoria": "Dekret / Protestacja",
        "opis_sprawy": "Dekret w sprawie Stanisława Dudka z Janem Rycerskim? o kłótnię w kościele podczas nabożeństwa bractwa (nakaz zgody i umorzenie sprawy). Zapis Marcina Chudka na 3 zł. Dekret w sprawie Jana Smółki przeciw Tomaszowi Nowaczkowi o dług za 7 korcy pszenicy (spłata 30 zł na św. Jana, reszta na Wniebowzięcie NMP). Poniżej Actum z 3 VI 1701 (piątek po oktawie Bożego Ciała): początek protestacji Jana Grymuzy przeciw Żydowi.",
        "kwoty_i_podatki": "3 zł (Chudek); dług za 7 korcy pszenicy (rata 30 zł)",
        "transkrypcja": (
            "[59.]\n"
            "W sprawie z Aktów między Uczciwym Stanisławem Dudkiem aktorem a Janem [Rycerskim?]... "
            "iż w Bractwie... causa ab utroque umorzona.\n\n"
            "Marcin Chudek Janowi [Rycerskiemu?] złotych trzy... oddać powinien.\n\n"
            "W sprawie z Aktów między Uczciwym Janem Smółką aktorem a Tomaszem Nowaczkiem pozwanym o dług "
            "za siedm korcy pszenicy roku teraźniejszego... złotych trzydzieści na czas y święto świętego Jana, "
            "a resztę summy na Wniebowzięcie Panny Maryi... Decreti praesentis vigore.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Sexta post Octavas Sacratissimi "
            "Corporis Christi proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Uczciwy Jan Grymuza Mieszczanin Kraśnicki solennie protestował się przeciwko..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "121",
        "pagina": "fol. 59v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Jan Grymuza], [Kazimierz Kopciński?], [Paweł Rymarczyk Przedmieszczanin Kraśnicki], [Starozakonny Żyd Boruch], [Marcin Chudek]",
        "kategoria": "Protestacja / Dekret / Manifestacja",
        "opis_sprawy": "Dokończenie protestacji Jana Grymuzy przeciw Żydowi o wódkę. Dekret w sprawie wdowy (z opiekunem Kazimierzem Kopcińskim?) przeciw Pawłowi Rymarczykowi o grunt Widorowski (wysłanie deputatów). Manifestacja mieszczanina Jana Grymuzy przeciw Żydowi. Sprawa Żyda Borucha z Marcinem Chudkiem o 15 zł za spust wódki (dylacja inkwizycji).",
        "kwoty_i_podatki": "15 zł za spust wódki",
        "transkrypcja": (
            "[59v]\n"
            "...[Jana Grymuzy]... o wódkę... de damnis et expensis.\n\n"
            "W sprawie z Aktów między Sławetną... wdową z asystencją Uczciwego Kazimierza [Kopcińskiego?] brata swego "
            "opiekuna z jednej, a Uczciwym Pawłem Rymarczykiem Przedmieszczaninem Kraśnickim o odstąpienie gruntu... "
            "na grunt Widorowski deputowanych... Decreti praesentis vigore.\n\n"
            "Honestus Joannes Grymuza, Civis Crasnicensis, manifestatur contra Infidelem Judaeum de sui temeraria vexatione.\n\n"
            "W sprawie z Aktów między Starozakonnym Żydem Boruchem aktorem z jednej a Uczciwym Marcinem Chudkiem... "
            "o niezapłacenie spustu wódki złotych piętnaście... datur dilatio inkwizycji, terminum conservatur."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "122",
        "pagina": "fol. 60r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Honestus Joannes Nowak?], [Adamus Połokowicz Consul Crasnicensis], [Starozakonny Pinchas Markowicz], [Józef Macała Przedmieszczanin Kraśnicki], [Starozakonny Pinchas Dawidowicz Arendarz Kraśnicki], [Jacek Macała Rzeźnik Mieszczanin Kraśnicki], [Stefan Cieszkowic Ławnik], [Adam Michał Chmielowicz Pisarz], [Wawrzyniec Kochanowski Obywatel Kraśnicki], [Maciej Mogiłak sługa], [Niewierny Hersz Lewkowic Szkolnik Synagogi Kraśnickiej]",
        "kategoria": "Protestacja / Dekret / Przysięga w bożnicy",
        "opis_sprawy": "Actum z 6 VI 1701: protestacja Jana Nowaka? przeciw rajcy Adamowi Połokowiczowi. Actum z 17 VI 1701 (piątek przed św. Janem Chrzcicielem): sprawa Pinchasa Markowicza z Józefem Macałą o miód i wódkę. Poniżej Actum z 17 VI 1701 (św. Wita i Modesta): arendarz Pinchas Dawidowicz w sprawie Jacka Macały rzeźnika składa uroczystą przysięgę na Rodał (Torę) w Bożnicy Kraśnickiej w obecności ławnika Stefana Cieszkowica, pisarza A. M. Chmielowicza, W. Kochanowskiego, woźnego M. Mogiłaka oraz szkolnika Hersza Lewkowica.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[60.]\n"
            "Actum Feria Secunda post octavas Corporis Christi proxima Anno Domini 1701.\n"
            "Videatur protestatio Honesti Joannis [Nowak?] contra honoratum Adamum Połokowicz Consulem Crasnicensem...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Sexta Ante Festum Sancti Joannis "
            "Baptistae proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "W sprawie z Aktów między Starozakonnym Pinchasem Markowiczem Obywatelem Kraśnickim z jednej, "
            "a Józefem Macałą Przedmieszczaninem Kraśnickim o dług za miód y wódkę...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Sexta in Festo Sanctorum Viti "
            "et Modesti Martyrum proxima Die 17 mensis Junii Anno Domini Millesimo Septingentesimo Primo.\n"
            "Starozakonny Pinchas Dawidowicz Arendarz Kraśnicki na żądanie Uczciwego Jacka Macały Rzeźnika "
            "Mieszczanina Kraśnickiego, przy bytności Sławetnych Panów Stefana Cieszkowica Ławnika Kraśnickiego, "
            "Adama Michała Chmielowicza Pisarza, Wawrzyńca Kochanowskiego Obywatela Kraśnickiego, Macieja Mogiłaka "
            "sługi Urzędu Wójtowskiego przysięgłego, niewiernego Hersza Lewkowica Szkolnika Synagogi Kraśnickiej... "
            "w Bożnicy Kraśnickiej na Rodał... jurament wykonał, liber ab impetitione pronuntiatur."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "123",
        "pagina": "fol. 60v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Paweł Rymarczyk Mieszczanin Kraśnicki], [Maryna Starobratowa wdowa], [Wojciech Babiarz? Przedmieszczanin Kraśnicki], [Szymon Kurak?], [Uczciwy Kazimierz Kopryk? Mieszczanin Kraśnicki]",
        "kategoria": "Dekret / Kontrakt dzierżawy",
        "opis_sprawy": "Actum z 20 VI 1701 (poniedziałek przed św. Janem Chrzcicielem): 1) Spór Pawła Rymarczyka z wdową Maryną Starobratową; 2) Spór Wojciecha Babiarza? z Szymonem Kurakiem? o siano i przeoranie staja. Poniżej Sub Eodem Actu: wdowa Maryna Starobratowa (z opiekunem Kazimierzem Koprykiem?) puszcza Pawłowi Rymarczykowi w zarobienie swoją rolę dziedziczną na Przedmieściu Zarzyce aż do granic Popkowskich.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[60v]\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Secunda Ante Festum Sancti Joannis "
            "Baptistae proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "W sprawie z Aktów między Uczciwym Pawłem Rymarczykiem Mieszczaninem Kraśnickim a Maryną Starobratową wdową... "
            "Decreti praesentis vigore.\n\n"
            "W sprawie z Aktów między Wojciechem [Babiarzem?] Przedmieszczaninem Kraśnickim aktorem a Szymonem [Kurakiem?] "
            "pozwanym o strzymanie siana względem przeorania staje trzeciego...\n\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi w osobach swoich stanąwszy "
            "Uczciwa Maryna Starobratowa wdowa Przedmieszczka Kraśnicka w przytomności Uczciwego Kazimierza [Kopryka?] "
            "Mieszczanina Kraśnickiego brata swego opiekuna... Uczciwemu Pawłowi Rymarczykowi Mieszczaninowi Kraśnickiemu "
            "rolę swoją własną dziedziczną na Przedmieściu Zarzyce nazwanym od drogi publicznej aż do granic Popkowskich..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "124",
        "pagina": "fol. 61r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Maryna Starobratowa], [Paweł Rymarczyk], [Uczciwa Jadwiga Mazurkowa wdowa], [Tomasz Mazurek], [Uczciwy Marcin Ćwik Wójt Podleski], [Jan Pielaszkowicz], [Paweł Mazurek], [Józef Mazurek]",
        "kategoria": "Kontrakt dzierżawy / Kontrakt kupna-sprzedaży",
        "opis_sprawy": "Dokończenie kontraktu dzierżawy/uprawy na rok 1702 między Maryną Starobratową a Pawłem Rymarczykiem (zakład 14 grzywien). Poniżej: wdowa Jadwiga Mazurkowa (po Tomaszu Mazurku, w asyście wójta podleskiego Marcina Ćwika i Jana Pielaszkowicza) wraz z synami Pawłem i Józefem Mazurkami przystępuje do sprzedaży półćwierci roli na Podlesiu.",
        "kwoty_i_podatki": "zakład 14 grzywien",
        "transkrypcja": (
            "[61.]\n"
            "...do święta świętego Jana roku przyszłego 1702... pod zakładem czternastu grzywien...\n\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi w osobach swoich stanąwszy "
            "Uczciwa Jadwiga niegdy Uczciwego Tomasza Mazurka Przedmieszczanina Kraśnickiego małżonka pozostała wdowa, "
            "z przytomnością Uczciwego Marcina Ćwika Wójta Podleskiego y Jana Pielaszkowicza jako opiekunów y przyjaciół "
            "zaproszonych, tudzież Paweł Mazurek Przedmieszczanin Kraśnicki syn z niegdy Tomaszem Mazurkiem spłodzony "
            "y Józef Mazurek brat jego jasnie, jawnie, dobrowolnie zeznali..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "125",
        "pagina": "fol. 61v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Jadwiga Mazurkowa], [Paweł Mazurek], [Józef Mazurek], [Uczciwy Augustyn Kłopot Przedmieszczanin Kraśnicki], [Matyasz], [Uczciwa Anna Pachowiczowa? wdowa], [Wojciech Roszek?], [Sławetna Ewa Szafrankowa wdowa], [Sławetny Pan Baltazar Szafranek]",
        "kategoria": "Kontrakt kupna-sprzedaży / Dekret",
        "opis_sprawy": "Dokończenie sprzedaży półćwierci roli na Podlesiu przez Jadwigę, Pawła i Józefa Mazurków na rzecz Augustyna Kłopota za 57 zł polskich. Poniżej Actum z 27 VI 1701 (poniedziałek po św. Janie Chrzcicielu): dekret w sprawie Anny Pachowiczowej? wdowy przeciw Wojciechowi Roszkowi? o 3 zł z 1699 r. Na dole początek sprawy Ewy, wdowy po Baltazarze Szafranku (ciąg dalszy na fol. 62r).",
        "kwoty_i_podatki": "57 zł polskich; dług 3 zł z 1699 r.",
        "transkrypcja": (
            "[61v]\n"
            "...półćwierci roli na Podlesiu Przedmieściu Kraśnickim między miedzami z jednej niegdy [Matyasza] "
            "z drugiej strony Augustyna Kłopota kupującego... od drogi publicznej podleskiej aż do Rzeczycy... "
            "Uczciwemu Augustynowi Kłopotowi Przedmieszczaninowi Kraśnickiemu za summę złotych polskich pięćdziesiąt y siedm "
            "w każdy złoty po groszy trzydzieści... Venditio quam plenissima et perfectissima.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Secunda post Festum Sancti Joannis "
            "Baptistae proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "W sprawie z Aktów między Uczciwą Anną [Pachowiczową?] wdową aktorką z jednej a Uczciwym [Wojciechem Roszkiem?] "
            "Mieszczaninem Kraśnickim z roku 1699 aby resztę złotych trzy oddał in instanti sub vadio aliae summae.\n\n"
            "W sprawie z Aktów między Sławetną Ewą niegdy Sławetnego Pana Baltazara [Szafranka] dawnego... pozostałą..."
        ),
        "link_swa": LINK_SWA,
    },
]

records.extend(new_records)
assert len(records) == 125, f"Oczekiwano 125 rekordow, jest {len(records)}"

with open("main_data_j27_part5.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"OK: Zapisano {len(records)} rekordow do main_data_j27_part5.json")
