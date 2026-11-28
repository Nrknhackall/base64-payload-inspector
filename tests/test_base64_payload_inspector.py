import unittest
from base64_payload_inspector import inspect

class Base64Tests(unittest.TestCase):
    def test_utf8_data(self):
        self.assertEqual(inspect("aGVsbG8=")["decodedBytes"], 5)
        self.assertTrue(inspect("aGVsbG8=")["utf8Valid"])
    def test_padding(self):
        self.assertEqual(inspect("YQ==")["paddingCharacters"], 2)
    def test_non_utf8_bytes(self):
        self.assertFalse(inspect("/w==")["utf8Valid"])
    def test_invalid_character(self):
        with self.assertRaises(ValueError): inspect("abc!")
    def test_bad_padding(self):
        with self.assertRaises(ValueError): inspect("a===")

if __name__ == "__main__": unittest.main()
