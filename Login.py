import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QMessageBox
)

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login Page")
        self.setFixedSize(300, 200)
        
        self.setStyleSheet("""
            QWidget {
                background-color: #123456;
                font-family: Arial;
                font-size: 14px;
            }
            QLineEdit {
                border: 1px solid #aaa;
                border-radius: 5px;
                padding: 5px;
            }
            QPushButton {
                background-color: #3498db;
                color: white;
                padding: 5px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            """)


        # Widgets
        self.user_label = QLabel("Username:")
        self.user_input = QLineEdit()

        self.pass_label = QLabel("Password:")
        self.pass_input = QLineEdit()
        #self.pass_input.setEchoMode(QLineEdit.Password)

        self.login_button = QPushButton("Login")
        self.login_button.clicked.connect(self.check_login)

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.user_label)
        layout.addWidget(self.user_input)
        layout.addWidget(self.pass_label)
        layout.addWidget(self.pass_input)
        layout.addWidget(self.login_button)

        self.setLayout(layout)

    def check_login(self):
        username = self.user_input.text()
        password = self.pass_input.text()

        if username == "admin" and password == "1234":
            QMessageBox.information(self, "Login Success", "Welcome!")
        else:
            QMessageBox.critical(self, "Login Failed", "Invalid credentials.")

# App Entry
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())

