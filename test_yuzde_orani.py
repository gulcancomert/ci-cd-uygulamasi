import unittest

from quality import defect_rate


class YuzdeOraniTesti(unittest.TestCase):
    def test_yuz_parcada_uc_hata(self):
        self.assertEqual(defect_rate(100, 3), 4.0)