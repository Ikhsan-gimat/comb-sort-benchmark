import unittest
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
from unittest.mock import patch

import main


class CombSortTests(unittest.TestCase):
    def test_in_place(self):
        for values in ([], [1], [-2, 0, -2], [4, 4], list(range(20, -1, -1))):
            with self.subTest(values=values):
                expected = sorted(values)
                result, _ = main.comb_sort(values)
                self.assertIs(result, values)
                self.assertEqual(result, expected)

    def test_comparison_count(self):
        self.assertEqual(main.comb_sort([1, 2])[1], 1)
        self.assertEqual(main.comb_sort([2, 1])[1], 2)

    def test_seeded_arrays(self):
        rng = Random(7)
        for size in range(150):
            data = [rng.randint(-30, 30) for _ in range(size)]
            expected = sorted(data)
            self.assertEqual(main.comb_sort(data)[0], expected)

    @patch.object(main, "COUNT", 2)
    def test_generation_is_repeatable_and_refuses_to_overwrite(self):
        with TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a", Path(tmp) / "b"
            main.generate_test_files(a, 42)
            main.generate_test_files(b, 42)
            for path in a.iterdir():
                self.assertEqual(path.read_bytes(), (b / path.name).read_bytes())
            with self.assertRaises(FileExistsError):
                main.generate_test_files(a, 0)

    def test_each_repeat_starts_unsorted(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "pair.txt"
            path.write_bytes(b"2 1")
            row = main.measure(path, 3)
            self.assertEqual(row[:3], ("pair.txt", 2, 2))
            self.assertEqual(path.read_bytes(), b"2 1")
