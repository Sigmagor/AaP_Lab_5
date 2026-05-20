from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPainter, QColor, QPixmap
from PyQt5.QtWidgets import QWidget, QMainWindow, QLabel, QSpinBox, QPushButton
from random import randint

class FlagMaker(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(50, 50, 1800, 900)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        central_widget.setGeometry(0, 0, 1800, 900)

        self.font = QFont()
        self.font.setPointSize(16)

        self.label = QLabel(central_widget)
        self.label.setGeometry(100, 60, 800, 30)
        self.label.setText("Сколько цветов?")
        self.label.setFont(self.font)

        self.spinbox = QSpinBox(central_widget)
        self.spinbox.setFont(self.font)
        self.spinbox.setGeometry(100, 100, 200, 40)
        self.spinbox.setMaximum(840)
        self.spinbox.setMinimum(1)

        self.button = QPushButton(central_widget)
        self.button.setFont(self.font)
        self.button.setGeometry(50, 180, 300, 80)
        self.button.setText("Сделать флаг")
        self.button.clicked.connect(self.make_flag)

        self.flag_label = QLabel(central_widget)
        self.flag_label.setGeometry(400, 20, 1300, 840)

    def make_flag(self):
        rectangles = int(self.spinbox.text())
        pixmap = QPixmap(1300, 840)
        pixmap.fill(QColor(255, 255, 255))
        painter = QPainter(pixmap)
        painter.setPen(Qt.NoPen)
        width = 840 // rectangles
        if 840 % rectangles == 0:
            for i in range(rectangles):
                painter.setBrush(QColor(randint(0, 255), randint(0, 255), randint(0, 255)))
                painter.drawRect(0, i * width, 1300, width)
        else:
            last_width = 840 % rectangles
            for i in range(rectangles - 1):
                painter.setBrush(QColor(randint(0, 255), randint(0, 255), randint(0, 255)))
                painter.drawRect(0, i * width, 1300, width)
            painter.setBrush(QColor(randint(0, 255), randint(0, 255), randint(0, 255)))
            painter.drawRect(0, (rectangles - 1) * width, 1300, width + last_width)
        painter.end()
        self.flag_label.setPixmap(pixmap)