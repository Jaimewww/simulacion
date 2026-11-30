import math
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLOTS = ("uniforme", "exponencial", "comparacion_lambda")


class SimulacionesTest(unittest.TestCase):
    def test_ejecucion_python_y_java(self):
        classes = tempfile.TemporaryDirectory()
        self.addCleanup(classes.cleanup)
        compilation = subprocess.run(
            ["javac", "--release", "17", "-Xlint:all", "-d", classes.name,
             *map(str, sorted((ROOT.parent / "java").glob("*.java")))],
            capture_output=True, text=True,
        )
        self.assertEqual(compilation.returncode, 0, compilation.stderr)
        self.assertEqual(compilation.stdout, "")
        self.assertEqual(compilation.stderr, "")
        implementations = (
            ("Python", [sys.executable, str(ROOT / "simulacion.py")], "png"),
            ("Java", ["java", "-cp", classes.name, "Simulacion"], "svg"),
        )
        for name, command, extension in implementations:
            with self.subTest(implementacion=name), tempfile.TemporaryDirectory() as directory:
                output = Path(directory)
                result = subprocess.run(
                    [*command, str(output)], capture_output=True, text=True,
                    env={**os.environ, "MPLBACKEND": "Agg"},
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stderr, "")
                lines = result.stdout.splitlines()
                self.assertEqual(lines[0], "Muestra uniforme: 10000")
                uniform_mean, uniform_variance = self.values(lines[1], "Uniforme:")
                self.assertLess(abs(uniform_mean - 0.5), 0.02)
                self.assertLess(abs(uniform_variance - 1 / 12), 0.005)
                self.assertEqual(lines[2], "Muestra exponencial (lambda=0.5): 10000")
                self.assertEqual(lines[3], "Primeros 10 pares (U, X):")
                for line in lines[4:14]:
                    u, x = map(float, line.split())
                    self.assertTrue(0 < u < 1)
                    self.assertAlmostEqual(x, -math.log1p(-u) / 0.5, places=6)
                self.assertEqual(
                    lines[14],
                    "lambda media_exp media_teo error_media_% var_exp var_teo error_var_%",
                )
                self.assertEqual(len(lines), 18)
                for line, rate in zip(lines[15:], (0.5, 1.0, 2.0), strict=True):
                    actual_rate, mean, theoretical_mean, mean_error, variance, theoretical_variance, variance_error = map(float, line.split())
                    self.assertEqual(actual_rate, rate)
                    self.assertEqual(theoretical_mean, 1 / rate)
                    self.assertEqual(theoretical_variance, 1 / rate**2)
                    for observed, expected, error in (
                        (mean, theoretical_mean, mean_error),
                        (variance, theoretical_variance, variance_error),
                    ):
                        self.assertAlmostEqual(error, 100 * abs(observed - expected) / expected, delta=0.001)
                        self.assertLess(error, 10)
                self.assertEqual(sorted(path.name for path in output.iterdir()),
                                 sorted(f"{name}.{extension}" for name in PLOTS))
                for plot in PLOTS:
                    path = output / f"{plot}.{extension}"
                    if extension == "png":
                        self.assertTrue(path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))
                    else:
                        svg = path.read_text(encoding="utf-8")
                        self.assertTrue(svg.startswith('<svg xmlns="http://www.w3.org/2000/svg"'))
                        self.assertTrue(svg.rstrip().endswith("</svg>"))
                        self.assertEqual(svg.count("<polyline "),
                                         {"uniforme": 0, "exponencial": 1, "comparacion_lambda": 3}[plot])

    def values(self, line, prefix):
        self.assertTrue(line.startswith(prefix))
        return tuple(map(float, line.removeprefix(prefix).split()))


if __name__ == "__main__":
    unittest.main()
