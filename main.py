#Python Libraries used in this project
#PyQt
#Pillow
#Matplotlib
# 35:42 -1h - > Watch this after creating the calculator app.
# Layout we know 
#QVBoxLayout
#QHBoxLayout
#QGridLayout -> use this for this project instead of using muliple layouts.
#grid.addWidget(button, row, col) -> this translates to that we want to add a button to the grid layout at the specified row and column.
# For the above thing to work we need to createsome sort of index. 
#row =2
#col =1 this would give us the number 5 button on the calculator.

# Inital App Design and Setup
# for button_text in a list of buttons:
# 1. Create a new QPushButton(button_text)
#2. Create an event for that button 
#3. Add the Button to our QGridLayout
#4. Increase row and column by 1 
# How can we achieve this using a for loop and counter variables?

#Using the Code Burger Method to create a calculator app using PyQt5.
#Imports
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QPushButton, QLineEdit
from PyQt5.QtGui import QFont

class CalcApp(QWidget):
    def __init__(self):
        super().__init__()
        #App Settings
        self.setWindowTitle("Calculator App")
        self.resize(250, 300)


        # All objects/widgets
        self.text_box = QLineEdit()
        self.text_box.setFont(QFont("Helvetica",32)) #QFont is our argument to our method setFont
        self.grid = QGridLayout()
        self.buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '=', '+'
        ]
        row = 0
        col = 0
        
        for text in self.buttons:
            button = QPushButton(text)
            if text == "=":
                button.setObjectName("equals_button")
            button.clicked.connect(self.button_click)
            button.setStyleSheet("QPushButton { font: 25pt 'Comic Sans MS'; padding: 10px; }") # this allows us to use CSS in PyQt. We put the element we would want this to affect.
            self.grid.addWidget(button, row, col)
            col += 1

            if col > 3:
                col = 0
                row +=1

        self.clear = QPushButton('Clear')
        self.delete = QPushButton('<')

        master_layout = QVBoxLayout()
        master_layout.addWidget(self.text_box)
        master_layout.addLayout(self.grid)

        button_row = QHBoxLayout()
        button_row.addWidget(self.clear)
        button_row.addWidget(self.delete)

        master_layout.addLayout(button_row)
        master_layout.setContentsMargins(25,25,25,25) #Right, Left, Top, Bottom Margins.
        self.setLayout(master_layout)


        self.clear.clicked.connect(self.button_click)
        self.delete.clicked.connect(self.button_click)

    def button_click(self):
        button = self.sender()
        if button is None:
            return
        text = button.text()

        if text == "=":
            symbol = self.text_box.text()
            try:
                res = eval(symbol)
                self.text_box.setText(str(res))
            except Exception as e:
                print("Error: ", e)

        elif text == "Clear":
            self.text_box.clear()

        elif text == "<":
            current_value = self.text_box.text()
            self.text_box.setText(current_value[:-1])

        else:
            current_value = self.text_box.text()
            self.text_box.setText(current_value  + text)

        #Show/Run the App
if __name__ in "__main__":
    app = QApplication([])
    main_window = CalcApp() #main_window = QWidget() we do not need QWidget anymore because we gave this as the super class to our caclulator app
    main_window.setStyleSheet("""
        CalcApp {
            background-color: black;
        }
        QLineEdit {
            background-color: black;
            color: white;
            border: 1px solid white;
            padding: 6px;
        }
        QPushButton {
            background-color: black;
            color: white;
            border: 1px solid white;
            font: 25pt 'Comic Sans MS';
            padding: 10px;
        }
        QPushButton#equals_button {
            background-color: green;
            color: white;
            border: 1px solid white;
        }
    """)
    main_window.show()
    app.exec_()