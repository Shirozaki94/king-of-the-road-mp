# Hard Truck 2 - note reverse engineering

Analiza statica pe `king.exe` GOG (buildId 60288245089839503). ImageBase 0x400000, fara relocari; offset in fisier = VA - 0x400000.
SHA-256: `0df6861c9e67c2a2ae373cff8d765ae41cc76079d8f84b9340e609263edd983f`

Jocul are multiplayer nativ prin DirectPlay4, iar motorul AI al lumii deschise are ramuri de host si client.

## Functii
| Adresa | Rol |
|---|---|
| 0x527710 | meniul principal |
| 0x519CC0 / 0x51A510 | ecranul de multiplayer / ecranul HOST |
| 0x5C3190 / 0x5C3320 | pornire host / conectare client |
| 0x6012E0 | deschide sesiunea DirectPlay (max 8) |
| 0x6006D0 / 0x601660 | receptie / trimitere |
| 0x4E0C40 | dispecerul de mesaje din joc |
| 0x545C10 | `_Vehicle::receiveNetMessage`, tipurile 5-11 |
| 0x511DE0 / 0x512150 / 0x5715F0 | aleg folderul: modele / date AI / teren si pornirea partidei |
| 0x434860 | initializarea AI; parametrul 3: bit 0 = multiplayer, bit 1 = server |
| 0x4224F0 | creeaza jucatorii in curse |
| 0x423010 | creeaza jucatorii in lumea deschisa; NPC-urile doar pe server |
| 0x415840 | `createNewPlayer(type, order, veh)` |
| 0x46E040 | indexul statiei proprii |
| 0x46D710 / 0x46DB70 | mesaje AI 0x3DF-0x3E7 / anunta un jucator nou |

## Variabile
| Adresa | Rol |
|---|---|
| 0x68C27C / 0x66E62A | flag multiplayer / flag server in AI |
| 0x68C280 | indexul statiei |
| 0x68C0E8 | modul AI: 0 = lume deschisa, 1 = curse, 2 = trial (citit din harta) |
| 0x68A900 | pozitia de start, 3 double |
| [0x6CDBCC]+0x524 | rol: 1 = host, 2 = client |
| [0x6CDBF8]+0x180 | tipul ales la HOST: 0 = Circuit (`MENV`), 1 = Trial (`MTR`), 2 = Truck Ball (`MTB`) |

## Structura `_Vehicle` (0x5578 bytes)
Pozitie +0x228 (3 float; +0x1A4 nu e pozitia), matrice 3x4 +0x2C4, tip vehicul +0x28B4, jucator AI +0x509C, netID +0x4B4.

## Tipuri de jucatori AI
1 LIVE, 5 POLICE, 6 MAFIA, 7 DUMB, 8 GHOST (trafic langa jucator), 9 DEALER (camion la vanzare).
Campuri in jucator: tip +0x54, flaguri +0x58 (0x100 = condus de alta statie), stare +0x5C, proprietar +0x2C8.
Contorul de nume e global, la 0x68C0B8, si porneste de la 0 pe fiecare statie.
0x42D470 verifica la fiecare cadru ca DEALER are flagurile 0x04 si 0x40 si starea 0x100; altfel `Internal error 9967/9969/9971`.
0x4222C0 creeaza dealerii, pe fiecare statie separat.
Mesaje: 0x3DF jucator nou, 0x3E0 actualizare, 0x3E2 anunta serverul. Nu am gasit mesaj de stergere.

## Vehicule
`vrId / 1000`: 100 = vehicul condus local (0x4D0830), 101 = vehicul condus de cealalta statie (0x4D0A70), creat intentionat fara jucator AI.
0x437600 `getPositionId(PlayerId)` da `Invalid id` cand nodul nu are semnatura 0x12345678 la +0x58.
0x4D6470 `_SecondCar::run` il apeleaza la fiecare cadru fara sa verifice jucatorul (suspect, neconfirmat).

Fizica (CarV) e la vehicul +0x5460. Constructorii 0x543B10 si 0x544050 o lasa 0; 0x5715F0 foloseste 0x544050 cand parametrul de creare +0xC este 2 (probabil vehicul primit prin retea, neconfirmat).
0x5971F0 trece periodic prin toti jucatorii AI si le citeste combustibilul (CarV +0x3EF0).

## Crash-uri
Crash-urile fara mesaj in `aimsg.log` sunt in Event Viewer; `upload-log.bat` le aduce in `events.xml`. Fault offset + 0x400000 = adresa.

Loguri in folderul jocului: `aimsg.log`, `warn.log`, `ht2_gog.log`. De la v4, linia `TRACE` din `aimsg.log` contine adresele de intoarcere gasite pe stiva; primele sunt cele mai apropiate de eroare. Pot aparea si adrese vechi.

## De verificat
- Traficul e acelasi pe ambele calculatoare?
- Comenzile si economia (zona 0x56F6A0) verifica rolul de retea si pot fi blocate.

## Numerele mașinilor (anmobj), din v6
- Număr = clasă x 1000 + index. Clasa 100 = camioane și mașini, 101 = semiremorci, index sub 500.
- Alocare: 0x4D782C (contor `[0x6F236C]`) + 0x5685E0 (următorul liber local). Contorul pornea de la `[0x695860]` x 8, semiremorcile de la 101000 pe orice stație.
- 0x4D82B0 creează mașina primită prin rețea. Dacă numărul există deja, șterge întâi mașina locală.
- v6 rescrie 0x5685E0: în multiplayer index % 4 = stația (`[0x68C280]`), pas 4, 124 de numere pe stație (până la v14: pas 8, 62); peste limită trece la pas 1 și intră în numerele celuilalt.
- `_Vehicle` cu jucător invalid: `[jucător+0x58] != 0x12345678`. Testat la 0x4CF881 și 0x4D0E98.
- killPlayer 0x446670 trimite evenimentul 7, care șterge mașina după număr (vrId), deci un număr greșit lasă mașini orfane.

## Obiecte în rețea și semiremorci, din v7
- 0x5C5300 (constructor obiect propriu, prin 0x57C250) anunță crearea: mesaj 0x384 / 0x387. netID = 2 x (5 x număr mașină + 500000). Distructorul 0x5C58E0 anunță ștergerea.
- 0x57C740 (prin 0x544050) e constructorul pentru copii la distanță; nu anunță nimic.
- 0x571FC0 încarcă un obiect. Pentru camioane, parametrul +0xC == 2 înseamnă „primit din rețea”. Pentru semiremorci (0x572502) testul lipsea, iar 0x4D82B0 trimitea 0.
- 0x4D8AC0: evenimentele încărcăturilor; 0x5712F0 creează semiremorca. Fiecare stație își generează propriile încărcături.
- Cuplare: 0x55EBF0 / 0x55E710, cere vt[1] == 2 și fizică locală (+0x5460). Copiile la distanță au vt[1] == 0.
- Poziție în afara limitei (~15000 pe axă): 0x58DEF0 oprește jocul și scrie detaliile în `warn.log`.
- Cod nou în funcțiile nefolosite 0x4E4D40 (346 octeți) și 0x4E9677 (1175 octeți).

## Marfă, bani, taste, din v8
- 0x41D430 generează încărcăturile (`pos_hidden`, `pos_base`, `pos_road`); la pornire din 0x434AC6, apoi prin `updatePresents` la 7 secunde, minim 700 m de jucător.
- Generator aleator: 0x68A928, 55 dword + doi indici (+0xDC, +0xE0), pas la 0x4155E0. v8 îl inițializează din XOR-ul ID-urilor stațiilor (`[0x68C268]`..`[0x68C26C]`, 12 octeți, ID la +8) doar pentru prima generare, apoi reface starea.
- Bani: citire 0x43F840, scriere 0x43F8A0 (nod +0x88). Alimentare 0x56FB70, reparație 0x56FEB6 (sărită la 0x56FE96 dacă rolul nu e 0).
- Panou informații: `[0x6CDBCC]+0x508`; 0x5686A0 îl arată temporar, fără pauză.
- Taste (0x52F520, cod = VK): F3 = 0x25 panou, Tab = 0x23 hartă, T = 0x28 cuplare, plus numeric = 0x21, minus numeric = 0x22.
- Poziții primite: 0x5C3E9F -> 0x5C2880; matricea are ID-ul netID + 1. Mesajul de așezare tip 5: 0x545C5E.

## Bucla de cadru și pauza, din v9
- 0x5E16F0 e bucla. Obiectele din lista `app+0xF0` se execută în ordine dacă au bitul 2 în +0x10 (vt+0x3C, apoi vt+0x30). App = 0x6956B0, focus la +0xF8, Pause la +0x14C.
- Meniul ESC (0x510EF0) cheamă 0x50B880: scoate biții lumii (vt+0x20) și face o captură în `[0x6CD454]`. Cu lumea oprită nu mai rulează nici rețeaua (0x5C45E0, din vt+0x6C al lumii).
- v9: la 0x5E17C7 și 0x5E1820, dacă e multiplayer și există captură, lumea se execută înaintea celorlalte obiecte. 0x5B7D70 nu mai desenează captura.
- Panouri: F1 = +0x510, F2 = +0x504, F3 = +0x508 față de `[0x6CDBCC]`. Filmulețe: 0x5271C0.

## Blocaje, din v10
- F2 (`0x5739E0`): bubble sort după punctaj. La egalitate schimba locurile dacă al doilea e jucător uman (tip 1), deci cu doi oameni la egalitate nu se termina. Reparat la 0x573B15 și 0x573B53.
- Obiect fizic (CarV) = `_Vehicle` + 0x10. Câmpuri: +0x174 copie de pe altă stație, +0x4A4 netID, +0x218 poziție, +0x2528 obiectul cuplat, +0xDB4 cei mai apropiați 6 vecini. Lista tuturor: `[0x6F549C]`, următorul la +0x180.
- 0x590BC0 alege vecinii cu care se verifică ciocnirea. 0x585480 aplică ciocnirea; dacă ținta e copie, trimite mesajul tip 1 (0x128 octeți) stației proprietare. Obiecte suprapuse pe ambele stații = mesaje la nesfârșit.
- Vehiculul jucătorului local: `[0x6952A0]`. Poziția în `_Vehicle`: +0x228.
- Tomberoanele (clasele 261-271, `etrashboxes.sch`) sunt create pe fiecare stație și anunțate în rețea. Traficul (stare 8) la fel.
- Trimiterea DirectPlay: SendEx cu 0x601 (garantat, asincron), circa 3 mesaje pe cadru. Receptorul 0x5C45E0 golește coada în fiecare cadru.
- Copia unei remorci stă la ~1,1 m de original.
- Mediul de test cu două instanțe: `tests/wine`.

## Alegerea mașinii și clasamentul, din v11
- Meniul 0x519CC0 / 0x51A2D0: index la obiect +0x328 (11 mașini), culoare la +0x32C. Tabele: poze 0x674A2C, tipuri 0x674A58, date 0x674A84. Desenul: 0x51A290.
- Camioane: tipuri 0x674B50 (`*_LORRY`), date 0x674AE4 (`DafR`...). Pozele lor (`m16\\*R1.msk`) sunt doar în `esc16.RES`, încărcat în joc, nu în meniu.
- F2: maximum 10 rânduri; ultimul e rezervat jucătorului local. Tipul jucătorului: nod +0x5C (1 om, 2 AI, 8 trafic).

## Trafic, din v12
- 0x420FC0 `updateGhosts`, pe fiecare stație, pentru jucătorul ei: șterge mașinile depărtate, apoi (de la 0x4213AF) creează una prin 0x420DA0.
- 0x46DB70 anunță un jucător AI nou și îl dă stației cu cele mai puține (0x46DBB3). Din v12, traficul rămâne la creator. NPC-urile cu comenzi sunt împărțite ca înainte.
- Nod jucător: +0x5C tip, +0x60 bit 0x100 = condus de altă stație, +0x138 poziția pe drum (3 double), +0x2D0 ID-ul stației.
- Limita de mesaje de ciocnire: 0x5854AE, contor 0x77EFB8, resetat la fiecare cadru.
- Tabele proprii la 0x66A200 (spațiu liber la sfârșitul .rdata).

## Semnale și poliție, din v13
- `_Vehicle`+0x51BC: girofarul și sirena. Desenarea (0x546270) pornește nodurile `CopLightKey` / `CopSirenKey` ale modelului (0x6D1478 / 0x6D147C + tip*0x5D0); nodul de sirenă conține sunetul. Pe calculatorul care conduce poliția, 0x4D2450 copiază acolo +0x55A4, scris de 0x4D12C0.
- Starea urmăririi: vehiculul jucătorului local, +0x51D0 (1-19 urmărit). Sirena merge doar la sub 100 m de jucătorul local al acelui calculator.
- Claxon: jucătorul la 0x539BB2 (tasta 0x15), mașinile AI la 0x4D62A0 (fizică +0x4070 bit 8). Sunetul: 0x5432E0; redare 3D: 0x5FCC60, de apelat la fiecare cadru.
- Modul trimite la fiecare 4 cadre mesajul de vehicul tip 9 (scrie un câmp oarecare) în +0x51BC: 30 = claxon, 1030 = poliție. Receptorul scade 1 pe cadru, deci semnalul se stinge singur. Cârligul: 0x556180.
- Pe copia primită, jucătorul AI (+0x509C) nu e valid, deci nu se poate afla de acolo dacă e poliție.
- Posturi: lista 0x6898D0..0x6898D4, fel la +0x24 (2 poliție, 1 mafie), mașina ocupantă la +0x7C, verificate de 0x42C470 (250-600 m de jucătorul local). Mașinile libere sunt alese de 0x45F0C0 / 0x45F6D0.
- Buget de memorie pentru obiecte: lume+0x2C0+0x7D0. 0x5E3F10 încarcă dacă încape, 0x5E3FE0 descarcă și dă locul înapoi. Destructorul copiilor (0x5733E0) trece prin 0x5E48C0, care nu îl dădea.
- Codul semnalelor e din v15 la 0x427AB4 (în locul cursei pe circuit). 0x6268FE-0x626C04 (corecția pentru primele Pentium, nefolosită) ține bucățile din v15.

## Mașini blocate, din v14
- `updateGhosts` (0x420FC0) rulează cam la 6 secunde. O mașină marcată cu bitul 0x20000 la nod +0x60 e ștearsă de bucla de la 0x42133F (0x446670).
- Cârlig la 0x42129F. Tabel la 0x77EB20: din v15, 8 octeți pe mașină (x și y pe 16 biți, momentul ultimei mișcări ca float), index (număr - 100000) / 4. Limite: 0x66A2D8 (64 = 8 m la pătrat), 0x66A2DC (secunde).
- Timpul AI: 0x401000 (double, secunde).
- Bugetul de obiecte e ales la 0x571651-0x571681; nivelul cel mai mare e acum 0xBB8000.

## Parcări, radio, cumpărare, din v15
- Parcări: 0x68BBF8..0x68BBFC (30), locuri de 36 de octeți la +0x1C..+0x20. Cote vânzători: 0x68BE30 {fel, făcute, cotă, vândute} x 3. De angajat: 0x68C0AC / cotă 0x68C0B0. Alegerea locului: 0x418C80.
- Nod vânzător: tip 9, stare 0x100. De angajat: tip 2, stare 0x101, flag 0x400. Nodurile celuilalt calculator au locul (+0x7C) -1 și numărul (+0x54) -1.
- Șoferii de angajat sunt aleși o dată, la încărcare (0x423BC0); pe client atunci nu există încă șoferi, deci modul îi alege mai târziu.
- F5 = acțiunea 0x1F, la 0x597895. Cumpărat/angajat: 0x56F2E0, 0x473910 (schimbă nodurile), 0x476C60 (licențe la nod +0x90..+0x94, ora expirării).
- Vehiculul jucătorului: `[[0x6D0FD8]+0x268]`. `[0x6952A0]` rămâne la primul camion după cumpărare.
- Motor: fizică +0x2700 (0 oprit, 2 pornit). Oprit, 0x53ABF0 ține frâna (+0x2716 = 1). 0x5313F0 îl lasă oprit în multiplayer până la semaforul de start.
- Poziția jucătorului de pe celălalt calculator (nod +0x138) nu era actualizată niciodată. Proprietarul trimite 2000 în câmpul de semnal al camionului lui, la 16 cadre; receptorul copiază poziția și ține numărul la 0x77EFF8, folosit de hartă la 0x529CC8.
- Evenimente de drum: listă 0x68BB78..0x68BB7C (17), pornit la +0x1C, alese de 0x42B480. Gazda trimite index << 16 în același câmp, la 64 de cadre.
- Generatorul de trafic (0x4213AF) nu găsește loc dacă jucătorul e lângă unele drumuri de serviciu; e așa și în original.

## Regiuni și predarea vehiculelor, din v16
- Regiuni: 0x5D8D70 / 0x5D90D0 descarcă toate vehiculele regiunii (0x5E40B0). 0x5D9160 le reîncarcă (0x5E4060), dar sare peste cele cu bitul 1 la intrare +8, adică exact copiile mașinilor celuilalt. Proprietarul le anunța o singură dată.
- Modul reanunță pe rând mașinile proprii, una la 8 cadre, camionul jucătorului la 64: mesajul 0x384 cu 0x4B4F5452 la +0x90. Matricea e la vehicul +0x204. Cârlig la 0x5C50D2: dacă id-ul de rețea există deja (0x5C2840), mesajul e ignorat.
- Predare: 0x384 cu 0x45564947 la +0x90 (tip, model, loc, cameră, regiune, matrice). Receptorul face vânzătorul cu 0x421B10, scrie structura, mută intrarea în regiune (0x5E4AD0) și o încarcă (0x4D8A80), apoi confirmă cu 0x21544F47. Proprietarul șterge abia la confirmare (0x446670). 0x4D9020 salvează starea vehiculelor în structuri.
- Modelul vânzătorului: nod +0x204 -> {număr, model, ...}, index în 0x68BF38.
- 0x441D40 dă prețul doar pentru vehicule cu loc de parcare (nod +0x78 != -1). Camionul dat la schimb are -1, deci nu se putea cumpăra. Cârlig la 0x56F4A1.

## Meniu, progres, fundal, din v17
- Secțiuni noi la sfârșitul fișierului: `.kotr` (cod, 0x7BC000) și `.kotrd` (date, 0x7C0000). Windows cere secțiuni lipite: fiecare începe exact unde se termină precedenta, rotunjit la 0x1000 (`tools/pecheck.py`). `patched_size` din `patch.json` spune instalatorului cât să mărească fișierul.
- Meniul MULTIPLAYER ([0x6CDBF4]): vehiculul la +0x328, culoarea la +0x32C. Numele modelului e cerut o dată, la pornire (0x519BE0), indexul tehnic la 0x519C20. Pozele `n\\*.msk` există și pentru Patrol, Bmw, Gaz, Inter, Sobol, Storm.
- Modele: tabel 0x68BF38..0x68BF3C (158); nume la [[+8]+0xC], date tehnice la +0x14. Startul campaniei: `JEEP_TOYOTA_GREEN` (0x66C100) sau primul model cu datele de la 0x66B60C (`ZilR`, citit din scripturi).
- Bani: nod +0x88 (double), scris cu 0x43F8A0. Mesaj scurt pe ecran: 0x568E30(text). Text oriunde: 0x5E97A0(suprafață, x, y, font [0x6CDC84], text, culoare, 0). Taste: 0x6D08A8 + 2 * cod.
- Arcade/simulator: [0x6CDBCC]+0x518 (1 arcade), copiat la crearea vehiculului în fizică +0x2768 (1 simulator). Clientul îl citea din setarea lui; acum gazda îl trimite în anunțurile periodice (+0xB0).
- Alt+Tab: OnIdle (0x5DCB00) nu rula nimic cât timp aplicația +0x148 era 0. În fundal jocul se închidea la afișare (0x5D3B40, „fail prim restore”). Acum, în fundal, sunt sărite afișarea, scena 3D (0x5EA940), panourile (0x56C550) și refacerea imaginilor (0x5B62B2).
- Cadrul lumii (vtable +0x30, 0x5E0E00) face și rețeaua, și desenul: fazele sunt virtualele +0x64 (oglinzi), +0x6C (rețea), +0x68 (scena).
- Filmul de la pornire: apelul de la 0x5282A3.

## Texte și cadre pe secundă, din v17.2
- 0x5E97E0(obiect, x, y de jos, lățime maximă, font, text, culoare, mod) desenează cu câte o operație DirectDraw Blt pentru fiecare literă (0x5E9AAE), din imaginea fontului (font +0x24) direct în 0x71F85C. Cu `ddraw.dll` de la GOG, fiecare operație costă mult: panoul ORDER are 50-90 de litere pe cadru.
- Obiectul: lățime și înălțime la +0 și +2 (16 biți), accelerare la +0x74; dacă +0x60 nu e 0, decalajul e la +0x64/+0x68. Panourile folosesc decalajul, iar limita de lățime e exact lățimea textului.
- Modul compune textul o dată, cu funcția originală, într-o imagine de 512x32 (memorie obișnuită, culoare transparentă 0), înlocuind temporar 0x71F85C. Apoi îl afișează cu un singur Blt. 96 de imagini, cheia e font + imaginea fontului + limită + text; se refolosește cea mai veche.
- Rămân pe calea originală: textele de o literă, cele cu rând nou, peste 63 de litere sau ieșite din ecran.
- Imaginile se eliberează la închiderea graficii (0x5D7910) și se refac la un font nou (0x5E8806).
- `warn.log` primește la 10 secunde „cadre/s MEDIA, minim MINIM la X Y” (cea mai proastă secundă și locul ei). Nu se scrie cât jocul e în fundal.

## Benzina și harta, din v17.3
- Fizica (+0x5460): +0x2760 pornește consumul (citit doar la 0x4FFE84), nivelul e la +0x3F14 (0-1), +0x1B24 starea motorului. 0x4CF35E punea +0x2760 = 0 când rolul (+0x524) nu era 0.
- Harta: 0x528FD0(obiect, mărită), stare la [0x6CDBCC]+0x50C (0 = închisă). Drumurile sunt desenate până la 0x52937D, pictogramele și numele de la 0x529382 la 0x52A1BA. Obiectul are decalaj de 50 pe verticală (+0x60/+0x68).
- 0x5B8030(obiect, x, y, imagine, mod) desenează o pictogramă cu un Blt în 0x71F85C.
- Cu panoul ORDER deschis, oprirea lui completă nu mai schimbă timpul pe cadru (`disec.sh`): după v17.2, costul rămas la porți nu vine din panou.

## Diferențe față de single-player, din v17.4
- Rolul e la [0x6CDBCC]+0x524 (0 = single-player). Verificările care țin de reguli, scoase: 0x5975BB (F4), 0x521F64 (plata reparației în service), 0x4D7F24 și 0x4D7F6F (foaia de livrare).
- Evenimentele AI ajung la 0x4D7610(jucător, cod, date); codul 11 = comandă încheiată. Foaia e mesajul de tip 5 al obiectului [0x6F2390] (+0x3C tip, +0x34/+0x38 valori), cu sumele la 0x6F23E0/0x6F23E4.
- Starea vehiculului: 0x546140(vehicul, float[49]) o citește, 0x546010 o pune înapoi: caroserie (9), alte 5, uzură (27), kilometri, benzină etc.
- `mp_save.dat` versiunea 2 („TSV2”): cei 68 de octeți vechi + cele 49 de valori.

## Căutarea gazdei, din v17.5
- 0x518F40 (stare 2, client): limita totală de la 0x518F7B, apoi „Server not found”. 0x5C3320 caută sesiunea cel mult o dată la intervalul de la 0x5C33A6. Ambele foloseau constanta 10000 ms de la 0x64A5E0.
- Căutarea e `EnumSessions` (0x60151C, timeout implicit, flaguri 0x81). „Please wait” = încă se caută; „You are connected. Please wait” = conectat, așteaptă gazda.

## Conexiunea proprie, din v18 (`src/net.c`)
- Jocul cere `CoCreateInstance` la 0x600C5C (IDirectPlay4A) și 0x601382 (IDirectPlayLobby, doar pentru adresă). Ambele merg acum la `ncreate_`, care dă obiecte proprii cu metodele folosite de joc.
- IP-ul scris la JOIN e textul de la 0x722EE8. Mesajele: 16 octeți (tip, de la, către, lungime) + date; tip 1 jucător nou, 2 plecat, 3 date, 4 semn de viață la 2 s. Fără date 20 s, legătura se închide.
- La conectare, ambele trimit „KOTR” + versiunea; altceva e refuzat.
- Datele inițializate (.data) nu ajung în secțiunea `.kotrd`: valorile de pornire se pun în `ninit_`.

## Rubberband, din v18.2
- Nod jucător: +0x1F0 oponent în cursa curentă (0x4772B0 pune după el bitul 0x80 la +0x60), +0x1F8 minus distanța rămasă până la destinație, +0x148 valoare care creste mereu, nu o viteza (vezi v18.3).
- 0x41AAA0 dă viteza (m/s) unui șofer care nu e încărcat ca vehicul: max(50 km/h, viteza medie a jucătorului de la 0x66B6A0) x (1 - avarie/2); pentru oponenți viteza jucătorului x (1 +/- 0,4 x min(diferența/300 m, 1)), minimum 35 km/h; tipul 5 x 1,3. Modificat la 0x41AB83, 0x41AC50, 0x41AC65, 0x41ACAB, 0x41ACC0.
- 0x4D4660 dă viteza dorită a unui camion încărcat. Pentru oponenți o înmulțea cu 0,75-1,5 după diferența față de jucător (maximum la ~350 m). Sărit la 0x4D46B8.
- Șoferii obișnuiți au plafon de 20 m/s (72 km/h), oponenții nu (fizică +0x4078 = 0, scris la 0x4CF863); ținta lor e 30 m/s.
- Arcade înmulțește aderența roților cu 2 (0x67337C, citit la 0x4F493B). E setarea aleasă în meniu, neschimbată.
- Nodurile AI ale celuilalt calculator (+0x60 bit 0x100) nu sunt mișcate (0x42D8B0) și nici actualizate prin rețea: poziția +0x138 rămâne veche. Copiile lor încărcate nu au fizică (+0x5460 = 0).

## Doi jucători, din v18.3
- Fizica NPC-urilor: 0x4CF640 cheamă 0x4CEE00 (intră: sub 80 m de vehiculul local) și 0x4CEEA0 (iese: peste 300 m, sau peste 100 m dacă merge drept pe bandă). Bitul 1 la nod +0x60 = cu fizică. Fără ea, camionul e mutat pe drum cu viteza dorită din 0x4D4660. Cârlige la 0x4CF811 și 0x4CF836.
- Ce văd șoferii: 0x4D49F0 trece prin lista de vehicule și citește +0x50A0 (matrice) și +0x50DC (viteză). Doar 0x4CF640 le împrospăta, deci la copii rămâneau vechi. Modul le copiază din +0x204 și +0x1B0 la fiecare cadru.
- Fizică +0x405C banda aleasă, +0x4070 bit 2 depășire, bit 8 frână, +0x4064 benzile ocupate, +0x2714 accelerația și +0x2716 frâna jucătorului (16 biți).
- Un vehicul e încărcat doar dacă e la peste 150 m de jucător (0x68C088), ca să nu apară din senin.
- Traficul: șters la peste 330 m încărcat (0x66B740) sau 700 m neîncărcat (0x66B748); marcajul e la 0x421282.
- Nod +0x148 nu e viteza: valoarea crește fără limită la șoferii neîncărcați. Jocul original o folosea totuși ca viteză de bază, prin 0x66B6A0.
- Ceasul: 0x602EA0 -> 0x603580 -> 0x604DFB (CPUID + RDTSC), chemat și la fiecare rază din scenă (0x5F1850).
- Perechile de ciocnire: filtrul de la 0x4E9900 trece acum prin `pair_`.

## Cum conduc soferii AI, din v18.4
- 0x506F90(tech, greutate, &treapta, &x) = viteza maxima (m/s) a unui camion, peste toate treptele; 0x4FEE60 o cheama pentru fizica din ecx. Tabelul de date tehnice: 0x970 octeti pe model, numele la 0x6970C6, numarul la 0x6CD28C; vehicul +0x28B4 si fizica +0x8CC = indexul.
- 0x4D4660: ebp+0x10 = viteza dorita in curbe si trafic (30 m/s, sau 20 daca fizica +0x4078 = 1), ebp+0x34 = pe drum drept (viteza maxima a camionului, doar pentru oponenti). In curbe: acceleratie laterala 5 m/s2, privire inainte 5 s. Fata de masina din fata: v = sqrt(10 x (d - 10)), vazuta pana la 150 m. Modul scrie ambele la 0x4D46B6 (`aim_`).
- Fisa camionului: [0x68BF38][[nod+0x204]+4], +0x14 numele tehnic, [+8]+0xC modelul. Imbunatatirile: [[nod+0x204]+0x10] + 16*i: 0 motor, 9 cauciucuri (1 sau 2), 13 frane; aplicate la crearea fizicii de 0x51F7E0, chemata la 0x4D0A27 (`up_`).
- O imbunatatire e un obiect de 0x34 octeti: 3 valori minime (uzat), 3 maxime (nou) la +0xC, +0x24 starea, +0x28 nivelul, +0x2C cate niveluri. Motorul: fizica +0x3EBC, de exemplu 950 -> 1330.
- 0x41B110 cheama 0x41AAA0 (drumul facut intr-un pas de un sofer fara fizica); viteza sarea direct la cea dorita. `go_` o limiteaza la +1,1 (1,4 cu motor) si -5 m/s2.
- 0x4CF1C1: la trecerea pe fizica, viteza peste 18 m/s era taiata la 18.

## Toată harta, din v19
- Harta = 40 de module în `ENV` (aa…dr). Lumea +0x1D4 = lista modulelor încărcate (nod +8 următorul, +0x3C numele); camera curentă: [lumea+0x1E8]+0x4C, cameră +0x24 = modulul ei. Portal = nod de scenă tip 0xE cu bitul 2 la +0x28: +0x80 camera țintă (0 = neîncărcată), +0x84 numele modulului.
- Încărcătorul: [lumea+0x1E4], 0x5E3B00(0xFFF, nume) cere sau termină, 0x5E3AC0 termină, +0x10 gata, +0x14 numele în lucru. 0x5D9160 descărca vecinii la 0x5D92BC. 0x5D8D70 = mutarea directă în altă zonă; acum trece prin `salt_`. `harta_` cere pe rând orice modul spre care duce un portal neîncărcat.
- 0x4D89A0(număr) = vehicul încărcat. Jocul îl folosea ca „e lângă jucător” la alegerea concurenților (0x45E4B0, 0x45E6A0, 0x45E880) și a altor evenimente; acolo e acum `aprp_`: încărcat și la sub 1 km de un jucător.
- 0x424640 hotărăște ce vehicule se încarcă: după distanță, cât ține bugetul [lumea+0x2C0+0x7D0].
- 0x57C0F0 dă numărul de ordine al unui obiect mobil (100-399); la 400 jocul se închidea cu `Moving_Priority>=BEGIN_PRIOR`. Acum numerele se împart (`prio_`).
- Vederea: [lumea+0x1D8] +0x10 ceața departe, +0x18 aproape, +0x20 planul îndepărtat (= +0x10 x `frpl_*` din WEATHER.INI). Cerul își ia ceața separat, la 0x5A8E78; `dep_` scalează după el, la 0x5A8F59.
- Detaliile: 0x5F9711 alege varianta unui obiect după distanță (0x5F97F1) sau mărimea pe ecran (0x5F9747); peste ultimul prag, obiectul nu se mai desenează.
- Traficul: generatorul alege un punct la 2 x 0x66B738 de jucător, cu minimum 0x66B738; limita de număr la 0x4213CD.
- 0x5C2AB0 trimite la fiecare cadru un mesaj cu starea tuturor obiectelor proprii (circa 300 de octeți pe vehicul, 5 intrări), prin 0x5C2B80 pentru fiecare. ID = 10 x număr + 1.000.000 + 0..5; +1 e matricea. `rar_` le rărește după distanță.

## Comenzi și misiuni, din v20
- Orașe: 0x68BE20..24 (0-10 au depozite): +0 numele intern, +0xC numele afișat, +0x1C..0x20 porțile, câte 16 octeți: nodul (index în 0x68BE60, poziția la +0x30), bit 0 = descărcare, comanda de camion, comanda de mașină. Poarta 1 e cea de descărcare.
- Comanda: +0 marfa, +4 și +8 = -1, +0xC orașul de destinație, +0x10 când expiră (ceasul jocului, 0x689780), +0x18 termenul în secunde, +0x20 cota.
- Încărcătura jucătorului: vector de 0x90 octeți la +0x1C..0x20 din fișa semiremorcii (nod +0x208) sau a camionului (nod +0x204): +0 marfa, +0xC destinația, +0x10 orașul de plecare, +0x1C nodul de încărcare, +0x40 prețul (plata maximă = x1,5), +0x58 termenul, +0x60 cota.
- Livrarea e recunoscută după dispariția unei încărcături, urmată de creșterea banilor (+0x88). La renunțare banii scad.
- Mesajele misiunilor: tipul 0x384 cu semnul `MIS` la +0x90; comenzi: 0 stare (la 1 s), 1 livrat, 2 provocare, 3 acceptare, 4 renunțare, 5 comanda luată.
- Reglaje în `src/qol.c`: procentele din `livrat_` și `mprim_`, `TCONV` (fereastra de convoi).
- Punctul de start: 0x68A900 (3 double), citit la 0x4230BE; jocul își calculează singur camera. Folosit de `altoras.sh`.

## GreyStone și șoferii de angajat, din v21
- Steagul multiplayer (0x68C27C) alege harta modului Trial (modulul `tr`) pentru zona GreyStone, în trei locuri: materialele vegetației (0x613CCC), orientarea terenului (0x614168), camera `room_tr_000` (0x619222). În lumea deschisă `tr` nu există, iar jocul cădea la 0x4C4757. Cele trei salturi sunt scoase, deci se folosește `aa`, ca în single-player.
- Evenimentele periodice ale jocului: lista de la 0x68A8FC, nod +8 = evenimentul, +0x10 ora (double), +0x18 perioada, +0x20 numele, +0x28 funcția. `updateGhosts` (0x420FC0, la 6 s) cheamă la client completarea șoferilor de angajat (0x423BC0).
- 0x419100 (șofer -> de angajat) cere ca fișa de încărcătură să fie goală (+0x1C = +0x20), altfel `Internal error 742`, Ai_main.cpp:4914. `gol_` filtrează candidații la 0x45E0C2: nu e condus de celălalt calculator (nod +0x61, bitul 1 = al celuilalt) și nici camionul (+0x204), nici semiremorca (+0x208) nu au marfă.

## Ambuteiajele, din v22
- `detectJams` (0x420130) caută mașini blocate una lângă alta și le marchează cu bitul 2 la nod +0x60. Peste 2 marcate: 0x68C098 = 1, până la următoarea verificare.
- Cu semnalul pornit, 0x424640 (ce vehicule se încarcă) dădea prioritate 0 la 0x424E0D oricărui vehicul aflat la peste 450 m (0x64A788) de jucătorul local, iar cele cu prioritate 0 se descarcă la 0x4253FB. Dispăreau toate vehiculele conduse de acel calculator, și din copia celuilalt.
- `s_jamn` (0x4202DA) ține minte nodurile din coadă; `s_jam` (0x424E0D) pune prioritatea 0 doar pentru ele, și doar dacă sunt la peste 450 m și de celălalt jucător.

## Rețeaua și startul, din v23
- Trafic măsurat în v22: 49% era mesajul 0x3E0 (fișa AI a fiecărui șofer: stare, drum, viteză), trimis de 0x46DE00 la fiecare cadru pentru toți șoferii proprii. `ai_` (0x46DEC1) îl trimite imediat la o schimbare de stare, la 100 ms (sub 1 km) sau 500 ms (mai departe) pentru poziție și viteză, la 2 s dacă nu s-a schimbat nimic.
- Un mesaj compus: lungime, număr de înregistrări, apoi înregistrări. Tip 0x78: id, lungime, date. Tip 7: id, un octet, 6 float (poziție și unghiuri), 30 de octeți.
- `rar_` (0x5C2AD6) folosește milisecunde, nu cadre: tabelul `PER` [clasa de distanță][treapta]. Camionul jucătorului pleacă la fiecare cadru pe treapta 0. Un obiect nemișcat de o secundă trece pe clasa „pe loc”.
- `QBY` = octeții care așteaptă în coada modului. Peste 7000, treapta `TR` urcă (0-3); peste 24000 pleacă doar camionul jucătorului. `SO_SNDBUF` = 24 KB, ca întârzierea să se vadă în coada modului, nu în Windows.
- `loc_`: startul stației 1 = (-4058,2, -2246,2, 31), în parcarea 18 (WestWood, 9 locuri). Jocul mută camionul pe cel mai apropiat drum, adică pe banda din parcare. Celelalte stații: +15 m pe X, ca înainte.
