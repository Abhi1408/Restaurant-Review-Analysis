import unittest
import sqlite3
import os
from database import init_db, create_user, get_user, hash_password, add_food_item, get_all_review_data, delete_food_item, update_food_item, add_review

class TestDatabase(unittest.TestCase):

    def setUp(self):
        self.db_name = 'test_reviews.db'
        # Ensure the test database is clean before each test
        if os.path.exists(self.db_name):
            os.remove(self.db_name)

        # Initialize the database with some food items
        init_db(['Pizza', 'Burger', 'Salad'], db_name=self.db_name)

    def tearDown(self):
        if os.path.exists(self.db_name):
            os.remove(self.db_name)

    def test_create_user(self):
        self.assertTrue(create_user('testuser', 'password123', 'customer', db_name=self.db_name))
        user = get_user('testuser', db_name=self.db_name)
        self.assertIsNotNone(user)
        self.assertEqual(user[0], 'testuser')
        self.assertEqual(user[1], hash_password('password123'))
        self.assertEqual(user[2], 'customer')

    def test_create_duplicate_user(self):
        create_user('testuser', 'password123', 'customer', db_name=self.db_name)
        self.assertFalse(create_user('testuser', 'password456', 'owner', db_name=self.db_name))

    def test_add_food_item(self):
        self.assertTrue(add_food_item('Fries', db_name=self.db_name))
        data = get_all_review_data(db_name=self.db_name)
        self.assertIn('Fries', [row[0] for row in data])

    def test_delete_food_item(self):
        delete_food_item('Burger', db_name=self.db_name)
        data = get_all_review_data(db_name=self.db_name)
        self.assertNotIn('Burger', [row[0] for row in data])

    def test_update_food_item(self):
        update_food_item('Pizza', 'Super Pizza', db_name=self.db_name)
        data = get_all_review_data(db_name=self.db_name)
        self.assertNotIn('Pizza', [row[0] for row in data])
        self.assertIn('Super Pizza', [row[0] for row in data])

    def test_add_review(self):
        add_review('Salad', 1, db_name=self.db_name)
        add_review('Salad', 0, db_name=self.db_name)
        add_review('Salad', 1, db_name=self.db_name)

        conn = sqlite3.connect(self.db_name)
        c = conn.cursor()
        c.execute("SELECT total_reviews, positive_reviews, negative_reviews FROM food_items WHERE name = 'Salad'")
        data = c.fetchone()
        conn.close()

        self.assertEqual(data[0], 3) # total_reviews
        self.assertEqual(data[1], 2) # positive_reviews
        self.assertEqual(data[2], 1) # negative_reviews

if __name__ == '__main__':
    unittest.main()
