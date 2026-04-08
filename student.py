"""
student.py

This module contains the Student class used to demonstrate
validation, encapsulation, and unit testing.
"""


class Student:
    """
    A class that represents a student.
    """

    def __init__(self, first_name, last_name, major, gpa=0.0):
        """
        Create a Student object and validate all input values.

        first_name: student's first name
        last_name: student's last name
        major: student's major
        gpa: student's GPA, defaults to 0.0
        """

        # Allowed characters for name and major validation
        valid_characters = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ -'")

        # Validate first_name using issuperset()
        if not first_name or not valid_characters.issuperset(first_name):
            raise ValueError("First name contains invalid characters.")

        # Validate last_name using issuperset()
        if not last_name or not valid_characters.issuperset(last_name):
            raise ValueError("Last name contains invalid characters.")

        # Validate major using issuperset()
        if not major or not valid_characters.issuperset(major):
            raise ValueError("Major contains invalid characters.")

        # Validate gpa type using isinstance()
        if not isinstance(gpa, (int, float)):
            raise TypeError("GPA must be a number.")

        # Validate gpa range
        if gpa < 0.0 or gpa > 4.0:
            raise ValueError("GPA must be between 0.0 and 4.0.")

        self.first_name = first_name
        self.last_name = last_name
        self.major = major
        self.gpa = float(gpa)

    def display(self):
        """
        Return a formatted string displaying the student's information.
        """
        return f"{self.first_name} {self.last_name}, Major: {self.major}, GPA: {self.gpa:.2f}"

    def __str__(self):
        """
        Return the student as a string.
        """
        return self.display()