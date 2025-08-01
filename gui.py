import tkinter as tk
from tkinter import Toplevel, Label, Entry, Button, OptionMenu, StringVar, Checkbutton, IntVar, messagebox
from database import add_review, get_all_review_data, create_user, get_user, hash_password, add_food_item, update_food_item, delete_food_item, get_filtered_review_data
from logger import logger
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class MainApplication(tk.Frame):
    def __init__(self, parent, app_context):
        tk.Frame.__init__(self, parent)
        self.parent = parent
        self.app_context = app_context

        label = Label(self, text="RESTAURANT REVIEW ANALYSIS SYSTEM", bd=2, font=('Arial', 24, 'bold', 'underline'))
        login_button = Button(self, text="Login", font=('Arial', 20), padx=100, pady=20, command=self.login)
        register_button = Button(self, text="Register", font=('Arial', 20), padx=80, pady=20, command=self.register)

        label.pack(pady=20)
        login_button.pack(pady=20)
        register_button.pack(pady=20)

    def take_review(self):
        root2 = Toplevel(self.parent)
        root2.title("Give Review")

        def submit_review():
            review_text = review_entry.get()
            selected_food = selected_food_var.get()

            if not review_text:
                messagebox.showerror("Error", "Please enter a review.")
                return

            sentiment = self.app_context.model.predict(review_text)
            add_review(selected_food, sentiment)
            logger.info(f"Review submitted for {selected_food}.")

            messagebox.showinfo("Success", "Review submitted successfully!")
            root2.destroy()

        selected_food_var = StringVar()
        selected_food_var.set(self.app_context.foods[0])

        food_label = Label(root2, text="Select the food item:")
        food_menu = OptionMenu(root2, selected_food_var, *self.app_context.foods)
        review_label = Label(root2, text="Enter your review:")
        review_entry = Entry(root2, width=50)
        submit_button = Button(root2, text="Submit Review", command=submit_review)

        food_label.grid(row=0, column=0, padx=10, pady=10)
        food_menu.grid(row=0, column=1, padx=10, pady=10)
        review_label.grid(row=1, column=0, padx=10, pady=10)
        review_entry.grid(row=1, column=1, padx=10, pady=10)
        submit_button.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

    def login(self):
        root3 = Toplevel(self.parent)
        root3.title("User Login")

        def do_login():
            username = username_entry.get()
            password = password_entry.get()

            user = get_user(username)

            if user and hash_password(password) == user[1]:
                logger.info(f"User '{username}' logged in successfully as '{user[2]}'.")
                if user[2] == 'owner':
                    self.access_data()
                else:
                    self.take_review()
                root3.destroy()
            else:
                logger.warning(f"Failed login attempt for username '{username}'.")
                messagebox.showerror("Error", "Invalid username or password.")
                username_entry.delete(0, tk.END)
                password_entry.delete(0, tk.END)

        username_label = Label(root3, text="Username:")
        password_label = Label(root3, text="Password:")
        username_entry = Entry(root3, width=30)
        password_entry = Entry(root3, width=30, show="*")
        login_button = Button(root3, text="Login", command=do_login)

        username_label.grid(row=0, column=0, padx=10, pady=10)
        password_label.grid(row=1, column=0, padx=10, pady=10)
        username_entry.grid(row=0, column=1, padx=10, pady=10)
        password_entry.grid(row=1, column=1, padx=10, pady=10)
        login_button.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

    def access_data(self):
        logger.info("Accessed data view.")
        root5 = Toplevel(self.parent)
        root5.title("Restaurant Database")
        data_label = Label(root5, text="Restaurant Data Management", font=('Arial', 18, 'bold', 'underline'))
        data_label.pack(pady=20)

        filter_frame = tk.Frame(root5)
        filter_frame.pack(pady=10)

        search_label = Label(filter_frame, text="Search:")
        search_entry = Entry(filter_frame, width=30)
        search_button = Button(filter_frame, text="Search", command=lambda: self.update_data_display(display_area, search_entry.get()))

        search_label.pack(side=tk.LEFT, padx=5)
        search_entry.pack(side=tk.LEFT, padx=5)
        search_button.pack(side=tk.LEFT, padx=5)

        display_area = tk.Text(root5, height=20, width=80)
        display_area.pack(pady=10)

        self.update_data_display(display_area)

        analytics_button = Button(root5, text="View Analytics", command=self.view_analytics)
        analytics_button.pack(pady=10)

        add_button = Button(root5, text="Add Food Item", command=self.add_food_item_window)
        add_button.pack(pady=5)
        edit_button = Button(root5, text="Edit Food Item", command=self.edit_food_item_window)
        edit_button.pack(pady=5)
        delete_button = Button(root5, text="Delete Food Item", command=self.delete_food_item_window)
        delete_button.pack(pady=5)

    def update_data_display(self, display_area, search_term=""):
        logger.info(f"Updating data display with search term: '{search_term}'.")
        display_area.config(state=tk.NORMAL)
        display_area.delete('1.0', tk.END)

        review_data = get_filtered_review_data(search_term)

        header = f"{'Food Item':<20}{'Total Reviews':<15}{'Positive':<15}{'Negative':<15}\n"
        display_area.insert(tk.END, header)
        display_area.insert(tk.END, "="*70 + "\n")

        for row in review_data:
            name, total, pos, neg = row
            line = f"{name:<20}{total:<15}{pos:<15}{neg:<15}\n"
            display_area.insert(tk.END, line)

        display_area.config(state=tk.DISABLED)

    def register(self):
        root4 = Toplevel(self.parent)
        root4.title("Register New User")

        def do_register():
            username = username_entry.get()
            password = password_entry.get()
            role = role_var.get()

            if not username or not password:
                messagebox.showerror("Error", "Username and password cannot be empty.")
                return

            if create_user(username, password, role):
                logger.info(f"User '{username}' registered successfully as '{role}'.")
                messagebox.showinfo("Success", "User registered successfully!")
                root4.destroy()
            else:
                logger.warning(f"Failed registration attempt for username '{username}'.")
                messagebox.showerror("Error", "Username already exists.")

        username_label = Label(root4, text="Username:")
        password_label = Label(root4, text="Password:")
        role_label = Label(root4, text="Role:")
        username_entry = Entry(root4, width=30)
        password_entry = Entry(root4, width=30, show="*")

        role_var = StringVar()
        role_var.set("customer")
        role_menu = OptionMenu(root4, role_var, "customer", "owner")

        register_button = Button(root4, text="Register", command=do_register)

        username_label.grid(row=0, column=0, padx=10, pady=10)
        password_label.grid(row=1, column=0, padx=10, pady=10)
        role_label.grid(row=2, column=0, padx=10, pady=10)
        username_entry.grid(row=0, column=1, padx=10, pady=10)
        password_entry.grid(row=1, column=1, padx=10, pady=10)
        role_menu.grid(row=2, column=1, padx=10, pady=10)
        register_button.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

    def view_analytics(self):
        logger.info("Accessed analytics view.")
        root6 = Toplevel(self.parent)
        root6.title("Review Analytics")

        review_data = get_all_review_data()

        food_items = [row[0] for row in review_data]
        positive_reviews = [row[2] for row in review_data]
        negative_reviews = [row[3] for row in review_data]

        fig, ax = plt.subplots(figsize=(10, 6))

        bar_width = 0.35
        index = range(len(food_items))

        bar1 = ax.bar(index, positive_reviews, bar_width, label='Positive')
        bar2 = ax.bar([i + bar_width for i in index], negative_reviews, bar_width, label='Negative')

        ax.set_xlabel('Food Items')
        ax.set_ylabel('Number of Reviews')
        ax.set_title('Review Counts by Food Item')
        ax.set_xticks([i + bar_width / 2 for i in index])
        ax.set_xticklabels(food_items, rotation=45, ha="right")
        ax.legend()

        canvas = FigureCanvasTkAgg(fig, master=root6)
        canvas.draw()
        canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=1)

    def add_food_item_window(self):
        root7 = Toplevel(self.parent)
        root7.title("Add Food Item")

        def do_add():
            name = name_entry.get()
            if not name:
                messagebox.showerror("Error", "Food name cannot be empty.")
                return

            if add_food_item(name):
                logger.info(f"Added new food item: '{name}'.")
                messagebox.showinfo("Success", "Food item added successfully.")
                self.app_context.foods.append(name) # Update the list in the app context
                root7.destroy()
            else:
                logger.warning(f"Failed to add food item: '{name}' (already exists).")
                messagebox.showerror("Error", "Food item already exists.")

        name_label = Label(root7, text="Food Name:")
        name_entry = Entry(root7, width=30)
        add_button = Button(root7, text="Add", command=do_add)

        name_label.grid(row=0, column=0, padx=10, pady=10)
        name_entry.grid(row=0, column=1, padx=10, pady=10)
        add_button.grid(row=1, column=0, columnspan=2, padx=10, pady=10)

    def edit_food_item_window(self):
        root8 = Toplevel(self.parent)
        root8.title("Edit Food Item")

        def do_edit():
            old_name = old_name_var.get()
            new_name = new_name_entry.get()

            if not new_name:
                messagebox.showerror("Error", "New food name cannot be empty.")
                return

            update_food_item(old_name, new_name)
            logger.info(f"Edited food item: '{old_name}' to '{new_name}'.")

            # Update the list in the app context
            self.app_context.foods = [new_name if item == old_name else item for item in self.app_context.foods]

            messagebox.showinfo("Success", "Food item updated successfully.")
            root8.destroy()

        old_name_label = Label(root8, text="Select Food Item:")
        old_name_var = StringVar()
        old_name_var.set(self.app_context.foods[0])
        old_name_menu = OptionMenu(root8, old_name_var, *self.app_context.foods)

        new_name_label = Label(root8, text="New Food Name:")
        new_name_entry = Entry(root8, width=30)

        edit_button = Button(root8, text="Update", command=do_edit)

        old_name_label.grid(row=0, column=0, padx=10, pady=10)
        old_name_menu.grid(row=0, column=1, padx=10, pady=10)
        new_name_label.grid(row=1, column=0, padx=10, pady=10)
        new_name_entry.grid(row=1, column=1, padx=10, pady=10)
        edit_button.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

    def delete_food_item_window(self):
        root9 = Toplevel(self.parent)
        root9.title("Delete Food Item")

        def do_delete():
            name = name_var.get()

            if messagebox.askyesno("Confirm", f"Are you sure you want to delete {name}?"):
                delete_food_item(name)
                logger.info(f"Deleted food item: '{name}'.")
                self.app_context.foods.remove(name) # Update the list in the app context
                messagebox.showinfo("Success", "Food item deleted successfully.")
                root9.destroy()

        name_label = Label(root9, text="Select Food Item:")
        name_var = StringVar()
        name_var.set(self.app_context.foods[0])
        name_menu = OptionMenu(root9, name_var, *self.app_context.foods)

        delete_button = Button(root9, text="Delete", command=do_delete)

        name_label.grid(row=0, column=0, padx=10, pady=10)
        name_menu.grid(row=0, column=1, padx=10, pady=10)
        delete_button.grid(row=1, column=0, columnspan=2, padx=10, pady=10)
