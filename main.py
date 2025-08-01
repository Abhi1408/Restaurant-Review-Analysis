import tkinter as tk
import configparser
import nltk
from logger import logger
from gui import MainApplication
from database import init_db, get_user, create_user
from model import SentimentModel

class App:
    def __init__(self, root):
        logger.info("Starting application...")
        self.root = root
        self.root.title("Restaurant Review Analysis System")

        # Load configuration
        logger.info("Loading configuration...")
        self.config = configparser.ConfigParser()
        self.config.read('config.ini')

        self.foods = ["Idly", "Dosa", "Vada", "Roti", "Meals", "Veg Biryani",
                      "Egg Biryani", "Chicken Biryani", "Mutton Biryani",
                      "Ice Cream", "Noodles", "Manchurian", "Orange juice",
                      "Apple Juice", "Pineapple juice", "Banana juice", "Appam"]

        # Initialize database
        logger.info("Initializing database...")
        init_db(self.foods)
        # Create a default admin user if one doesn't exist
        if not get_user('admin'):
            create_user('admin', 'password', 'owner')

        # Download NLTK stopwords if not already present
        try:
            nltk.data.find('corpora/stopwords')
        except nltk.downloader.DownloadError:
            logger.info("Downloading NLTK stopwords...")
            nltk.download('stopwords')

        # Initialize and train the sentiment model
        logger.info("Initializing and training sentiment model...")
        self.model = SentimentModel()
        self.model.train()

        # Setup the GUI
        logger.info("Setting up GUI...")
        self.main_app = MainApplication(self.root, self)
        self.main_app.pack(side="top", fill="both", expand=True)

        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    def on_closing(self):
        logger.info("Application shutting down.")
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
