import unittest
from scripts.scan_public_secrets import scan_text

class SecretScannerTests(unittest.TestCase):
    def test_detects_provider_token(self):
        token = "sk-" + ("A" * 24)
        self.assertIn("provider_token", scan_text("EXAMPLE=" + token))

    def test_detects_private_key_header(self):
        header = "-----BEGIN " + "PRIVATE KEY-----"
        self.assertIn("private_key_header", scan_text(header))

    def test_detects_credential_assignment(self):
        value = "x" * 24
        self.assertIn("quoted_credential_assignment", scan_text('api_key="' + value + '"'))

    def test_allows_placeholder(self):
        self.assertEqual([], scan_text("api_key=REPLACE_WITH_SECRET"))

if __name__ == "__main__":
    unittest.main()
