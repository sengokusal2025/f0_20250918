import os
import unittest
from lib import (
    generate_random_numbers,
    save_data_to_csv,
    load_data_from_csv,
    write_func_representation,
    print_data
)

class TestLib(unittest.TestCase):

    def setUp(self):
        """Set up test environment."""
        self.test_data = [10, 20, 30, 40, 50]
        self.test_csv_path = 'test_data.csv'
        self.test_func_txt_path = 'test_func.txt'

    def tearDown(self):
        """Clean up after tests."""
        if os.path.exists(self.test_csv_path):
            os.remove(self.test_csv_path)
        if os.path.exists(self.test_func_txt_path):
            os.remove(self.test_func_txt_path)

    def test_generate_random_numbers(self):
        """Test random number generation."""
        self.assertEqual(len(generate_random_numbers()), 5)
        self.assertEqual(len(generate_random_numbers(10)), 10)

    def test_save_and_load_csv(self):
        """Test saving to and loading from CSV."""
        save_data_to_csv(self.test_data, self.test_csv_path)
        loaded_data = load_data_from_csv(self.test_csv_path)
        self.assertEqual(self.test_data, loaded_data)

    def test_write_func_representation(self):
        """Test writing the function representation."""
        write_func_representation(self.test_func_txt_path)
        with open(self.test_func_txt_path, 'r') as f:
            content = f.read()
        self.assertEqual(content, 'y=f0()')

    def test_print_data(self):
        """Test printing data (visual check)."""
        print("\n--- Testing print_data ---")
        print("Expected output:")
        for item in self.test_data:
            print(item)
        print("Actual output:")
        print_data(self.test_data)
        print("--- End of print_data test ---\n")


if __name__ == '__main__':
    unittest.main()
