# Restaurant Review Analysis System

This is a restaurant review analysis system built with Python, Tkinter, and a Naive Bayes model for sentiment analysis. It allows users to register, log in, and submit reviews for food items. Owners can manage the food menu, view review statistics, and visualize the data through an analytics dashboard.

## Features

*   **User Registration and Login:** Users can register as either a 'customer' or 'owner'. The application uses password hashing for secure authentication.
*   **Customer Review Submission:** Customers can submit text reviews for various food items.
*   **Sentiment Analysis:** The application uses a machine learning model to classify reviews as positive or negative.
*   **Owner's Dashboard:** Restaurant owners have access to a dashboard where they can:
    *   View a table of all food items with their review statistics.
    *   **Search** for specific food items.
    *   **Manage the food menu:** Add, edit, and delete food items.
    *   **View a visual analytics dashboard:** A bar chart that displays the number of positive and negative reviews for each food item.
*   **Logging:** The application logs important events and errors to `app.log`.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd restaurant-review-analysis
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## How to Run

1.  **Run the application:**
    ```bash
    python main.py
    ```
2.  **Default Admin User:** A default 'owner' user is created with the username `admin` and password `password`. You can use these credentials to log in as an owner for the first time.

## Dataset

This project uses the "Restaurant Reviews" dataset. A sample of this dataset is included in the repository as `Restaurant_Reviews.tsv`. For best results, you should use the full dataset, which can be found on platforms like Kaggle.

## Project Structure

*   `main.py`: The main entry point of the application.
*   `gui.py`: Contains all the Tkinter GUI components.
*   `database.py`: Handles all the SQLite database interactions.
*   `model.py`: Contains the sentiment analysis model logic.
*   `logger.py`: Configures the application logger.
*   `test_database.py`: Unit tests for the database module.
*   `legacy_main.py`: The original, unstructured code.
*   `requirements.txt`: A list of all the Python dependencies.
*   `config.ini`: Not used for credentials anymore, but kept for other potential configurations.
*   `Restaurant_Reviews.tsv`: The dataset file.
*   `app.log`: The application log file.
