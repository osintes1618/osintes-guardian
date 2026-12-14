import tempfile
import unittest
from pathlib import Path
from evidence_verify import digest, verify


class EvidenceTests(unittest.TestCase):
    def test_integrity(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'sample'
            p.write_bytes(b'abc')
            expected = 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
            self.assertEqual(digest(p), expected)
            self.assertTrue(verify(p, expected.upper())['match'])
            p.write_bytes(b'abd')
            self.assertFalse(verify(p, expected)['match'])
            with self.assertRaises(ValueError):
                verify(p, 'invalid')
            with self.assertRaises(FileNotFoundError):
                digest(Path(d) / 'missing')
