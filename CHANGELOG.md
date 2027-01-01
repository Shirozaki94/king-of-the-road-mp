# Changelog

## v23 (2027-01-01)
Pentru jocul în doi, prin internet.
- **Al doilea jucător pornește din parcarea de camioane din WestWood.** Gazda rămâne în SouthGate. Cine se conectează e al doilea jucător, și la joc nou, și la CONTINUĂ.
- **Întârzierea nu se mai adună.** Când upload-ul nu ținea pasul, mesajele se strângeau într-o coadă fără limită, iar celălalt jucător rămânea în urmă tot mai mult. Acum modul trimite mai rar cât timp conexiunea e slabă și revine singur. Scrie asta în `net.log` („Internetul nu tine pasul”).
- **De 3-4 ori mai puțin trafic de rețea.** Jocul trimitea la fiecare cadru fișa fiecărui șofer, chiar neschimbată, și poziția fiecărei mașini parcate și a fiecărui tomberon. Acum contează timpul, distanța și ce s-a schimbat, nu cadrele pe secundă.
- **Tasta G** îi dă colegului $1000 de la orice distanță; înainte mergea doar sub 50 m.
- Testat sub Wine, pe o legătură de internet simulată (circa 70 ms dus-întors):

| Upload | v22: cât rămâne în urmă camionul celuilalt | v23 |
|---|---|---|
| nelimitat | 0,02 s (180-215 KB/s) | 0 s (40-65 KB/s) |
| 1 Mbit/s | peste 20 s, în creștere | 0,04 s |
| 0,5 Mbit/s, cu 1% pierderi | nemăsurat | 0,1 s |

- 15 minute de condus, taste la întâmplare, Convoi, Duel, single-player: fără căderi. Netestat pe Windows și pe internet real.

## v22 (2027-01-01)
- **Traficul nu mai dispare dintr-odată.** Când peste două mașini rămâneau blocate undeva, jocul scotea de pe hartă toate mașinile aflate la peste 450 m de jucător, la amândoi, timp de circa 20 de secunde. E o regulă din jocul original, iar de când se vede departe (v19) se și observa. Acum dispar doar mașinile din coadă, și numai dacă sunt la peste 450 m de amândoi jucătorii.
- **Corectură la v21:** scrisesem că traficul dispare când cineva cheamă 911. Nu 911 era cauza, ci coada făcută în spatele camionului blocat.
- Testat sub Wine: cu semnalul de ambuteiaj pornit intenționat, v21 cobora de la 120 la 58 de vehicule, v22 rămâne la 108 din 108. 19 minute de condus cu două camioane, 4 ambuteiaje și 18 apeluri la 911: între 108 și 128 de vehicule tot timpul. Netestat pe Windows.

## v21 (2027-01-01)
Două căderi reparate, găsite conducând două camioane pe drumuri diferite: unul din GreyStone, celălalt din NorthHarbor.
- **GreyStone.** În multiplayer, jocul se închidea imediat ce ajungea cineva în zona GreyStone. Jocul original folosește în multiplayer altă hartă pentru zona aceea (cea din modul Trial), care nu există în lumea deschisă. Toate versiunile de până acum aveau problema.
- **„Internal error 742”.** La clientul care s-a conectat, jocul se putea închide când se elibera un loc de șofer de angajat: modul alegea uneori un camionagiu cu marfa pe camion. Acum alege doar camioane goale. Problema exista din v15.
- Testat sub Wine: eroarea 742 provocată intenționat (versiunea veche se închide, cea nouă nu); două jocuri pornite din GreyStone și NorthHarbor, conduse de un pilot automat: cel din GreyStone a mers 12,9 km într-o sesiune, celălalt doar câțiva km; 150 de secunde de taste la întâmplare, misiunea Convoi, pornire single-player. Fără alte căderi. Netestat pe Windows.

## v20 (2026-12-31)
Misiuni în doi: Convoi și Duel. Doar în multiplayer.
- **Convoi (co-op, automat):** amândoi duceți marfă în același oraș. Dacă livrați la cel mult 3 minute unul de altul, fiecare primește în plus 20% din plata lui.
- **Duel (competitiv, tasta K):** cu marfă spre același oraș, unul apasă K, celălalt acceptă tot cu K în 30 de secunde. Primul care livrează ia în plus 30% din plata lui. Pierzătorul își primește plata normală. În duel nu se dă bonus de convoi. Dacă unul renunță la marfă, duelul se anulează, fără altă penalizare decât amenda obișnuită a jocului.
- **Aceeași comandă la aceeași poartă:** când unul încarcă la o poartă, comanda lui apare și la celălalt, la poarta respectivă, 15 minute. Înainte, porțile ofereau mărfuri diferite pe cele două calculatoare (2 comenzi identice din 88). Merge între două camioane sau între două mașini mici, nu amestecat.
- Pe ecran, sub „COLEG”: unde duce colegul marfa și de la ce poartă o poți lua, avansul în duel, timpul rămas pentru bonusul de convoi.
- Testat sub Wine: ambele misiuni cap-coadă (livrarea a fost provocată prin schimbarea destinației), renunțarea la duel, două minute de condus cu duel activ, taste la întâmplare, pornire single-player. Nicio livrare condusă până la destinație și nimic pe Windows.
- v19 verificat acum și cu jucătorii în orașe diferite (6-7 km): o cursă de 3 minute, fără căderi.

## v19 (2026-12-30)
Toată harta în memorie și distanță de vedere mult mai mare.
- **Toată harta.** Jocul ținea în memorie doar zona ta și vecinele și le descărca pe celelalte. Acum toate zonele se încarcă în fundal după intrarea în lume și rămân încărcate. Valabil și în single-player, dacă pornești din `king_mp_open.exe`.
- **Toate vehiculele existente.** Camioanele AI, poliția, mafia și camioanele de vânzare sunt încărcate toate, oriunde ar fi (circa 180-200, înainte vreo 10-20).
- **Distanța de vedere de 6 ori mai mare:** 5,4 km pe vreme bună (era 540 m), 1,5 km pe vreme rea (era 250 m). Ceața rămâne, dar mult mai departe. Obiectele își păstrează detaliile de 5 ori mai departe.
- **Traficul obișnuit** apare la 350-700 m de tine și dispare la 800 m (era 160-320 m și 330 m), cu cel mult 50 de mașini de calculator (erau 25). E creat tot în jurul jucătorilor, nu pe toată harta.
- **4 GB de memorie** în loc de 2 GB, pe Windows pe 64 de biți. Jocul folosește acum cam 0,8-1 GB.
- **Rețea.** Vehiculele și tomberoanele departe de celălalt jucător își trimit poziția mai rar. Fără asta, consumul creștea de la 70 la 370 KB/s; acum e 72-92 KB/s.
- **Concurenții, poliția și mafia** se aleg după distanță. Jocul îi alegea după ce era încărcat, deci cu toată harta nu mai apărea niciun concurent.
- Limite interne ridicate: numele de obiecte (60.000 -> 400.000), sarcinile (500 -> 5.000), memoria pentru vehicule (12 -> 100 MB), obiectele mobile (peste 300).
- Testat sub Wine: curse de 3-7 minute, 5 minute de taste la întâmplare, ieșire în meniu și a doua sesiune, pornire single-player. Fără căderi. Netestat pe Windows și netestat cu jucătorii în regiuni diferite. În primele zeci de secunde, cât se încarcă harta, jocul poate sacada.

## v18.4 (2026-12-27)
Concurenții merg cât le ține camionul, nu cu o viteză fixă.
- **Viteza vine din camion.** Ținta fiecărui concurent e viteza maximă calculată de joc din motorul, cutia și greutatea camionului lui, cu plafon la 135 km/h. Cât accelerează și cât urcă la deal decide fizica, aceeași ca la jucător.
- **Camioane modificate.** Cam jumătate dintre șoferii de camion au motor (cuplu +40%) și frâne îmbunătățite, iar o parte cauciucuri mai bune. Jocul avea lista de îmbunătățiri pentru fiecare șofer AI, dar era mereu goală. Același șofer are mereu același camion.
- **Fizică și departe.** Un concurent încărcat în joc conduce cu fizică la orice distanță, nu doar lângă jucători.
- **Fără salturi de viteză.** NPC-urile fără fizică accelerează și frânează treptat, iar trecerea la fizică nu le mai taie viteza la 65 km/h.
- **Concurenții foarte departe**, neîncărcați, merg cu 54-73 km/h, după camion (înainte 50 fix).
- **Traficul obișnuit** nu mai are toată lumea aceeași limită: între 61 și 86 km/h, după șofer (înainte 72).
- Măsurat sub Wine: concurenții fac în medie 56-80 km/h, cu vârfuri de 95-122. Peste 110 km/h sunt 5% din timp, peste 130 niciodată. Netestat pe Windows.

## v18.3 (2026-12-26)
Adaptat pentru doi jucători: multe reguli ale jocului se uitau doar la jucătorul care conduce NPC-ul, nu și la celălalt.
- **NPC-uri „pe șine” lângă celălalt jucător.** Jocul dă fizică unui NPC la sub 80 m de jucătorul care îl conduce și i-o ia la 100-300 m; fără ea, trece prin orice. Acum contează cel mai apropiat dintre voi doi. Măsurat într-o cursă condusă: înainte 82% din NPC-urile de lângă celălalt jucător erau fără fizică, acum 0%.
- **NPC-urile văd mașinile celuilalt calculator.** Le știau înghețate în locul unde au apărut, deci nu frânau. În probe: înainte 0 din 9 opreau în spatele camionului celuilalt, acum majoritatea frânează, iar o parte opresc.
- **Traficul nu mai dispare de lângă tine** când celălalt e la peste 330 m. Mai dispare când celălalt trece în altă regiune, de obicei la peste 1 km.
- **Camioane intrate unul în altul.** Se țineau pe loc la nesfârșit (defect din jocul original). Dacă apeși pe gaz 3 secunde și stai pe loc, ciocnirea cu mașina aceea se oprește până vă despărțiți.
- **Ceasul jocului fără CPUID.** În ciocniri era citit de foarte multe ori pe cadru. În mașina virtuală de test, o îngrămădeală a trecut de la 2,5 la 26 cadre/s. Pe Windows câștigul nu e măsurat.
- Testat sub Wine: curse conduse cu un pilot automat (clientul cu marfă și oponenți, gazda lângă el) de 11 și 9 minute, 3 minute de taste la întâmplare, pornire single-player. Netestat pe Windows. Căderea din 26 decembrie nu a fost reprodusă, deci nici confirmată ca reparată.

## v18.2 (2026-12-26)
**Rubberband scos.** Jocul original avea două reguli ascunse, ambele legate de viteza sau locul jucătorului:
- **Lângă jucător:** oponentul din cursă avea ținta de viteză înmulțită cu până la 1,5 dacă era în urmă (162 km/h în loc de 108) și cu până la 0,75 dacă era în față. Acum ținta rămâne 108 km/h.
- **Departe de jucător:** toți șoferii preluau viteza medie a jucătorului când trecea de 50 km/h; oponenții primeau în plus până la +40% în urmă și -40% în față. Acum viteza este fixă: 50 km/h (65 pentru un singur tip de șoferi).
- Valabil și în single-player, când pornești din `king_mp_open.exe`. `king.exe` rămâne neatins.
- Măsurat în joc, cu viteza jucătorului ținută la 110 km/h: înainte 108-110 (și 142), acum 50 (și 65). Regulile pentru oponenți sunt verificate în emulator (`tests/wine/rubber.py`), nu într-o cursă jucată.
- Rămâne nerezolvat: șoferii conduși de un calculator nu știu unde sunt cei conduși de celălalt și pot trece prin ei.

## v18.1 (2026-12-26)
- Când jocul cade în multiplayer, scrie `crash.log`: adresa, registrele, lanțul de apeluri, poziția ta și a colegului.
- Lansatorul strânge și ce a notat Windows despre căderi în ultimele 3 zile (`evenimente.log`). Ambele intră în arhiva prietenului.
- Prima sesiune reușită pe două PC-uri Windows cu v18: 22 de minute în aceeași rețea, apoi jocul prietenului a căzut. Cauza nu e cunoscută încă; versiunea asta nu o repară.

## v18 (2026-12-25)
- **Conexiune proprie, în locul DirectPlay.** Un singur port, **47624 TCP**, deschis doar la gazdă; celălalt jucător nu deschide nimic și nu mai are nevoie de DirectPlay în Windows. La JOIN se scrie IP-ul gazdei (câmpul nu poate rămâne gol).
- Motivul: la un prieten, prin Radmin, DirectPlay căuta gazda fără să-și deschidă porturile de răspuns.
- Gazda refuză pe oricine nu are modul sau are altă versiune. Traficul nu e criptat: portul deschis către internet rămâne o alegere mai slabă decât Radmin.
- Jocul scrie `net.log`; fereastra neagră arată mesajele pe loc. `verifica-retea.bat` nu mai e necesar.
- `porturi.bat` deschide doar 47624 TCP.
- Doi jucători, nu opt.
- Testat sub Wine: sesiune completă, conducere, 3 minute de taste la întâmplare cu 45 ms întârziere în fiecare sens și opriri de 250 ms, gazda pornită după JOIN, conexiuni străine, celălalt închis forțat. Trafic: 100-160 KB/s în fiecare sens. Netestat: Windows real, Radmin, internet.

## Lansator (2026-12-25)
- `joaca.bat` arată cât rulează jocul ce face conexiunea (ascultă, sună și nu răspunde cineva, legătură făcută) și scrie `retea.log` în folderul jocului. Nu mai e nevoie de `verifica-retea.bat` separat. Fișierul intră și în arhiva de loguri a prietenului.
- Testat cu o rețea simulată; pe Windows netestat.

## v17.5 (2026-12-25)
- JOIN caută gazda 60 de secunde, din nou la fiecare 2 secunde. Jocul original căuta o singură dată și renunța după 10 secunde cu „Server not found”.
- Testat sub Wine: gazda pornită la 25 de secunde după JOIN (v17.4 renunță, v17.5 se conectează), sesiune normală. Netestat: Radmin VPN sau internet.

## v17.4 (2026-12-25)
Verificate toate cele ~100 de locuri unde jocul se poartă altfel în multiplayer. Ce ține de regulile jocului e acum ca în single-player:
- După livrare apare foaia „The order is executed” (marfă avariată, penalizare, plată, total).
- F4 (My Company) se deschide și în multiplayer, fără pauză.
- Reparația din panoul de service se plătește; înainte era gratis.
- CONTINUĂ păstrează benzina, avariile și uzura, cu aceleași funcții ca salvarea din single-player (0x546140 / 0x546010). Fișierele vechi `mp_save.dat` merg mai departe. Se salvează la 10 secunde.
- Rămân diferite: salvarea și încărcarea din meniu (F8, F9, SAVE, LOAD, RESTART), pauza, licențele, angajații, marfa și poziția după repornire, marfa nesincronizată între jucători, cursa pe circuit, filmulețele.
- Testat sub Wine: foaia (afișată din memorie, nu printr-o livrare condusă), F4, salvarea și reluarea stării, un fișier vechi, 5 minute de taste la întâmplare, single-player pe grafica GOG. Netestat: plata reparației în service, o livrare condusă până la capăt cu versiunea asta.

## v17.3 (2026-12-25)
- **Benzina se consumă și în multiplayer.** Jocul original oprea consumul în multiplayer (0x4CF35E), gândit pentru curse scurte. Cu rezervorul gol, motorul se oprește; ESC → 911 repune camionul pe drum cu 30% benzină, contra cost (~$2.100 în test).
- **Harta mare nu mai sacadează:** cele ~25 de pictograme și numele se desenează pe un strat refăcut la 200 ms și afișat dintr-o bucată. Harta mare adăuga 37-46 ms pe cadru, acum ~12 ms (single-player cu `ddraw.dll` de la GOG, fără placă video).
- Textul „COLEG” se mută la dreapta când harta e deschisă.
- Rândul din `warn.log` arată și starea hărții (0 = închisă, altfel deschisă) și benzina.
- Benzina nu se salvează: CONTINUĂ pornește cu rezervorul plin.
- Testat sub Wine: consum la ambii, rezervor gol, 911, harta în multiplayer, altă fereastră cu harta deschisă, 5 minute de taste la întâmplare, ieșire la meniu și joc nou pe grafica GOG. Netestat: alimentarea la benzinărie.

## v17.2 (2026-12-25)
- **Frame drop la porțile de marfă:** jocul desena fiecare literă separat, iar cu grafica de la GOG fiecare literă costă. Panoul ORDER are 50-90 de litere pe cadru. Acum un text se compune o dată și se afișează dintr-o bucată (de la ~95 la ~10 operații pe cadru). Se aplică la toate textele: panouri, F2, F3, textul „COLEG”, și în single-player.
- Măsurat în single-player cu `ddraw.dll` de la GOG, timp de procesor pe cadru cu panoul deschis: 119-135 ms în v17.1, 74-77 ms acum. Fără panou: 51-71 ms la amândouă. Mediul de test nu are placă video, deci contează raportul, nu cifrele.
- `warn.log` primește la 10 secunde un rând cu cadrele pe secundă: media, cea mai proastă secundă și locul ei.
- Testat sub Wine: text identic cu cel vechi, ieșire la meniu și joc nou, F2 și F3, altă fereastră deschisă și revenire, schimbul de camioane, 5 minute de taste la întâmplare de două ori, memoria la recompunere forțată.
- Netestat: multiplayer cu `ddraw.dll` de la GOG (nu termină încărcarea în mediul de test, nici cu versiunile vechi).

## v17.1 (2026-12-25)
- Reparat: v17 nu pornea pe Windows („not a valid application for this OS platform”). A doua secțiune adăugată în fișier nu era lipită de prima; Windows refuză așa ceva, Wine nu. Construcția verifică acum regulile Windows (`tools/pecheck.py`). În rest, identic cu v17.

## v17 (2026-12-25)
- **CONTINUĂ sau joc nou:** în meniul MULTIPLAYER, prima poziție e ultimul tău vehicul, cu banii de atunci. Orice alt vehicul înseamnă joc nou, de la zero. Fiecare jucător alege pentru el. Progresul se salvează singur, la câteva secunde după ce se schimbă banii sau vehiculul, în `mp_save.dat`. La un joc nou, cel vechi rămâne în `mp_save_vechi.dat`.
- Vehiculele de start din campanie sunt primele în listă: camionul ZIL și mașina mică (Toyota).
- Tasta **G** îi dă colegului €1000, dacă sunteți la sub 50 m.
- Pe ecran apare cât de departe e colegul și în ce parte.
- **Alt+Tab** nu mai îngheață jocul în multiplayer: lumea și rețeaua merg mai departe în fundal, iar tastele apăsate atunci se eliberează.
- ARCADE sau SIMULATOR ales de gazdă se aplică și la celălalt. Până acum fiecare juca după setarea lui.
- Fără filmul de la pornire.
- `joaca.bat` (și scurtătura de pe Desktop): face update, pornește jocul, iar la ieșire mută logurile de pe laptop pe PC.
- Nu se salvează licențele, angajații, marfa încărcată, combustibilul și avariile.
- Testat sub Wine: continuare pe un calculator și joc nou pe celălalt, a doua partidă fără repornirea jocului, bani trimiși în ambele sensuri, SIMULATOR pe client, altă fereastră deschisă cu accelerația apăsată și revenire, schimbul de camioane din v16, 5 minute de taste la întâmplare, single-player.
- Netestat: Alt+Tab cu componenta grafică de la GOG (`ddraw.dll`), prea lentă în mediul de test.

## v16 (2026-12-24)
- Când pleci în altă regiune și te întorci, vezi din nou camionul celuilalt și mașinile conduse de calculatorul lui. Până acum jocul le ștergea la plecare și nu le mai aducea niciodată.
- Vehiculele de vânzare pot fi cumpărate de oricare dintre voi. Când unul stă lângă un vehicul (sub 15 m) și celălalt e mai departe, calculatorul celuilalt i-l predă.
- Camionul dat la schimb poate fi cumpărat. În jocul original rămânea parcat, dar nu îl putea lua nimeni.
- Șoferii de angajat rămân ai calculatorului care îi conduce.
- Testat sub Wine: PC-ul schimbă camionul în parcare și pleacă, laptopul îl cumpără pe cel vechi și pleacă cu el; predare și în sens invers; copii descărcate forțat, care revin la locul lor; 4 minute de taste la întâmplare fără numere dublate; single-player pornit și condus.
- Netestat: un drum condus de la o regiune la alta (descărcarea a fost provocată direct din memorie).

## v15 (2026-12-23)
- Stația radio (F5) merge în multiplayer, fără să oprească lumea: vorbești cu vânzători și șoferi, ceri reparație, comanzi un camion.
- Parcările au vehicule de vânzare și șoferi de angajat, pe ambele calculatoare. Num + cumpără sau angajează, ca în single-player. Pentru angajare trebuie licență, tot ca în single-player.
- Fiecare jucător poate cumpăra, angaja sau contacta doar vehiculele conduse de calculatorul lui. Parcările sunt împărțite pe locuri alternative.
- Harta arată doar jucătorii, oponenții proprii și angajații proprii. Celălalt jucător apare unde îi este camionul; până acum poziția lui rămânea la locul de start, ceea ce încurca și împărțirea traficului și a posturilor de poliție.
- Evenimentele de drum (căderi de pietre, inundații, lucrări) sunt alese de gazdă și pornesc și la celălalt.
- Cursa pe circuit nu se mai organizează.
- Camionul cumpărat pornește. În multiplayer jocul lăsa motorul oprit, așteptând un semafor de start deja trecut.
- 124 de numere de mașini pe calculator în loc de 62. Cu parcările pline, limita veche era depășită, iar două mașini primeau același număr și jocul se oprea.
- Testat sub Wine: conversație, reparație și comandă prin radio pe gazdă, cumpărare pe ambele, angajare pe client (cu licență pusă din memorie), claxon din camionul nou, evenimentul 5 pornit pe ambele, 4 minute de taste la întâmplare, single-player pornit și condus.
- Netestat: mita la poliție și mafia prin radio, câștigarea unei licențe, schimbul de camion cu un angajat.
- Un cap-tractor fără semiremorcă vede la porți €0 și 0 t. Cuplează întâi o semiremorcă (T) sau alege un camion marcat „CAMION”.

## v14 (2026-12-23)
- Mașinile din trafic care stau blocate peste 30-40 de secunde sunt șterse pe ambele calculatoare, iar jocul creează altele în altă parte. Așa dispar și grămezile de mașini tamponate care încetineau gazda.
- Nu sunt șterse poliția, mafia, camioanele AI cu marfă și mașinile jucătorilor. Doar în multiplayer.
- Spațiu dublu pentru obiecte (12 MB în loc de 6). Lângă plin, unele mașini nu mai apăreau pe un calculator.
- Testat sub Wine: în 5 minute, cea mai lungă oprire normală în trafic a fost de 19 secunde. Ștergerea a fost verificată cu limita coborâtă la 5 secunde; cu 30 de secunde nu s-a blocat nicio mașină în timpul testelor. Trafic identic pe ambele timp de 3 minute și jumătate.

## v13 (2026-12-23)
- Poliția e sincronizată: când unul dintre voi e urmărit, celălalt vede mașina de poliție cu girofarul pornit și aude sirena.
- Claxonul se aude și la celălalt jucător, din direcția camionului, cât ții tasta apăsată. La fel claxoanele mașinilor AI. Tonul special cumpărat din joc se aude la celălalt ca un claxon obișnuit.
- Reparat un bug vechi: după 1-2 minute, celălalt calculator nu mai primea mașini noi (trafic, poliție). Fiecare mașină dispărută rămânea socotită în bugetul de memorie, până nu mai încăpea niciuna.
- Posturile de poliție și de mafie sunt ocupate de un singur calculator. Înainte, amândouă puteau pune câte o mașină în același loc sau puteau muta mașina celuilalt.
- Limitare: o mașină de poliție îl urmărește doar pe jucătorul al cărui calculator o conduce. Când mergeți împreună, posturile sunt împărțite între voi, după drum.
- Testat sub Wine, cu două instanțe: claxon în ambele sensuri; urmărire forțată din memorie, cu girofarul și sirena pornite și oprite pe celălalt calculator (verificat în starea jocului, nu pe ecran); trafic identic pe ambele timp de 3 minute și jumătate; 95 de secunde de taste la întâmplare. O urmărire pornită normal, prin depășirea vitezei, nu e testată.

## v12 (2026-12-23)
- Mașinile din trafic nu mai trec una prin alta când jucătorii sunt aproape. Jocul le împărțea pe rând între calculatoare; acum rămân toate la cel care le creează, iar jucătorii aflați la sub 350 m împart același trafic.
- Mașinile de pe calculatoare diferite se pot ciocni din nou. Fiecare calculator trimite cel mult 8 mesaje de ciocnire pe cadru, deci nu mai pot bloca jocul.
- Limitare: când doi jucători cu trafic separat se apropie, mașinile fiecăruia se pot suprapune o vreme.
- Testat sub Wine: 8 minute cu jucătorii alături, fără mașini suprapuse la pornire; trafic separat la distanță; 2 minute și jumătate de condus la întâmplare. Într-o rulare, patru mașini AI s-au tamponat și au încetinit gazda; nu s-a repetat în celelalte.

## v11 (2026-12-23)
- Meniul de multiplayer are și 9 camioane fără remorcă: DAF, GAZ, KAMAZ, Mercedes, Renault, Scania, Storm, Volvo, ZIL. Sunt marcate „CAMION” și încarcă marfă direct la poartă. Poza e a capului tractor de la aceeași marcă; în joc apare camionul adevărat.
- F2: apar ambii jucători pe ambele calculatoare. Panoul are 10 rânduri, iar al doilea jucător nu mai încăpea; acum iese din listă ultimul concurent AI.
- Testat sub Wine: toate cele 9 camioane pornesc și încarcă marfă, condus, F2, 4 minute de test automat. Livrarea și plata nu sunt testate.

## v10 (2026-12-23)
- Reparat blocajul de la F2. Sortarea clasamentului intra în buclă infinită când doi jucători umani aveau același punctaj. În campania originală e un singur om, deci nu se vedea.
- Reparat un al doilea blocaj, găsit la testare: obiectele create la fel pe ambele calculatoare (remorci, tomberoane, trafic) se suprapuneau cu copiile celuilalt și se ciocneau la nesfârșit. Copiile de pe celălalt calculator se ciocnesc acum doar cu camionul tău.
- Limitare: treci prin remorca și prin tomberoanele celuilalt jucător. Camioanele se ciocnesc în continuare între ele.
- Testat cu două instanțe ale jocului sub Wine, conectate între ele: F1, F2, F3, Tab, ESC, Pause, 911, cuplarea și tractarea remorcii pe ambele, încărcarea la poartă, ciocniri între camioane, 7 minute de condus și meniuri la întâmplare. Livrarea și plata nu sunt testate.

## v9 (2026-12-23)
- Meniurile nu mai opresc jocul în multiplayer. Cu meniul ESC deschis, lumea, traficul și rețeaua merg mai departe, iar în spate se vede jocul în mișcare, nu o poză.
- F1, F2 și F3 deschid panourile fără pauză. Se închid cu aceeași tastă sau cu ESC. F2 era blocat în multiplayer.
- Tasta Pause nu mai are efect în multiplayer.
- Filmulețele de la evenimente nu mai pornesc în multiplayer, fiindcă opreau jocul.
- În single-player pauza rămâne ca înainte.
- Include v8. În joc: F2 bloca jocul, reparat în v10.

## v8 (2026-12-23)
- La pornire, aceeași marfă la aceleași porți pe toate calculatoarele, diferită de la o sesiune la alta. După ce cineva ia marfă sau expiră o comandă, înlocuitoarele pot diferi.
- Fiecare jucător are propria copie a încărcăturii. Remorca celuilalt apare abia după ce a tras-o 16 m de la locul ei, ca să nu cadă peste a ta. Înlocuiește decalajul de 4 m din v7.
- F3 arată banii și comenzile și în multiplayer, câteva secunde, fără pauză.
- Reparațiile se plătesc și în multiplayer. Înainte jocul sărea peste plată; alimentarea se plătea deja.
- Codul sursă al modului e în `src/`.
- Verificat în emulator, netestat încă în joc.

## v7 (2026-12-23)
- Reparat crash-ul de la semiremorci (`FATAL dynamic error`, `STrailerM` la poziția 15001, 517, 4753). Fiecare calculator credea că semiremorca primită e a lui, o recrea și o anunța înapoi, la nesfârșit, iar fiecare recreare o muta cu ~1 m. Acum semiremorca primită e o copie condusă de la distanță, la fel ca un camion.
- Încărcăturile de la depozite sunt generate separat pe fiecare calculator și puteau apărea una în alta. Ale laptopului sunt acum decalate lateral cu 4 m.
- Limitare: nu poți cupla semiremorca celuilalt jucător, doar pe ale tale.
- Testat în joc: peste 15 minute fără nicio eroare. Semafoarele sunt sincronizate. Marfa de la porți diferea între calculatoare, reparat în v8.

## v6 (2026-12-23)
- Reparată cauza probabilă a crash-ului de la 1-2 secunde după ce jucătorii se văd. Ambele calculatoare dădeau aceleași numere unor mașini diferite (PC-ul de la 0, laptopul de la 8), iar o mașină primită prin rețea o ștergea pe cea locală cu același număr, inclusiv camionul jucătorului. Acum fiecare stație are numerele ei, la camioane și la semiremorci. Limită nouă: 62 de mașini simultan pe stație fără risc de suprapunere.
- O mașină rămasă fără șofer AI nu mai închide jocul, în cele două locuri unde au căzut PC-ul (`Ai_main.cpp:15275`) și laptopul (`Ai_main.cpp:16719`). Poate rămâne nemișcată pe drum.
- Testat în joc cu v5: ambii jucători se văd în lumea deschisă; crash-ul 0x4EAF00 nu a mai apărut.
- Testat în joc: camioanele se mișcă fluid, se ciocnesc și își dau damage. Aproape 4 minute de la pornire până la crash-ul de la semiremorci, reparat în v7.

## v5 (2026-12-23)
- Reparat crash-ul de pe laptop de după Ready (`c0000005` la 0x4EAF00, același în v2 și v3). Jocul verifică periodic combustibilul tuturor mașinilor și citea un pointer gol la o mașină fără fizică locală. Acum o sare.
- Același test adăugat în încă două locuri cu aceeași greșeală.
- Eroarea de pe PC (`Invalid id PlayerId`) a apărut la câteva secunde după ce laptopul se închisese, deci probabil era o urmare.
- Verificat în emulator, netestat încă în joc.

## v4 (2026-12-23)
- `Invalid id PlayerId`, imediat după ce laptopul trece pe Ready: jocul cere poziția unui jucător care nu există. Acum folosește poziția jucătorului local în loc să se închidă. Cauza exactă încă nu e confirmată.
- Nou: la orice eroare AI, `aimsg.log` primește o linie `TRACE` cu lanțul de apeluri.
- Nou: `upload-log.bat` (laptop) și `download-log.bat` (PC) aduc logurile laptopului pe PC, plus crash-urile jocului din Event Viewer.
- Verificat în emulator, netestat încă în joc.

## v3 (2026-12-23)
- Reparat crash-ul `Internal error 9969` la încărcarea celui de-al doilea jucător. Fiecare calculator își crea propriii DEALER (camioane parcate la vânzare) și îi anunța incomplet în rețea.
- În multiplayer nu mai apar camioane la vânzare, deocamdată. În single-player rămân.
- Traficul creat pe fiecare calculator primește nume unice, ca să nu mai apară `Player already exist`.
- Dacă o mașină există doar pe un calculator, mesajele despre ea sunt ignorate în loc să închidă jocul.
- Testat în joc: laptopul termină încărcarea și trece pe Ready; crash nou imediat după.

## v2 (2026-12-23)
- Reparat crash-ul la conectarea celui de-al doilea jucător (`Player already exist $$$_LIVE_0_0`): fiecare calculator primește un nume intern unic.
- Fiecare jucător pornește pe alt loc de parcare, la 15 m de celălalt.
- Testat în joc: numele unic și parcarea separată merg; crash nou la dealeri, reparat în v3.

## v1 (2026-12-23)
- Modul Circuit încarcă harta campaniei (`ENV`) în loc de `MENV`.
