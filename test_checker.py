import unittest

from checker import check_password, load_banned

BANNED = load_banned()


class CheckerTests(unittest.TestCase):
    def rating(self, password):
        return check_password(password, BANNED)[1]

    def test_banned_and_disguised(self):
        for password in ("password", "PASSWORD", "P@$$w0rd", "Dragon2024!", "123456", "toor"):
            self.assertEqual(self.rating(password), "BANNED", password)

    def test_weak(self):
        self.assertEqual(self.rating("zq7"), "WEAK")
        self.assertEqual(self.rating("Zq7!"), "WEAK")

    def test_medium(self):
        self.assertEqual(self.rating("mangotree42"), "MEDIUM")

    def test_strong(self):
        self.assertEqual(self.rating("Tiger-Lamp-River-92"), "STRONG")


if __name__ == "__main__":
    unittest.main()
