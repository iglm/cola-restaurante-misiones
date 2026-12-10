import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COLA = ROOT / "cola.py"


def run(archivo, *args):
    return subprocess.run(
        [sys.executable, str(COLA), "--file", str(archivo), *args],
        capture_output=True, text=True,
    )


class ColaRestauranteTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.archivo = Path(self.tmp.name) / "cola.md"
        self.archivo.write_text("# Cola\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_fifo_y_fogon_unico(self):
        self.assertEqual(run(self.archivo, "add", "P1", "primera").returncode, 0)
        self.assertEqual(run(self.archivo, "add", "P2", "segunda").returncode, 0)
        self.assertIn("Q-01", run(self.archivo, "next").stdout)
        self.assertEqual(run(self.archivo, "start", "Q-01").returncode, 0)
        # Segundo plato en el fogón: rechazado mecánicamente.
        rechazo = run(self.archivo, "start", "Q-02")
        self.assertNotEqual(rechazo.returncode, 0)
        self.assertIn("fogón", rechazo.stderr + rechazo.stdout)
        self.assertIn("terminar primero Q-01", run(self.archivo, "next").stdout)

    def test_cierre_con_evidencia_libera_fogon(self):
        run(self.archivo, "add", "P1", "primera")
        run(self.archivo, "add", "P1", "segunda")
        run(self.archivo, "start", "Q-01")
        self.assertEqual(run(self.archivo, "close", "Q-01", "evidencia verificada").returncode, 0)
        self.assertIn("Q-02", run(self.archivo, "next").stdout)
        self.assertIn("cerrado: evidencia verificada", self.archivo.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
