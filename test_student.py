"""
test_student.py

This module contains unit tests for the Student class.
"""

import unittest
from student import Student


class TestStudent(unittest.TestCase):
    """
    Unit tests for the Student class.
    """

    def test_object_created_required_attributes(self):
        """
        Test object creation with required arguments and default GPA value.
        """
        student = Student("Fernando", "Lopez", "Networking")
        self.assertEqual(student.first_name, "Fernando")
        self.assertEqual(student.last_name, "Lopez")
        self.assertEqual(student.major, "Networking")
        self.assertEqual(student.gpa, 0.0)

    def test_object_created_all_attributes(self):
        """
        Test object creation with all arguments passed in.
        """
        student = Student("Fernando", "Lopez", "Networking", 3.5)
        self.assertEqual(student.first_name, "Fernando")
        self.assertEqual(student.last_name, "Lopez")
        self.assertEqual(student.major, "Networking")
        self.assertEqual(student.gpa, 3.5)

    def test_display(self):
        """
        Test the display string.
        """
        student = Student("Fernando", "Lopez", "Networking", 3.5)
        expected = "Fernando Lopez, Major: Networking, GPA: 3.50"
        self.assertEqual(student.display(), expected)

    def test_object_not_created_error_first_name(self):
        """
        Test exception when first_name contains invalid characters.
        """
        with self.assertRaises(ValueError):
            Student("Fernand0", "Lopez", "Networking", 3.0)

    def test_object_not_created_error_last_name(self):
        """
        Test exception when last_name contains invalid characters.
        """
        with self.assertRaises(ValueError):
            Student("Fernando", "L0pez", "Networking", 3.0)

    def test_object_not_created_error_major(self):
        """
        Test exception when major contains invalid characters.
        """
        with self.assertRaises(ValueError):
            Student("Fernando", "Lopez", "Netw0rking", 3.0)

    def test_object_not_created_error_gpa_not_number(self):
        """
        Test exception when GPA is not a number.
        """
        with self.assertRaises(TypeError):
            Student("Fernando", "Lopez", "Networking", "high")

    def test_object_not_created_error_gpa_not_in_range_low(self):
        """
        Test exception when GPA is below valid range.
        """
        with self.assertRaises(ValueError):
            Student("Fernando", "Lopez", "Networking", -1.0)

    def test_object_not_created_error_gpa_not_in_range_high(self):
        """
        Test exception when GPA is above valid range.
        """
        with self.assertRaises(ValueError):
            Student("Fernando", "Lopez", "Networking", 4.5)


def main():
    """
    Main function to run unit tests.
    """
    unittest.main()


if __name__ == "__main__":
    main()