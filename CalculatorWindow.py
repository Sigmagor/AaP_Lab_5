from re import sub, match

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QMainWindow, QWidget, QHBoxLayout,
                             QLineEdit, QPushButton)


class CalculatorWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Математический калькулятор")
        self.setFixedSize(500, 150)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        h_layout = QHBoxLayout()
        central_widget.setLayout(h_layout)

        # Input field
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Введите выражение (цифры и +-*/)")
        self.input_field.setMaxLength(100)
        self.input_field.textChanged.connect(self.validate_input)
        self.input_field.setFocus()

        # "->" button
        self.button = QPushButton("->")
        self.button.setFixedSize(50, 30)
        self.button.clicked.connect(self.calculate_expression)

        # Output field
        self.output_field = QLineEdit()
        self.output_field.setPlaceholderText("Результат")
        self.output_field.setReadOnly(True)
        self.output_field.setStyleSheet("QLineEdit { background-color: #f0f0f0; }")

        h_layout.addWidget(self.input_field)
        h_layout.addWidget(self.button)
        h_layout.addWidget(self.output_field)

    def validate_input(self):
        cursor_position = self.input_field.cursorPosition()
        text = self.input_field.text()
        filtered_text = sub(r'[^0-9+\-*/().]', '', text)
        if filtered_text != text:
            self.input_field.blockSignals(True)
            self.input_field.setText(filtered_text)
            new_pos = min(cursor_position, len(filtered_text))
            self.input_field.setCursorPosition(new_pos)
            self.input_field.blockSignals(False)

    def calculate_expression(self):
        expression = self.input_field.text().strip()

        if not expression:
            self.output_field.setText("Ошибка: пустое выражение")
            return

        try:
            if not match(r'^[\d+\-*/().\s]+$', expression):
                self.output_field.setText("Ошибка: недопустимые символы")
                return

            # Вычисляем выражение
            # ВНИМАНИЕ: eval() может быть опасен, но в данном случае мы очистили ввод
            result = eval(expression)

            # Форматируем результат (если целое число, показываем без .0)
            if isinstance(result, float) and result.is_integer():
                result = int(result)

            self.output_field.setText(str(result))

        except ZeroDivisionError:
            self.output_field.setText("Ошибка: деление на ноль")
        except SyntaxError:
            self.output_field.setText("Ошибка: синтаксическая ошибка")
        except Exception:
            self.output_field.setText(f"Ошибка: неверное выражение")

    def keyPressEvent(self, event):
        """Обработка нажатия клавиши Enter для вычисления"""
        if event.key() == Qt.Key_Return or event.key() == Qt.Key_Enter:
            self.calculate_expression()
        else:
            super().keyPressEvent(event)
