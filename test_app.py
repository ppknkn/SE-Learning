import sys
import unittest

from app import status


class StatusTest(unittest.TestCase):
    def test_python_version(self):
        expected = ".".join(map(str, sys.version_info[:3]))
        self.assertEqual(status()["python_version"], expected)