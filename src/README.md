# Codul modului

- `mod.c`, `mod.s`, `link.ld`: codul nou, pus în două funcții nefolosite din `king.exe` (0x4E4D40, 0x4E9677).
- `signals.c`, `signals.s`, `signals.ld`: girofar, sirenă, claxon, posturi de poliție, bugetul de memorie (0x6268FE).
- `share.c`, `share.ld`: mașinile reanunțate după schimbarea regiunii, predarea vehiculelor de vânzare între calculatoare (0x66A300).
- `qol.c`, `qol.ld`: meniul de multiplayer, progresul salvat, banii între jucători, distanța, Alt+Tab (secțiune nouă la 0x7BC000).
- `diag.c`, `diag.s`: jurnalul `TRACE` din `aimsg.log`.
- `build.py`: toate modificările de octeți, construirea `mod/patch.json` și testele în emulator. Căile din el sunt cele din mediul meu de lucru, deci trebuie adaptate.
- `test_ids.py`: testul de coliziune a numerelor de mașini.

Necesită `king.exe` original (nu e inclus), `gcc -m32`, `keystone`, `unicorn`, `capstone`.
