import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))

import metricas as m  # noqa: E402


class TestFormulas(unittest.TestCase):
    def test_basicas(self):
        self.assertAlmostEqual(m.ctr(150, 10000), 1.5)
        self.assertAlmostEqual(m.cpc(300, 150), 2.0)
        self.assertAlmostEqual(m.cpm(300, 10000), 30.0)
        self.assertAlmostEqual(m.cpl(1000, 50), 20.0)
        self.assertAlmostEqual(m.cpa(1000, 10), 100.0)
        self.assertAlmostEqual(m.roas(4000, 1000), 4.0)
        self.assertAlmostEqual(m.roi(1500, 1000), 50.0)
        self.assertAlmostEqual(m.cac(2000, 8), 250.0)

    def test_equilibrio(self):
        self.assertAlmostEqual(m.roas_equilibrio(0.40), 2.5)
        self.assertAlmostEqual(m.cpa_maximo(1200, 0.40), 480.0)

    def test_divisao_por_zero_ou_falta(self):
        self.assertIsNone(m.ctr(10, 0))
        self.assertIsNone(m.cpa(100, None))
        self.assertIsNone(m.roas_equilibrio(0))

    def test_roi_usa_margem_nao_receita(self):
        r = m.calcular_metricas({"investimento": 1000, "receita": 4000, "margem": 0.30})
        self.assertAlmostEqual(r["roas"], 4.0)
        # contribuição = 4000 * 0.30 = 1200; ROI = (1200 - 1000) / 1000 = 20%
        self.assertAlmostEqual(r["roi_%"], 20.0)
        self.assertAlmostEqual(r["margem_contribuicao_apos_midia"], 200.0)

    def test_projecao(self):
        r = m.projetar(1000, 500, 0.5, m.Cenario("x", cpm=20, ctr_pct=1, conv_lp_pct=10, fechamento_pct=10))
        self.assertAlmostEqual(r["impressoes"], 50000)
        self.assertAlmostEqual(r["cliques"], 500)
        self.assertAlmostEqual(r["leads"], 50)
        self.assertAlmostEqual(r["vendas"], 5)
        self.assertAlmostEqual(r["receita"], 2500)
        self.assertAlmostEqual(r["contribuicao_apos_midia"], 250)


if __name__ == "__main__":
    unittest.main()
