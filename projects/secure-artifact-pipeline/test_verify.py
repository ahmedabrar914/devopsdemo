import hashlib
import tempfile
import unittest
from pathlib import Path
from verify import verify

class VerifyTests(unittest.TestCase):
    def test_integrity(self):
        with tempfile.TemporaryDirectory() as directory:
            artifact = Path(directory) / "artifact"
            artifact.write_bytes(b"release")
            expected = hashlib.sha256(b"release").hexdigest()
            self.assertTrue(verify(artifact, expected))
            artifact.write_bytes(b"tampered")
            self.assertFalse(verify(artifact, expected))

    def test_invalid_digest(self):
        with self.assertRaises(ValueError):
            verify("unused", "invalid")
