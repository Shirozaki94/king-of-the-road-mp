# King of the Road MP

Mod pentru **Hard Truck 2: King of the Road** (versiunea GOG) care pornește multiplayerul nativ al jocului pe harta campaniei. În lucru.

Repo-ul conține doar modificările. Îți trebuie jocul instalat; `king.exe` nu este modificat.

## Instalare (pe fiecare calculator)
1. Descarcă [arhiva](https://github.com/Shirozaki94/king-of-the-road-mp/archive/refs/heads/main.zip) și dezarhiveaz-o, de exemplu în `D:\king-of-the-road-mp`.
2. Rulează `actualizeaza-mod.bat`. Ia ultima versiune, creează `king_mp_open.exe` în folderul jocului și pune pe Desktop scurtătura **Hard Truck 2 MP**.

Pentru update, rulează din nou `actualizeaza-mod.bat`. Toți jucătorii trebuie să aibă aceeași versiune.

## Pornire rapidă
După prima instalare folosește doar `joaca.bat` sau scurtătura **Hard Truck 2 MP** de pe Desktop: ia ultima versiune, pornește jocul, iar la ieșire mută logurile de pe laptop pe PC.

## Pentru un prieten
Trimite-i doar `Hard-Truck-2-MP-prieten.bat`. Prima dată instalează modul în `%LOCALAPPDATA%\HardTruck2MP`, apoi pornește jocul; are nevoie de Windows 10 sau 11 și de jocul de pe GOG. La ieșire, logurile lui rămân pe Desktop, în `loguri-hard-truck.zip`.

## Joc
Windows trebuie să aibă DirectPlay activat (Windows Features → Legacy Components).

În meniul MULTIPLAYER, prima poziție (**CONTINUA**) îți dă ultimul vehicul și banii. Orice alt vehicul începe un joc nou. **G** îi dă colegului de lângă tine €1000.

1. Host: MULTIPLAYER → TCP/IP → HOST → **Circuit**.
2. Ceilalți: MULTIPLAYER → TCP/IP → JOIN, cu IP-ul hostului.

Joacă numai în LAN sau VPN, cu oameni de încredere: jocul acceptă pachetele de rețea fără să le verifice.

## Prin internet, fără VPN
`porturi.bat`, pe ambele calculatoare, deschide 47624 și 2300-2400 (TCP și UDP) în firewall-ul Windows și, prin UPnP, în router. Spune și dacă nu ai IP public. După joc, rulează-l din nou și alege 2. Netestat pe Windows și cu un router real; Radmin VPN rămâne varianta recomandată.

## Loguri de pe celălalt calculator
După un crash, pornește `download-log.bat` pe PC și `upload-log.bat` pe laptop, în orice ordine. Prima dată, laptopul cere IP-ul și codul afișate pe PC, apoi le ține minte și găsește singur PC-ul, chiar dacă IP-ul se schimbă. Logurile ajung în `logs\laptop`, împreună cu crash-urile jocului din Windows Event Viewer (`events.xml`, doar cele pentru `king.exe` și `king_mp_open.exe`). Ai nevoie de Python 3.10 sau mai nou pe ambele.

## Stare
| Funcție | Stare |
|---|---|
| Curse în LAN, joc original | merge |
| Harta campaniei în multiplayer | Merge din v6: mers fluid, coliziuni, damage |
| Stabilitate | v10: 7 minute de test automat fără blocaj |
| Aceeași marfă la amândoi, remorca celuilalt, bani pe F3 | merge din v8 |
| Meniuri fără pauză (ESC, F1, F2, F3) | merge din v10 |
| Camioane fără remorcă în meniul de multiplayer | merge din v11 |
| Încărcare la poartă | merge; camioanele cap-tractor au nevoie întâi de o semiremorcă (T, apoi Num +) |
| Camioane la vânzare și șoferi de angajat | merge din v15; vehiculele se pot cumpăra de oricine din v16 |
| Progres păstrat (vehicul, bani), Alt+Tab, bani între jucători | din v17 |
| Livrare și plată, magazine, economie comună | neverificat |

Trial poate avea terenul greșit în `king_mp_open.exe`. Pentru Trial folosește `king.exe`.

Detalii tehnice: [docs/reverse-engineering.md](docs/reverse-engineering.md). Istoric: [CHANGELOG.md](CHANGELOG.md).
