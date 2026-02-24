import unittest
from app.models import User, MoodHistory

class TestUserModel(unittest.TestCase):
    def setUp(self):
        self.user = User(name="Test User", age=30, designation="Tester", past_diagnosis="None")

    def test_user_creation(self):
        self.assertEqual(self.user.name, "Test User")
        self.assertEqual(self.user.age, 30)
        self.assertEqual(self.user.designation, "Tester")
        self.assertEqual(self.user.past_diagnosis, "None")

class TestMoodHistoryModel(unittest.TestCase):
    def setUp(self):
        self.mood_history = MoodHistory(user_id=1, mood="Happy", timestamp="2023-10-01 10:00:00")

    def test_mood_history_creation(self):
        self.assertEqual(self.mood_history.user_id, 1)
        self.assertEqual(self.mood_history.mood, "Happy")
        self.assertEqual(self.mood_history.timestamp, "2023-10-01 10:00:00")

if __name__ == '__main__':
    unittest.main()