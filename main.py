import sys
from PyQt6.QtWidgets import (

    QApplication,
    QWidget,
    QPushButton,
    QLineEdit,
    QLabel,
    QVBoxLayout,
)

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("PyQt6 + widgets")
        self.resize(300 , 200)

        self.Label = QLabel("Введите имя:")
        self.input_name = QLineEdit()
        self.button = QPushButton("Показать ")  

        self.button.clicked.connect(self.on_click)
        layout = QVBoxLayout()
        layout.addWidget(self.Label)
        layout.addWidget(self.input_name)
        layout.addWidget(self.button)

        self.setLayout(layout)

    def on_click(self):
        name = self.input_name.text()
        self.Label.setText(f"Привет, {name}!")  

app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())
