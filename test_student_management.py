import unittest

from student_management import (
    calculate_percentage,
    calculate_grade,
    calculate_status,
    normalize_student,
)


class StudentManagementTests(unittest.TestCase):
    def test_percentage(self):
        self.assertEqual(calculate_percentage([80, 90, 70]), 80)

    def test_grade_a_plus(self):
        self.assertEqual(calculate_grade(95), "A+")

    def test_fail_grade(self):
        self.assertEqual(calculate_grade(30), "Fail")

    def test_pass_status(self):
        self.assertEqual(calculate_status(50), "Pass")

    def test_fail_status(self):
        self.assertEqual(calculate_status(49.9), "Fail")

    def test_normalize_older_record(self):
        student = normalize_student({
            "name": "Practice Student",
            "english": 80,
            "maths": 90,
            "science": 70,
        })
        self.assertEqual(student["percentage"], 80)
        self.assertEqual(student["grade"], "A")
        self.assertEqual(student["status"], "Pass")


if __name__ == "__main__":
    unittest.main()
