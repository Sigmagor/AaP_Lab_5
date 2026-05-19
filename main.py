import sys
from PyQt5.QtWidgets import QApplication
from CalculatorWindow import CalculatorWindow

def main():
    app = QApplication(sys.argv)
    window = CalculatorWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()