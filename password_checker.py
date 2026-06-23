import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLineEdit,
    QPushButton,
    QLabel,
    QMessageBox,
)


class PasswordChecker(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Проверка пароля")
        self.resize(350, 150)

        layout = QVBoxLayout()

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Введите пароль")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.password_input)

        self.check_button = QPushButton("Проверить")
        self.check_button.clicked.connect(self.check_password)
        layout.addWidget(self.check_button)

        self.status_label = QLabel("")
        layout.addWidget(self.status_label)

        self.setLayout(layout)

    def check_password(self):
        password = self.password_input.text()

        if not password:
            QMessageBox.warning(self, "Внимание", "Введите пароль")
        elif password == "12345":
            QMessageBox.information(self, "Успех", "Доступ разрешён")
        else:
            QMessageBox.warning(self, "Ошибка", "Неверный пароль")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PasswordChecker()
    window.show()
    sys.exit(app.exec())
