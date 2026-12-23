# Changelog

## v3 (2026-12-23)
- Reparat crash-ul `Internal error 9969` la încărcarea celui de-al doilea jucător. Fiecare calculator își crea propriii DEALER (camioane parcate la vânzare) și îi anunța incomplet în rețea.
- În multiplayer nu mai apar camioane la vânzare, deocamdată. În single-player rămân.
- Traficul creat pe fiecare calculator primește nume unice, ca să nu mai apară `Player already exist`.
- Dacă o mașină există doar pe un calculator, mesajele despre ea sunt ignorate în loc să închidă jocul.
- Verificat în emulator, netestat încă în joc.

## v2 (2026-12-23)
- Reparat crash-ul la conectarea celui de-al doilea jucător (`Player already exist $$$_LIVE_0_0`): fiecare calculator primește un nume intern unic.
- Fiecare jucător pornește pe alt loc de parcare, la 15 m de celălalt.
- Testat în joc: numele unic și parcarea separată merg; crash nou la dealeri, reparat în v3.

## v1 (2026-12-23)
- Modul Circuit încarcă harta campaniei (`ENV`) în loc de `MENV`.
