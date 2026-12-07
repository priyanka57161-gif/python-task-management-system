
import unittest
import os
import sqlite3
import tempfile

import task_manager


class TestTaskManagementSystem(unittest.TestCase):

    def setUp(self):
        # Create a separate temporary database for each test.
        self.temp_db = tempfile.NamedTemporaryFile(delete=False)
        self.temp_db.close()

        self.original_db = task_manager.DB_NAME
        task_manager.DB_NAME = self.temp_db.name

        task_manager.create_table()

    def tearDown(self):
        task_manager.DB_NAME = self.original_db
        if os.path.exists(self.temp_db.name):
            os.remove(self.temp_db.name)

    def test_add_task(self):
        task_id = task_manager.add_task(
            "Complete Python Project",
            "Develop task management application"
        )

        self.assertGreater(task_id, 0)

    def test_view_tasks(self):
        task_manager.add_task("Learn Python", "Practice coding")

        tasks = task_manager.view_tasks()

        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0][1], "Learn Python")
        self.assertEqual(tasks[0][3], "Pending")

    def test_update_task(self):
        task_id = task_manager.add_task("Old Task")

        result = task_manager.update_task(
            task_id, "Updated Task", "Updated description"
        )

        self.assertTrue(result)

        tasks = task_manager.view_tasks()
        self.assertEqual(tasks[0][1], "Updated Task")

    def test_complete_task(self):
        task_id = task_manager.add_task("Testing Task")

        result = task_manager.complete_task(task_id)

        self.assertTrue(result)

        tasks = task_manager.view_tasks()
        self.assertEqual(tasks[0][3], "Completed")

    def test_delete_task(self):
        task_id = task_manager.add_task("Delete Me")

        result = task_manager.delete_task(task_id)

        self.assertTrue(result)
        self.assertEqual(len(task_manager.view_tasks()), 0)

    def test_empty_task_title(self):
        with self.assertRaises(ValueError):
            task_manager.add_task("   ")

    def test_update_nonexistent_task(self):
        result = task_manager.update_task(
            999, "Unknown Task", "Description"
        )

        self.assertFalse(result)

    def test_delete_nonexistent_task(self):
        result = task_manager.delete_task(999)

        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main(verbosity=2)
  
