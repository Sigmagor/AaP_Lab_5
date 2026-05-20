from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QWidget, QCheckBox, QMainWindow, QLabel


class Maslenitsa(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Maslenitsa")
        self.setFixedSize(1000, 500)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        central_widget.setGeometry(0, 0, 1000, 500)

        self.checkbox_honey = QCheckBox("Мёд", central_widget)
        self.checkbox_honey.setGeometry(150, 20, 200, 30)
        self.checkbox_honey.stateChanged.connect(self.on_honey_changed)

        self.checkbox_cond_milk = QCheckBox("Сгущёнка", central_widget)
        self.checkbox_cond_milk.setGeometry(460, 20, 200, 30)
        self.checkbox_cond_milk.stateChanged.connect(self.on_cond_milk_changed)

        self.checkbox_caviar = QCheckBox("Икра", central_widget)
        self.checkbox_caviar.setGeometry(800, 20, 200, 30)
        self.checkbox_caviar.stateChanged.connect(self.on_caviar_changed)

        self.pancakes_label = QLabel(central_widget)
        self.pancakes_label.setGeometry(350, 150, 300, 300)
        pixmap = QPixmap("./resources/pancakes.png")
        scaled_pixmap = pixmap.scaled(300, 300, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.pancakes_label.setPixmap(scaled_pixmap)
        self.pancakes_label.show()

        self.honey_label = QLabel(central_widget)
        self.honey_label.setGeometry(150, 50, 300, 300)
        pixmap = QPixmap("./resources/honey.png")
        scaled_pixmap = pixmap.scaled(300, 300, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.honey_label.setPixmap(scaled_pixmap)
        self.honey_label.hide()

        self.cond_milk_label = QLabel(central_widget)
        self.cond_milk_label.setGeometry(500, -30, 300, 300)
        pixmap = QPixmap("./resources/cond_milk.png")
        scaled_pixmap = pixmap.scaled(300, 300, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.cond_milk_label.setPixmap(scaled_pixmap)
        self.cond_milk_label.hide()

        self.caviar_label = QLabel(central_widget)
        self.caviar_label.setGeometry(600, 100, 300, 300)
        pixmap = QPixmap("./resources/caviar.png")
        scaled_pixmap = pixmap.scaled(300, 300, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.caviar_label.setPixmap(scaled_pixmap)
        self.caviar_label.hide()

    def on_honey_changed(self, state):
        if state == Qt.Checked:
            self.honey_label.show()
        else:
            self.honey_label.hide()

    def on_cond_milk_changed(self, state):
        if state == Qt.Checked:
            self.cond_milk_label.show()
        else:
            self.cond_milk_label.hide()

    def on_caviar_changed(self, state):
        if state == Qt.Checked:
            self.caviar_label.show()
        else:
            self.caviar_label.hide()