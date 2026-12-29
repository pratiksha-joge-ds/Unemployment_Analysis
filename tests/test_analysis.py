import unittest
import pandas as pd

from src.analysis import (
    calculate_unemployment_summary,
    calculate_state_analysis,
    calculate_urban_rural_analysis
)


class TestUnemploymentAnalysis(unittest.TestCase):

    def setUp(self):
        self.df = pd.DataFrame({
            "Region": ["Maharashtra", "Gujarat", "Maharashtra", "Gujarat"],
            "Area": ["Urban", "Rural", "Urban", "Rural"],
            "Estimated Unemployment Rate (%)": [10, 8, 12, 6]
        })

    def test_unemployment_summary(self):
        result = calculate_unemployment_summary(self.df)
        self.assertAlmostEqual(
            result.loc[result["Metric"] == "Average Unemployment", "Value"].iloc[0],
            9
        )

    def test_state_analysis(self):
        result = calculate_state_analysis(self.df)
        self.assertEqual(result.iloc[0]["Region"], "Maharashtra")

    def test_urban_rural_analysis(self):
        result = calculate_urban_rural_analysis(self.df)
        self.assertEqual(len(result), 2)


if __name__ == "__main__":
    unittest.main()