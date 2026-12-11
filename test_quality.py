import unittest

from quality import defect_rate


class DefectRateTests(unittest.TestCase):
    def test_three_defects_in_two_hundred_parts(self):
        self.assertAlmostEqual(defect_rate(200, 3), 1.5)

    def test_no_defects(self):
        self.assertEqual(defect_rate(200, 0), 0.0)

    def test_all_parts_are_defective(self):
        self.assertEqual(defect_rate(200, 200), 100.0)

    def test_zero_inspected_parts(self):
        with self.assertRaises(ValueError):
            defect_rate(0, 0)

    def test_negative_defective_count(self):
        with self.assertRaises(ValueError):
            defect_rate(200, -1)

    def test_more_defects_than_inspected_parts(self):
        with self.assertRaises(ValueError):
            defect_rate(200, 201)


if __name__ == "__main__":
    unittest.main()
