import unittest
from Password_Strength_Checker import password_strength_checker
from Calculate_Entropy import calculate_entropy


class TestPasswordStrengthChecker(unittest.TestCase):
    """
    Unit tests for the Password Strength Checker.
    """

    def test_very_weak_password(self):
        #Test common passwords (Very Weak category).
        strength, suggestions = password_strength_checker("123456")
        self.assertEqual(strength, "Very Weak")
        self.assertIn("Avoid using common passwords.", suggestions)

        strength, suggestions = password_strength_checker("password")
        self.assertEqual(strength, "Very Weak")
        self.assertIn("Avoid using common passwords.", suggestions)

    def test_weak_password(self):
        #Test a short password with no special characters.
        strength, suggestions = password_strength_checker("abc123")
        self.assertEqual(strength, "Weak")  # Common password

        strength, suggestions = password_strength_checker("abcdef")
        self.assertEqual(strength, "Weak")  # No numbers or special chars
        self.assertIn("Add numbers.", suggestions)
        self.assertIn("Add upper case letters.", suggestions)

    def test_good_password(self):
        #Test a password with mixed characters but short length.
        strength, suggestions = password_strength_checker("Abc12345")
        self.assertEqual(strength, "Good")
        self.assertIn( "Add special characters (!@#$%^&*()_+).", suggestions)

    def test_strong_password(self):
        #Test a strong password with good length and character variety.
        strength, suggestions = password_strength_checker("Abc123!@#")
        self.assertEqual(strength, "Strong")

    def test_very_strong_password(self):
        #Test a very strong password with high entropy.
        strength, suggestions = password_strength_checker("A1b2C3d4E5F6!@#%^&*")
        self.assertEqual(strength, "Very Strong")

    def test_calculate_entropy(self):
        #Test entropy calculation for different password complexities.
        self.assertGreater(calculate_entropy("password"), 0) #entropy of "password" should be greater than 0
        self.assertGreater(calculate_entropy("P@ssw0rd123"), 40) #entropy of "P@ssword123" should be greater than 40
        self.assertGreater(calculate_entropy("A1b2C3d4E5F6!@#%^&*"), 60) ##entropy of "A1b2C3d4E5F6!@#%^&*" should be greater than 60


if __name__ == "__main__":
    unittest.main()