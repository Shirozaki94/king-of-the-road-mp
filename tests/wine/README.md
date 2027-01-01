# Testare fără două calculatoare

Pornește două instanțe ale jocului sub Wine 9 pe Linux, fiecare cu ecran virtual și IP propriu, conectate între ele. Așa a fost găsit și reparat blocajul din v10.

- `dp.c`: înlocuitor pentru DirectPlay (Wine 9 nu poate fi host). Doar pentru teste. Scrie în `dp.log`, în fiecare secundă, cadrele, mesajele trimise și primite și coada.
- `ach.c`: înlocuitor pentru `ht2ach.dll`; ține fereastra jocului pe tot ecranul virtual.
- `mk.py`: schimbă două dimensiuni de fereastră în copia de test.
- `go.sh exe`: pornește ambele jocuri, creează sesiunea și apasă START. `ui.sh A|B click x y` sau `key K`.
- `cmp.py`: compară pozițiile mașinilor și remorcilor între cele două jocuri.
- `drive.py`: pilot automat prin tastatură. `soak.py secunde seed`: condus și meniuri la întâmplare, se oprește dacă un joc nu mai avansează 6 secunde.

Pregătire: `/run/user/0` trebuie să existe; două namespace-uri de rețea, `ga` (192.168.77.1) și `gb` (192.168.77.2); CLSID-ul DirectPlay `{D1EB6D20-8923-11D0-9D97-00A0C90A43CB}` îndreptat spre `dpstub.dll`; `VideoMemorySize=256` în registrul Wine; `fullscreen=on`, `video=274` în `TRUCK.INI`; nume de șofer diferit pe B. Căile din scripturi sunt cele din mediul meu.

Jocul nu e inclus.

## Viteza (din v17.2)
- `cost.py SEC`: timp de procesor pe cadru, pentru firul principal. `dd.py A|B SEC`: operații DirectDraw pe cadru, cu adresa de unde sunt cerute.
- `panou.sh EXE`: single-player pe `ddraw.dll` de la GOG (cu `DDA=1`), măsoară cu și fără panoul ORDER, verificat pe ecran. Rulați versiunile alternativ, de cel puțin două ori: cifrele variază mult.
- `memo.sh EXE`: memoria înainte și după 5 minute de taste la întâmplare.
- `rubber.py exe`: regulile de viteză ale șoferilor (departe și lângă jucător), rulate în emulator. `fixvit.py km/h` + `viteze.py sec`: aceleași viteze, măsurate în joc cu viteza jucătorului ținută fix.
- `treceri.py sec`: numără mașinile AI care trec una prin alta, după calculatorul care le conduce. `copii.py`: mașinile celuilalt calculator, cum se văd aici.
- `pilot.py` + `cursa3.py sec km/h sec_urme`: clientul ia o comandă cu oponenți și o conduce cu tastele, gazda vine după el. Învață drumurile din urmele NPC-urilor. De pornit cu un camion nou, fără `mp_save.dat`.
- `fizprop.py sec`: câte NPC-uri de lângă celălalt jucător au fizică. `baraj.py A|B n`: camionul unui jucător în fața unui NPC. `supra.py sec`: mașini suprapuse lângă jucători. `blocaj.py A|B n`: camion intrat în altă mașină. `prof.py A|B n`: unde își pierde jocul timpul.
- Testele care teleportează camionul (`mv.py`, `traseu.py`) nu schimbă mereu regiunea: camionul poate ajunge în afara hărții încărcate. Pentru drum lung, folosește `cursa3.py`.
- `masura.py sec fisier` + `concurenti.py fisier`: viteza medie, maxima si acceleratia fiecarui concurent, din fizica. `vmax.py`: modelul si viteza maxima a fiecarui camion incarcat. `oprit.py sec`: de ce sta camionul pe loc in cursa condusa.

Din v19: `incearca.sh` (construiește, pornește, urmărește încărcarea hărții), `module.py` (zone, vehicule, memorie), `adrese.py` (spațiul de adrese), `salt.py` (mutarea între zone), `compara.py` și `vedere.py` (distanța de vedere), `cadre.py` (timp pe cadru), `salturi.py` (concurenți care sar), `sinc.py` (diferența de poziție între jocuri), `retea.sh`, `obiecte.py`, `mesaje.py` și `cap.py` (consumul de rețea).

Din v20: `misiuni.py convoi|duel|renunta` (misiunile cap-coadă), `livr.py` (o livrare), `porti.py` (comenzile de la porți în ambele jocuri), `altoras.sh` și `start_din.py` (un joc pornit din alt oraș), `suprapuse.py` (vehicule intrate unul în altul și distanța lor față de jucători).

Din v21: `douaorase.sh exe "x y z" "x y z"` (fiecare joc pornește din alt oraș), `doidrumeti.py sec orașeA orașeB` (două camioane conduse cu tastele, din oraș în oraș; rutele vin din `drumuri.py`, adică din fișierele `.way`), `angajat742.py` (provoacă eroarea 742 la client: fără reparație jocul se închide), `memorie.py` și `memtip.py` (vehicule încărcate și memorie, cu memoria bibliotecilor Linux separată), `ev.py` (evenimentele periodice).

Din v22: `ambuteiaj.py fortat|real` (câte vehicule se descarcă la un ambuteiaj), `coada.py` și `coada2.py` (se descarcă doar coada, nu și cea de lângă celălalt jucător), `prinde.py` (semnalează scăderile mari de vehicule), `sonda.py` (arată cine cere descărcarea).

Din v23: `internet.py` (legătură simulată între cele două jocuri: întârziere, variație, upload limitat, pierderi; se schimbă din mers prin `/tmp/net.cfg`), `pornire.sh` (două jocuri prin ea), `pornire2.sh` (limita e pusă încă de la conectare), `lag.py` (cât rămâne în urmă copia celuilalt camion), `flux.py` (ce conține traficul), `copie.py`, `parcari.py`, `parcate.py`, `vecini.py` și `langa.sh` (al doilea jucător pornește lângă primul), `misinet.sh` (Convoi sau Duel prin internetul simulat).
