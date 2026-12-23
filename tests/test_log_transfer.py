import contextlib, io, socket, sys, tempfile, threading, time, unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import log_transfer as lt


def free_port():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


class Transfer(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        base = Path(self.temp.name)
        self.pc, self.laptop = base / "pc", base / "laptop"
        self.pc.mkdir(), self.laptop.mkdir()
        (self.laptop / "king.exe").write_bytes(b"x")
        (self.laptop / "aimsg.log").write_bytes(b"eroare\r\n")
        (self.pc / "cod-lan.txt").write_text("ABCDEFGHJK\n")

    def tearDown(self):
        self.temp.cleanup()

    def run_both(self, answers, port, upload_first=False):
        result = {}
        def pc():
            result["pc"] = lt.download(self.pc, 9, port, "127.0.0.1")
        thread = threading.Thread(target=pc)
        out = io.StringIO()
        with contextlib.redirect_stdout(out), patch("builtins.input", side_effect=answers):
            if upload_first:
                threading.Timer(1, thread.start).start()
            else:
                thread.start(), time.sleep(0.3)
            result["laptop"] = lt.upload(self.laptop, 9, port, "127.255.255.255")
            time.sleep(0.1), thread.join()
        return result, out.getvalue()

    def test_send_then_remembers_code(self):
        result, _ = self.run_both(["127.0.0.1", "abcde-fghjk"], free_port())
        self.assertEqual(result, {"pc": 0, "laptop": 0})
        self.assertEqual((self.pc / "logs/laptop/aimsg.log").read_bytes(), b"eroare\r\n")
        result, _ = self.run_both([], free_port(), upload_first=True)
        self.assertEqual(result, {"pc": 0, "laptop": 0})

    def test_finds_pc_when_ip_changed(self):
        (self.laptop / "cod-pc.txt").write_text("127.0.0.9\nABCDEFGHJK\n")
        result, out = self.run_both([], free_port())
        self.assertEqual(result, {"pc": 0, "laptop": 0})
        self.assertIn("alt IP", out)
        self.assertTrue((self.laptop / "cod-pc.txt").read_text().startswith("127.0.0.1\n"))

    def test_crash_events_travel_too(self):
        with patch.object(lt, "crash_events", return_value=b"<Event/>"):
            result, _ = self.run_both(["127.0.0.1", "ABCDEFGHJK"], free_port())
        self.assertEqual(result, {"pc": 0, "laptop": 0})
        self.assertEqual((self.pc / "logs/laptop/events.xml").read_bytes(), b"<Event/>")
        self.assertEqual((self.pc / "logs/pc/events.xml").read_bytes(), b"<Event/>")

    def test_no_event_log_is_fine(self):
        self.assertEqual(lt.crash_events(), b"")

    def test_wrong_code_writes_nothing(self):
        result, out = self.run_both(["127.0.0.1", "ZZZZZZZZZZ"], free_port())
        self.assertEqual(result, {"pc": 1, "laptop": 1})
        self.assertIn(lt.WRONG, out)
        self.assertFalse((self.pc / "logs").exists())
        self.assertFalse((self.laptop / "cod-pc.txt").exists())

    def test_rejects_other_files(self):
        from zipfile import ZipFile
        memory = io.BytesIO()
        with ZipFile(memory, "w") as archive:
            archive.writestr("../rau.bat", "x")
        with self.assertRaises(ValueError):
            lt.unpack(memory.getvalue(), self.pc / "logs/laptop")


if __name__ == "__main__":
    unittest.main()
