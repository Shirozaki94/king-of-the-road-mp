"""Trimite logurile laptopului la PC, prin retea (upload-log.bat pe laptop, download-log.bat pe PC).

Fara cont si fara internet. PC-ul afiseaza un cod; laptopul il cere o singura data. Cele doua
calculatoare isi dovedesc unul altuia ca au acelasi cod inainte sa trimita ceva.
Ordinea in care le pornesti nu conteaza. Protocolul vine din hp2-be-the-cop-lan.
"""

from hashlib import scrypt, sha256
from hmac import compare_digest, digest
from io import BytesIO
from ipaddress import IPv4Address
from pathlib import Path
from secrets import choice, token_bytes
from socket import AF_INET, SO_BROADCAST, SOCK_DGRAM, SOCK_STREAM, SOL_SOCKET, create_connection, socket
from struct import Struct
from subprocess import DEVNULL, PIPE, SubprocessError, run
import sys
from threading import Event, Thread
from time import monotonic, sleep, strftime
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile

PORT = 47853
HELLO = b"KOTRLOG1"
SIZE = Struct(">Q")
MAC = 32
LOGS = ("aimsg.log", "warn.log", "ht2_gog.log", "retea.log", "net.log", "crash.log", "evenimente.log")
NAMES = (*LOGS, "info.txt", "events.xml")
MOST_BYTES = 32 * 1024 * 1024
WAIT_SECONDS = 600
AUTO_SECONDS = 180
LETTERS = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"
WRONG = "Codul difera. Sterge cod-pc.txt de pe laptop si scrie codul afisat pe PC."


def make_key(code: str) -> bytes:
    return scrypt(code.encode(), salt=HELLO, n=2 ** 14, r=8, p=1, dklen=32)


def clean(code: str) -> str:
    return "".join(letter for letter in code.upper() if letter in LETTERS)


def sign(key: bytes, *parts: bytes) -> bytes:
    return digest(key, b"".join(parts), "sha256")


def receive(link, size: int) -> bytes:
    data = bytearray()
    while len(data) < size:
        part = link.recv(min(size - len(data), 1 << 16))
        if not part:
            raise ConnectionError("legatura s-a intrerupt")
        data += part
    return bytes(data)


def read_lines(path: Path) -> list[str]:
    try:
        return [line.strip() for line in path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    except OSError:
        return []


def find_game(root: Path) -> Path | None:
    for place in (*map(Path, read_lines(root / "joc.txt")[:1]), root, root.parent):
        if (place / "king.exe").is_file():
            return place
    return None


def crash_events() -> bytes:
    """Ultimele crash-uri ale jocului din Windows Event Viewer. Doar king.exe si king_mp_open.exe."""
    query = ("*[System[(EventID=1000 or EventID=1001 or EventID=1002)] and "
             "EventData[(Data='king_mp_open.exe' or Data='king.exe')]]")
    try:
        found = run(["wevtutil", "qe", "Application", f"/q:{query}", "/f:xml", "/rd:true", "/c:12"],
                    stdout=PIPE, stderr=DEVNULL, timeout=30)
    except (OSError, SubprocessError):
        return b""
    return found.stdout[:1_000_000] if found.returncode == 0 else b""


def pack(game: Path) -> tuple[bytes, list[str]]:
    exe = game / "king_mp_open.exe"
    version = sha256(exe.read_bytes()).hexdigest() if exe.is_file() else "lipseste"
    memory, names = BytesIO(), []
    with ZipFile(memory, "w", ZIP_DEFLATED, strict_timestamps=False) as archive:
        archive.writestr("info.txt", f"trimis {strftime('%Y-%m-%d %H:%M:%S')}\nking_mp_open.exe {version}\n")
        if events := crash_events():
            archive.writestr("events.xml", events)
            names.append("events.xml")
        for name in LOGS:
            path = game / name
            if path.is_file() and path.stat().st_size < MOST_BYTES // 4:
                archive.write(path, name)
                names.append(name)
    return memory.getvalue(), names


def unpack(blob: bytes, folder: Path) -> list[str]:
    """Doar fisierele asteptate, doar in acest folder."""
    folder.mkdir(parents=True, exist_ok=True)
    with ZipFile(BytesIO(blob)) as archive:
        entries = archive.infolist()
        if any(entry.filename not in NAMES for entry in entries) or sum(e.file_size for e in entries) > MOST_BYTES:
            raise ValueError("continut neasteptat")
        for name in NAMES:
            (folder / name).unlink(missing_ok=True)
        for entry in entries:
            (folder / entry.filename).write_bytes(archive.read(entry))
        return [entry.filename for entry in entries]


def give(link, key: bytes, blob: bytes) -> bool:
    if receive(link, len(HELLO)) != HELLO:
        raise ConnectionError("raspuns necunoscut")
    theirs, ours = receive(link, 32), token_bytes(32)
    link.sendall(ours + sign(key, b"give", theirs, ours))
    if not compare_digest(receive(link, MAC), sign(key, b"take", theirs, ours)):
        raise PermissionError
    size = SIZE.pack(len(blob))
    link.sendall(size + sign(key, b"logs", theirs, ours, size, blob) + blob)
    return compare_digest(receive(link, MAC), sign(key, b"done", theirs, ours))


def take(link, key: bytes, folder: Path) -> list[str]:
    ours = token_bytes(32)
    link.sendall(HELLO + ours)
    theirs = receive(link, 32)
    if not compare_digest(receive(link, MAC), sign(key, b"give", ours, theirs)):
        link.sendall(bytes(MAC))
        raise PermissionError
    link.sendall(sign(key, b"take", ours, theirs))
    size = receive(link, SIZE.size)
    count, = SIZE.unpack(size)
    if count > MOST_BYTES:
        raise ValueError("prea mare")
    mac = receive(link, MAC)
    blob = receive(link, count)
    if not compare_digest(mac, sign(key, b"logs", ours, theirs, size, blob)):
        raise PermissionError
    names = unpack(blob, folder)
    link.sendall(sign(key, b"done", ours, theirs))
    return names


def lan_address() -> str:
    """Adresa placii prin care PC-ul iese la router. Nu trimite nimic."""
    with socket(AF_INET, SOCK_DGRAM) as probe:
        probe.connect(("192.0.2.1", 1))
        return probe.getsockname()[0]


def answer_search(key: bytes, port: int, stop: Event) -> None:
    """PC: raspunde laptopului care il cauta, daca are acelasi cod."""
    with socket(AF_INET, SOCK_DGRAM) as link:
        try:
            link.bind(("", port))
        except OSError:
            return
        link.settimeout(0.5)
        while not stop.is_set():
            try:
                data, peer = link.recvfrom(256)
                if len(data) == 64 and compare_digest(data[32:], sign(key, b"find", data[:32])):
                    link.sendto(sign(key, b"here", data[:32]), peer)
            except OSError:
                continue


def search_pc(key: bytes, port: int, broadcast: str = "255.255.255.255") -> str | None:
    """Laptop: gaseste PC-ul in reteaua locala, fara IP."""
    nonce = token_bytes(32)
    with socket(AF_INET, SOCK_DGRAM) as link:
        try:
            link.setsockopt(SOL_SOCKET, SO_BROADCAST, 1)
            link.settimeout(1.5)
            link.sendto(nonce + sign(key, b"find", nonce), (broadcast, port))
            data, peer = link.recvfrom(256)
        except OSError:
            return None
        return peer[0] if compare_digest(data, sign(key, b"here", nonce)) else None


def upload(root: Path, wait: float = WAIT_SECONDS, port: int = PORT, broadcast: str = "255.255.255.255") -> int:
    game = find_game(root)
    if game is None:
        print("Nu gasesc jocul. Ruleaza intai actualizeaza-mod.bat.")
        return 1
    memo = root / "cod-pc.txt"
    saved = read_lines(memo)
    if len(saved) < 2:
        print("Prima data: porneste download-log.bat pe PC si scrie aici ce afiseaza.")
        host = input("IP-ul PC-ului: ").strip()
        code = clean(input("Codul: "))
        try:
            if not IPv4Address(host).is_private:
                raise ValueError
        except ValueError:
            print("IP gresit. Trebuie sa arate ca 192.168.x.x.")
            return 1
    else:
        host, code = saved[0], clean(saved[1])
    key = make_key(code)
    blob, names = pack(game)
    print(f"Trimit {', '.join(names) or 'doar versiunea'} la {host}. Astept PC-ul...", flush=True)
    deadline = monotonic() + wait
    while monotonic() < deadline:
        try:
            with create_connection((host, port), timeout=5) as link:
                link.settimeout(30)
                if give(link, key, blob):
                    memo.write_text(f"{host}\n{code}\n", encoding="utf-8")
                    print("GATA. Logurile sunt pe PC.")
                    return 0
        except PermissionError:
            print(WRONG)
            return 1
        except OSError:
            if found := search_pc(key, port, broadcast):
                if found != host:
                    print(f"PC-ul are alt IP acum: {found}")
                host = found
                continue
        sleep(min(2.0, max(0.0, deadline - monotonic())))
    print("PC-ul nu a raspuns. Verifica sa ruleze download-log.bat, IP-ul (cod-pc.txt) si firewall-ul.")
    return 1


def download(root: Path, wait: float = WAIT_SECONDS, port: int = PORT, address: str | None = None) -> int:
    stop = Event()
    try:
        return wait_for_logs(root, wait, port, address or lan_address(), stop)
    finally:
        stop.set()


def wait_for_logs(root: Path, wait: float, port: int, address: str, stop: Event) -> int:
    memo = root / "cod-lan.txt"
    code = clean("".join(read_lines(memo)[:1]))
    if len(code) != 10:
        code = "".join(choice(LETTERS) for _ in range(10))
        memo.write_text(code + "\n", encoding="utf-8")
    key, folder = make_key(code), root / "logs" / "laptop"
    with socket(AF_INET, SOCK_STREAM) as server:
        server.bind((address, port))
        server.listen(1)
        Thread(target=answer_search, args=(key, port, stop), daemon=True).start()
        print("Pe laptop porneste upload-log.bat. Astept...")
        print(f"(Doar daca laptopul le cere: IP {address}, cod {code[:5]}-{code[5:]})", flush=True)
        deadline = monotonic() + wait
        while (left := deadline - monotonic()) > 0:
            server.settimeout(left)
            try:
                link, peer = server.accept()
            except TimeoutError:
                break
            with link:
                if not IPv4Address(peer[0]).is_private:
                    continue
                link.settimeout(30)
                try:
                    names = take(link, key, folder)
                except PermissionError:
                    print("Cod gresit de la", peer[0])
                    continue
                except (OSError, ValueError, BadZipFile) as error:
                    print(f"Nu a mers: {error}. Mai astept.")
                    continue
            if events := crash_events():
                (folder.parent / "pc").mkdir(parents=True, exist_ok=True)
                (folder.parent / "pc" / "events.xml").write_bytes(events)
            print(f"GATA. Am primit: {', '.join(names)}\nFolder: {folder}")
            return 0
    print("Nu a venit nimic de la laptop.")
    return 1


def auto(root: Path, wait: float = AUTO_SECONDS) -> int:
    """Dupa joc (joaca.bat): fiecare calculator isi stie rolul din codul retinut la primul transfer. Nu intreaba nimic."""
    if len(read_lines(root / "cod-pc.txt")) >= 2:
        return upload(root, wait)
    if (root / "cod-lan.txt").is_file():
        print(f"Astept logurile laptopului, cel mult {int(wait) // 60} minute. Poti inchide fereastra.")
        return download(root, wait)
    print("Logurile nu se trimit singure pana nu rulezi o data download-log.bat pe PC si upload-log.bat pe laptop.")
    return 0


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    try:
        if sys.argv[1:] == ["auto"]:
            auto(root)  # jocul s-a terminat; un transfer ratat nu e o eroare
            return 0
        return upload(root) if sys.argv[1:] == ["upload"] else download(root)
    except OSError as error:
        print(f"EROARE: {error}")
        return 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyboardInterrupt, EOFError):
        raise SystemExit(1)
