import sqlite3
from logger import logger
import hashlib

DB_NAME = 'restaurant_reviews.db'

def init_db(foods, db_name=DB_NAME):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS food_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            total_reviews INTEGER NOT NULL,
            positive_reviews INTEGER NOT NULL,
            negative_reviews INTEGER NOT NULL
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')
    for food in foods:
        c.execute("INSERT OR IGNORE INTO food_items (name, total_reviews, positive_reviews, negative_reviews) VALUES (?, 0, 0, 0)", (food,))


    conn.commit()
    conn.close()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def create_user(username, password, role, db_name=DB_NAME):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    password_hash = hash_password(password)
    try:
        c.execute("INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)", (username, password_hash, role))
        logger.info(f"Created user '{username}' with role '{role}'.")
    except sqlite3.IntegrityError:
        logger.warning(f"Attempted to create user '{username}', but username already exists.")
        return False
    finally:
        conn.commit()
        conn.close()
    return True

def get_user(username, db_name=DB_NAME):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute("SELECT username, password_hash, role FROM users WHERE username = ?", (username,))
    user = c.fetchone()
    conn.close()
    if user:
        logger.info(f"Retrieved user data for '{username}'.")
    else:
        logger.info(f"No user data found for '{username}'.")
    return user

def add_review(food_item, sentiment, db_name=DB_NAME):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()

    c.execute("SELECT total_reviews, positive_reviews, negative_reviews FROM food_items WHERE name = ?", (food_item,))
    result = c.fetchone()

    if result:
        total_reviews, positive_reviews, negative_reviews = result
        total_reviews += 1
        if sentiment == 1:
            positive_reviews += 1
        else:
            negative_reviews += 1

        c.execute("""
            UPDATE food_items
            SET total_reviews = ?, positive_reviews = ?, negative_reviews = ?
            WHERE name = ?
        """, (total_reviews, positive_reviews, negative_reviews, food_item))
        logger.info(f"Added review for '{food_item}' with sentiment {'positive' if sentiment == 1 else 'negative'}.")

    conn.commit()
    conn.close()

def get_all_review_data(db_name=DB_NAME):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute("SELECT name, total_reviews, positive_reviews, negative_reviews FROM food_items")
    data = c.fetchall()
    conn.close()
    logger.info("Retrieved all review data.")
    return data

def add_food_item(name, db_name=DB_NAME):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    try:
        c.execute("INSERT INTO food_items (name, total_reviews, positive_reviews, negative_reviews) VALUES (?, 0, 0, 0)", (name,))
        logger.info(f"Added food item '{name}'.")
    except sqlite3.IntegrityError:
        logger.warning(f"Attempted to add food item '{name}', but it already exists.")
        return False
    finally:
        conn.commit()
        conn.close()
    return True

def update_food_item(old_name, new_name, db_name=DB_NAME):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute("UPDATE food_items SET name = ? WHERE name = ?", (new_name, old_name))
    conn.commit()
    conn.close()
    logger.info(f"Updated food item '{old_name}' to '{new_name}'.")

def delete_food_item(name, db_name=DB_NAME):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute("DELETE FROM food_items WHERE name = ?", (name,))
    conn.commit()
    conn.close()
    logger.info(f"Deleted food item '{name}'.")

def get_filtered_review_data(search_term="", db_name=DB_NAME):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    query = "SELECT name, total_reviews, positive_reviews, negative_reviews FROM food_items"
    if search_term:
        query += " WHERE name LIKE ?"
        c.execute(query, ('%' + search_term + '%',))
    else:
        c.execute(query)
    data = c.fetchall()
    conn.close()
    logger.info(f"Retrieved filtered review data with search term: '{search_term}'.")
    return data
