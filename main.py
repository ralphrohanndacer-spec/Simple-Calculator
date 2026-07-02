#Simple Calculator using PySide6
import sys

from PySide6.QtWidgets import QMainWindow, QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon


class Calculator(QMainWindow):
    def __init__(self):
        super().__init__()

        self.display_input = QLineEdit()

        self.clear_button = QPushButton("AC")
        self.delete_button = QPushButton("⌫")

        self.button7 = QPushButton("7")
        self.button8 = QPushButton("8")
        self.button9 = QPushButton("9")
        self.button4 = QPushButton("4")
        self.button5 = QPushButton("5")
        self.button6 = QPushButton("6")
        self.button1 = QPushButton("1")
        self.button2 = QPushButton("2")
        self.button3 = QPushButton("3")
        self.button0 = QPushButton("0")
        self.button_dot = QPushButton(".")

        self.plus_button = QPushButton("+")
        self.subtract_button = QPushButton("-")
        self.multiply_button = QPushButton("*")
        self.divide_button = QPushButton("/")

        self.eval_button = QPushButton("=")

        self.set_up_layout()
        self.set_up_styles()
        self.perform()


    def set_up_layout(self):
        main_widget = QWidget()

        main_vbox_layout = QVBoxLayout()
        main_vbox_layout.addWidget(self.display_input)

        hbox_layout1 = QHBoxLayout()
        hbox_layout2 = QHBoxLayout()
        hbox_layout3 = QHBoxLayout()
        hbox_layout4 = QHBoxLayout()
        hbox_layout5 = QHBoxLayout()

        hbox_layout1.addWidget(self.clear_button)
        hbox_layout1.addWidget(self.delete_button)
        main_vbox_layout.addLayout(hbox_layout1)

        hbox_layout2.addWidget(self.button7)
        hbox_layout2.addWidget(self.button8)
        hbox_layout2.addWidget(self.button9)
        hbox_layout2.addWidget(self.divide_button)
        main_vbox_layout.addLayout(hbox_layout2)

        hbox_layout3.addWidget(self.button4)
        hbox_layout3.addWidget(self.button5)
        hbox_layout3.addWidget(self.button6)
        hbox_layout3.addWidget(self.multiply_button)
        main_vbox_layout.addLayout(hbox_layout3)

        hbox_layout4.addWidget(self.button1)
        hbox_layout4.addWidget(self.button2)
        hbox_layout4.addWidget(self.button3)
        hbox_layout4.addWidget(self.subtract_button)
        main_vbox_layout.addLayout(hbox_layout4)

        hbox_layout5.addWidget(self.button0)
        hbox_layout5.addWidget(self.button_dot)
        hbox_layout5.addWidget(self.eval_button)
        hbox_layout5.addWidget(self.plus_button)
        main_vbox_layout.addLayout(hbox_layout5)

        main_widget.setLayout(main_vbox_layout)
        self.setCentralWidget(main_widget)


    def set_up_styles(self):
        self.setWindowTitle("Calculator")
        self.setWindowIcon(QIcon("icon.png"))

        self.display_input.setPlaceholderText("0")
        self.display_input.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display_input.setReadOnly(True)

        for button in [self.clear_button, self.delete_button, self.plus_button,
                       self.subtract_button, self.multiply_button, self.divide_button]:
            button.setObjectName("dark_blue_buttons")

        for button in [self.button0, self.button1, self.button2, self.button3,
                       self.button4, self.button5, self.button6, self.button7,
                       self.button8, self.button9, self.button_dot]:
            button.setObjectName("light_gray_buttons")

        self.eval_button.setObjectName("eval_button")

        self.setStyleSheet("""
            QLineEdit, QPushButton {
                color: hsl(215, 15%, 92%);
                font-weight: bold;
                border-radius: 15px;
            }
            QLineEdit {
                font-size: 35px;
                background-color: hsl(44, 4%, 8%);
                padding: 5px 15px
            }
            QPushButton {
                font-size: 30px;
                padding: 5px 30px;
            }
            QPushButton#dark_blue_buttons {
                background-color: hsl(223, 20%, 13%);
            }
            QPushButton#light_gray_buttons {
                background-color: hsl(210, 4%, 17%);
            }
            QPushButton#eval_button {
                background-color: hsl(220, 78%, 77%);
            }
            QPushButton#dark_blue_buttons:hover {
                background-color: hsl(223, 20%, 23%);
            }
            QPushButton#dark_blue_buttons:pressed {
                background-color: hsl(223, 20%, 30%);
            }
            QPushButton#light_gray_buttons:hover {
                background-color: hsl(210, 4%, 27%);
            }
            QPushButton#light_gray_buttons:pressed {
                background-color: hsl(210, 4%, 34%);
            }
            QPushButton#eval_button:hover {
                background-color: hsl(220, 78%, 70%);
            }
            QPushButton#eval_button:pressed {
                background-color: hsl(220, 78%, 75%);
            }
        """)


    def perform(self):
        buttons = [self.button0, self.button1, self.button2, self.button3,
                   self.button4, self.button5, self.button6, self.button7,
                   self.button8, self.button9, self.button_dot, self.plus_button,
                   self.subtract_button, self.multiply_button, self.divide_button]

        for button in buttons:
            button.clicked.connect(lambda checked, b = button: self.display(b.text()))

        self.clear_button.clicked.connect(self.clear_display)
        self.delete_button.clicked.connect(self.delete)
        self.eval_button.clicked.connect(self.eval)


    def display(self, char):
        if self.display_input.text() == "Error":
            self.display_input.clear()
        current_text = self.display_input.text()
        self.display_input.setText(current_text + char)


    def clear_display(self):
        self.display_input.clear()


    def delete(self):
        display_text = self.display_input.text()
        new_text = display_text[:-1]
        self.display_input.setText(new_text)


    def eval(self):
        display_text = self.display_input.text()
        try:
            result = str(eval(display_text))
        except Exception:
            result = "Error"
        self.display_input.setText(result)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    calculator = Calculator()
    calculator.show()
    sys.exit(app.exec())
