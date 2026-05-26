from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QPushButton, QLabel)

from Calculator import Calculator
from FlagMaker import FlagMaker
from Maslenitsa import Maslenitsa


class Launcher(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Launcher")
        self.setGeometry(500, 300, 800, 400)

        # Центральный виджет
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        central_widget.setGeometry(500, 300, 800, 400)

        # Заголовок
        title_label = QLabel("Выберите программу для запуска", central_widget)
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setGeometry(120, 5, 600, 40)

        # Кнопка для FlagMaker
        self.btn_flagmaker = QPushButton("FlagMaker", central_widget)
        self.btn_flagmaker.setFont(title_font)
        self.btn_flagmaker.setGeometry(20, 100, 240, 80)
        self.btn_flagmaker.clicked.connect(self.run_flagmaker)

        # Кнопка для Calculator
        self.btn_calculator = QPushButton("Calculator", central_widget)
        self.btn_calculator.setFont(title_font)
        self.btn_calculator.setGeometry(280, 100, 240, 80)
        self.btn_calculator.clicked.connect(self.run_calculator)

        # Кнопка для Maslenitsa
        self.btn_maslenitsa = QPushButton("Maslenitsa", central_widget)
        self.btn_maslenitsa.setFont(title_font)
        self.btn_maslenitsa.setGeometry(540, 100, 240, 80)
        self.btn_maslenitsa.clicked.connect(self.run_maslenitsa)

        # Кнопка выхода
        self.btn_exit = QPushButton("Exit", central_widget)
        self.btn_exit.setFont(title_font)
        self.btn_exit.setGeometry(280, 250, 240, 80)
        self.btn_exit.clicked.connect(self.close)

    def run_flagmaker(self):
        self.flag_window = FlagMaker()
        self.flag_window.setAttribute(Qt.WA_DeleteOnClose)
        self.flag_window.show()
        self.hide()
        self.flag_window.destroyed.connect(self.on_program_closed)

    def run_calculator(self):
        self.calc_window = Calculator()
        self.calc_window.setAttribute(Qt.WA_DeleteOnClose)
        self.calc_window.show()
        self.hide()
        self.calc_window.destroyed.connect(self.on_program_closed)

    def run_maslenitsa(self):
        self.maslenitsa_window = Maslenitsa()
        self.maslenitsa_window.setAttribute(Qt.WA_DeleteOnClose)
        self.maslenitsa_window.show()
        self.hide()
        self.maslenitsa_window.destroyed.connect(self.on_program_closed)

    def on_program_closed(self):
        from PyQt5.QtCore import QTimer
        QTimer.singleShot(50, self.show_launcher)

    def show_launcher(self):
        self.show()
        self.setWindowState(self.windowState() & ~Qt.WindowMinimized)
        self.raise_()
        self.activateWindow()

    def closeEvent(self, event):
        QApplication.quit()