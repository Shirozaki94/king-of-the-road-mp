# King of the Road MP

Mod pentru **Hard Truck 2: King of the Road** (versiunea GOG) care pornește multiplayerul nativ al jocului pe harta campaniei. În lucru.

Repo-ul conține doar modificările. Îți trebuie jocul instalat; `king.exe` nu este modificat.

## Instalare (pe fiecare calculator)
1. Descarcă [arhiva](https://github.com/Shirozaki94/king-of-the-road-mp/archive/refs/heads/main.zip) și dezarhiveaz-o, de exemplu în `D:\king-of-the-road-mp`.
2. Rulează `actualizeaza-mod.bat`. Ia ultima versiune, creează `king_mp_open.exe` în folderul jocului și pune pe Desktop scurtătura **Hard Truck 2 MP**.

Pentru update, rulează din nou `actualizeaza-mod.bat`. Toți jucătorii trebuie să aibă aceeași versiune.

## Joc
Windows trebuie să aibă DirectPlay activat (Windows Features → Legacy Components).

1. Host: MULTIPLAYER → TCP/IP → HOST → **Circuit**.
2. Ceilalți: MULTIPLAYER → TCP/IP → JOIN, cu IP-ul hostului.

Joacă numai în LAN sau VPN, cu oameni de încredere: jocul acceptă pachetele de rețea fără să le verifice.

## Stare
| Funcție | Stare |
|---|---|
| Curse în LAN, joc original | merge |
| Harta campaniei în multiplayer | v3, de testat |
| Camioane la vânzare în multiplayer | oprite temporar |
| Marfă, magazine, economie comună | neverificat |

Trial poate avea terenul greșit în `king_mp_open.exe`. Pentru Trial folosește `king.exe`.

Detalii tehnice: [docs/reverse-engineering.md](docs/reverse-engineering.md). Istoric: [CHANGELOG.md](CHANGELOG.md).
