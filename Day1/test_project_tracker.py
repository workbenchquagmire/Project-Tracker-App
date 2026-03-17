"""
test_project_track.py
"""

import project_tracker
import unittest


class TestProjectClassExistence(unittest.TestCase):

    def test_project_class_exists_in_module(self):
        # Check if 'Project' is an attribute of the imported module
        self.assertTrue(hasattr(project_tracker, 'Project'), "Class 'Project' not found in project_tracker")


if __name__ == '__main__':
    unittest.main()
