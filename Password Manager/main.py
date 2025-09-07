from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QLabel, QLineEdit, QPushButton, QMessageBox, QWidget, QGridLayout
)
from PyQt5.QtGui import QPixmap
import sys
import pyperclip
import json
from random import choice, randint, shuffle
from random import choice, randint, shuffle
import pyperclip
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

class PasswordManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Password Manager")
        self.setFixedSize(500, 350)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QGridLayout()
        central_widget.setLayout(layout)

        # Logo
        self.logo_label = QLabel()
        pixmap = QPixmap("logo.png")
        self.logo_label.setPixmap(pixmap.scaled(200, 200))
        layout.addWidget(self.logo_label, 0, 1, 1, 2)

        # Website
        self.website_label = QLabel("Website:")
        layout.addWidget(self.website_label, 1, 0)
        self.website_entry = QLineEdit()
        layout.addWidget(self.website_entry, 1, 1)

        self.search_button = QPushButton("Search")
        self.search_button.clicked.connect(self.find_password)
        layout.addWidget(self.search_button, 1, 2)

        # Email/Username
        self.email_label = QLabel("Email/Username:")
        layout.addWidget(self.email_label, 2, 0)
        self.email_entry = QLineEdit()
        self.email_entry.setText("kedarnathpaul700@gmail.com")
        layout.addWidget(self.email_entry, 2, 1, 1, 2)

        # Password
        self.password_label = QLabel("Password:")
        layout.addWidget(self.password_label, 3, 0)
        self.password_entry = QLineEdit()
        layout.addWidget(self.password_entry, 3, 1)

        self.generate_password_button = QPushButton("Generate Password")
        self.generate_password_button.clicked.connect(self.generate_password)
        layout.addWidget(self.generate_password_button, 3, 2)

        # Add
        self.add_button = QPushButton("Add")
        self.add_button.clicked.connect(self.save)
        layout.addWidget(self.add_button, 4, 1, 1, 2)

    def generate_password(self):
        letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
                   'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
        numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
        symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

        password_letters = [choice(letters) for _ in range(randint(8, 10))]
        password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
        password_numbers = [choice(numbers) for _ in range(randint(2, 4))]

        password_list = password_letters + password_symbols + password_numbers
        shuffle(password_list)

        password = "".join(password_list)
        self.password_entry.setText(password)
        pyperclip.copy(password)

    def save(self):
        website = self.website_entry.text()
        email = self.email_entry.text()
        password = self.password_entry.text()
        new_data = {
            website: {
                "email": email,
                "password": password,
            }
        }

        if len(website) == 0 or len(password) == 0:
            QMessageBox.information(self, "Oops", "Please make sure you haven't left any fields empty.")
        else:
            try:
                with open("data.json", "r") as data_file:
                    data = json.load(data_file)
            except FileNotFoundError:
                with open("data.json", "w") as data_file:
                    json.dump(new_data, data_file, indent=4)
            else:
                data.update(new_data)
                with open("data.json", "w") as data_file:
                    json.dump(data, data_file, indent=4)
            self.website_entry.clear()
            self.password_entry.clear()

    def find_password(self):
        website = self.website_entry.text()
        try:
            with open("data.json") as data_file:
                data = json.load(data_file)
        except FileNotFoundError:
            QMessageBox.information(self, "Error", "No Data File Found.")
        else:
            if website in data:
                email = data[website]["email"]
                password = data[website]["password"]
                QMessageBox.information(self, website, f"Email: {email}\nPassword: {password}")
            else:
                QMessageBox.information(self, "Error", f"No details for {website} exists.")


# ---------------------------- PyQt5 App Entry ------------------------------- #

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PasswordManager()
    window.show()
    sys.exit(app.exec_())