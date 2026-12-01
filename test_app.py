import unittest
from app import app, nth_element


class TestProgressionApp(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_nth_element_valid(self):
        self.assertEqual(nth_element(1), 2)   # a_1 = 2
        self.assertEqual(nth_element(2), 5)   # a_2 = 2 + 3 = 5
        self.assertEqual(nth_element(4), 11)  # a_4 = 2 + 3*3 = 11

    def test_nth_element_boundary_zero(self):
        self.assertEqual(nth_element(0), -1)  # a_0 = 2 + 3*(-1) = -1

    def test_nth_element_negative_raises_error(self):
        with self.assertRaises(ValueError):
            nth_element(-1)
        with self.assertRaises(ValueError):
            nth_element(-15)

    def test_web_form(self):
        resp_ok = self.client.post("/", data={"n": "3"})
        self.assertEqual(resp_ok.status_code, 200)
        self.assertIn("8", resp_ok.get_data(as_text=True))

        resp_err = self.client.post("/", data={"n": "-2"})
        self.assertEqual(resp_err.status_code, 200)
        self.assertIn("Помилка", resp_err.get_data(as_text=True))

    def test_api_endpoint(self):
        resp_ok = self.client.get("/api/progression?n=5")
        self.assertEqual(resp_ok.status_code, 200)
        self.assertEqual(resp_ok.get_json(), {"n": 5, "value": 14})

        resp_err = self.client.get("/api/progression?n=-1")
        self.assertEqual(resp_err.status_code, 400)


if __name__ == "__main__":
    unittest.main()