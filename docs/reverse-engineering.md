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
Pozitie +0x1A4 (3 float), matrice 3x4 +0x2C4, tip vehicul +0x28B4, jucator AI +0x509C, netID +0x4B4.

## Crash-uri
Loguri in folderul jocului: `aimsg.log`, `warn.log`, `ht2_gog.log`.

## De verificat
- Traficul e acelasi pe ambele calculatoare?
- Comenzile si economia (zona 0x56F6A0) verifica rolul de retea si pot fi blocate.
