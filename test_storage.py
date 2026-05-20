import json
import os
import tempfile
import unittest
from unittest.mock import patch

import storage


class TestLoadTasks(unittest.TestCase):
    def test_returns_empty_list_when_file_missing(self):
        with patch("storage.TASKS_FILE", "/nonexistent/path/tasks.json"):
            self.assertEqual(storage.load_tasks(), [])

    def test_loads_tasks_from_file(self):
        tasks = [{"id": "550e8400-e29b-41d4-a716-446655440000", "task": "Buy milk", "done": False}]
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump(tasks, f)
            tmp_path = f.name
        try:
            with patch("storage.TASKS_FILE", tmp_path):
                self.assertEqual(storage.load_tasks(), tasks)
        finally:
            os.unlink(tmp_path)

    def test_loads_multiple_tasks(self):
        tasks = [
            {"id": "550e8400-e29b-41d4-a716-446655440000", "task": "Buy milk", "done": False},
            {"id": "6ba7b810-9dad-11d1-80b4-00c04fd430c8", "task": "Walk dog", "done": True},
        ]
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump(tasks, f)
            tmp_path = f.name
        try:
            with patch("storage.TASKS_FILE", tmp_path):
                self.assertEqual(storage.load_tasks(), tasks)
        finally:
            os.unlink(tmp_path)


class TestSaveTasks(unittest.TestCase):
    def test_saves_tasks_to_file(self):
        tasks = [{"id": "550e8400-e29b-41d4-a716-446655440000", "task": "Buy milk", "done": False}]
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
            tmp_path = f.name
        try:
            with patch("storage.TASKS_FILE", tmp_path):
                storage.save_tasks(tasks)
            with open(tmp_path, "r") as f:
                self.assertEqual(json.load(f), tasks)
        finally:
            os.unlink(tmp_path)

    def test_saves_empty_list(self):
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
            tmp_path = f.name
        try:
            with patch("storage.TASKS_FILE", tmp_path):
                storage.save_tasks([])
            with open(tmp_path, "r") as f:
                self.assertEqual(json.load(f), [])
        finally:
            os.unlink(tmp_path)

    def test_save_then_load_roundtrip(self):
        tasks = [{"id": "550e8400-e29b-41d4-a716-446655440000", "task": "Buy milk", "done": False}]
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
            tmp_path = f.name
        try:
            with patch("storage.TASKS_FILE", tmp_path):
                storage.save_tasks(tasks)
                self.assertEqual(storage.load_tasks(), tasks)
        finally:
            os.unlink(tmp_path)


if __name__ == "__main__":
    unittest.main()
