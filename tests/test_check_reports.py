import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("check_reports", ROOT / "tools" / "check_reports.py")
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

SEATS = json.loads((ROOT / "seats.json").read_text())["seats"]
GOOD = (ROOT / "TEMPLATE.md").read_text().replace("ext-NN", "ext-04").replace(
    "Public pool address:", "Public pool address: " + SEATS["ext-04"])
GOOD = "\n".join(line if line.split(":", 1)[1].strip() else line + " NOT RUN (example)"
                 for line in GOOD.strip().splitlines()) + "\n"


class ReportChecks(unittest.TestCase):
    def run_check(self, text, name="ext-04-R1-report.md", seat="ext-04"):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / seat / name
            path.parent.mkdir()
            path.write_text(text)
            return check.check_report(path, SEATS)

    def test_complete_report_passes(self):
        self.assertEqual(self.run_check(GOOD), [])

    def test_empty_field_and_missing_field(self):
        self.assertTrue(any("has no value" in e for e in self.run_check(GOOD.replace(" NOT RUN (example)", "", 1))))
        without = "\n".join(l for l in GOOD.splitlines() if not l.startswith("Clock"))
        self.assertTrue(any('missing the line "Clock"' in e for e in self.run_check(without)))

    def test_wrong_pool_name_and_directory(self):
        self.assertTrue(any("pool address" in e for e in self.run_check(GOOD.replace(SEATS["ext-04"], SEATS["ext-05"]))))
        self.assertTrue(self.run_check(GOOD, name="report.md"))
        self.assertTrue(any("directory" in e for e in self.run_check(GOOD, seat="ext-05")))
        self.assertTrue(any("not a seat" in e for e in self.run_check(GOOD, name="ext-19-R1-report.md", seat="ext-19")))

    def test_addresses(self):
        self.assertTrue(any("IP address" in e for e in self.run_check(GOOD + "host 203.0.113.7\n")))
        self.assertTrue(any("IP address" in e for e in self.run_check(GOOD + "host 2001:db8:0:1:0:0:0:7\n")))
        harmless = GOOD + "rpc 127.0.0.1:8081, nginx 1.28.0, 10,002.1788215 TOS at 2026-12-07T12:00:35Z, lt 432938000011\n"
        self.assertEqual(self.run_check(harmless), [])

    def test_secrets(self):
        self.assertTrue(self.run_check(GOOD + "private key: 0123456789abcdef0123\n"))
        self.assertTrue(self.run_check(GOOD + "-----BEGIN OPENSSH PRIVATE KEY-----\n"))
        self.assertTrue(self.run_check(GOOD + " ".join(["abandon"] * 24) + "\n"))

    def test_scope(self):
        self.assertEqual(check.check_scope(["epoch9/ext-04/ext-04-R1-report.md"]), [])
        self.assertTrue(check.check_scope(["tools/check_reports.py"]))
        self.assertTrue(check.check_scope(["epoch9/ext-04/notes.txt"]))
        self.assertTrue(check.check_scope(["epoch9/ext-04/ext-04-R1-report.md", "epoch9/ext-05/ext-05-R1-report.md"]))


if __name__ == "__main__":
    unittest.main()
