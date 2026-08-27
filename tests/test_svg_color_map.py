import unittest
from svg_color_map import colors, replace_colors

class Tests(unittest.TestCase):
    def test_list_and_replace(self):
        text = '<path fill="#F00" stroke="#00ff00"/>'
        self.assertEqual(colors(text)["#f00"], 1)
        self.assertIn("#000", replace_colors(text, {"#f00": "#000"}))

if __name__ == "__main__":
    unittest.main()
