import unittest
from unittest.mock import patch, MagicMock
from urllib.error import HTTPError
from watchdog import probe

class ProbeTests(unittest.TestCase):
    @patch("watchdog.urlopen")
    def test_success(self, opener):
        opener.return_value.__enter__.return_value.status = 200
        self.assertEqual(probe("http://localhost")["up"], 1)

    @patch("watchdog.urlopen", side_effect=TimeoutError)
    def test_timeout(self, opener):
        self.assertEqual(probe("http://localhost")["status"], 0)

    @patch("watchdog.urlopen")
    def test_http_failure(self, opener):
        opener.side_effect = HTTPError("http://localhost", 503, "Unavailable", {}, None)
        result = probe("http://localhost")
        self.assertEqual((result["up"], result["status"]), (0, 503))

if __name__ == "__main__":
    unittest.main()
