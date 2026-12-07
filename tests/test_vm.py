"""Unit tests for VM assembler and interpreter."""
import unittest
from src.interpreter import bit_reverse


class TestVM(unittest.TestCase):
    """Test cases for the Virtual Machine."""

    def test_bit_reverse(self):
        """Test bit reverse operation for various numbers."""
        # 1 = 00000001 -> 10000000 = 128
        self.assertEqual(bit_reverse(1), 128)
        # 128 = 10000000 -> 00000001 = 1
        self.assertEqual(bit_reverse(128), 1)
        # 70 = 01000110 -> 01100010 = 98
        self.assertEqual(bit_reverse(70), 98)


if __name__ == "__main__":
    unittest.main()