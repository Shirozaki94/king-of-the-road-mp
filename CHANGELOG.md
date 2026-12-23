# Changelog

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
