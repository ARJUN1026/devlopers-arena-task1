import unittest
from modules.file_organizer import FileOrganizer


class TestCoreFunctions(unittest.TestCase):
    def test_file_categories(self):
        org = FileOrganizer()
        self.assertEqual(org.category_for('.jpg'), 'Images')
        self.assertEqual(org.category_for('.pdf'), 'Documents')
        self.assertEqual(org.category_for('.py'), 'Code')
        self.assertEqual(org.category_for('.unknown'), 'Others')

    def test_temperature_formula(self):
        c = 100
        f = (c * 9/5) + 32
        self.assertEqual(f, 212)


if __name__ == '__main__':
    unittest.main()
