import unittest
from engine import run

class ScenarioTests(unittest.TestCase):
    def test_scenarios(self):
        self.assertEqual(run('earlier')['applicable_version']['id'], 'POL-2023')
        self.assertEqual(run('later')['applicable_version']['id'], 'POL-2025')
        from engine import applicable
        self.assertIsNone(applicable('2022-12-31'))
        self.assertEqual(applicable('2025-01-01')['id'], 'POL-2025')

    def test_unknown_scenario(self):
        with self.assertRaises(ValueError): run("unknown")

if __name__ == "__main__": unittest.main()
