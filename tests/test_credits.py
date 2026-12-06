import unittest
from credits.calculator import CourseGrade, compute_gpa


class TestCredits(unittest.TestCase):
    def test_weighted_gpa(self):
        out = compute_gpa([
            CourseGrade("CS101", 3, 4.0),
            CourseGrade("MATH201", 4, 3.0),
        ])
        self.assertEqual(out["total_credits"], 7)
        self.assertEqual(out["gpa"], 3.43)


if __name__ == "__main__":
    unittest.main()
