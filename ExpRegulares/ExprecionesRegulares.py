import sys
import re
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QMessageBox
)


class RegistroNombre(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Registro - Nombre Completo")

        # Etiqueta
        self.label = QLabel("Nombre completo:")

        # Campo de entrada (SIN validador para permitir escribir normal)
        self.input_nombre = QLineEdit()
        self.input_nombre.setPlaceholderText("Juan Pérez Gómez")

        # Botón
        self.boton_registrar = QPushButton("Registrar")
        self.boton_registrar.clicked.connect(self.registrar)

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.input_nombre)
        layout.addWidget(self.boton_registrar)

        self.setLayout(layout)

    def registrar(self):
        nombre = self.input_nombre.text()

        # ---------- VALIDACIONES ----------

        if not nombre:
            self.mostrar_error("El campo no puede estar vacío.")
            return

        # Sin espacios al inicio o final
        if nombre != nombre.strip():
            self.mostrar_error("El nombre no debe tener espacios al inicio o final.")
            return

        # Sin dobles espacios
        if "  " in nombre:
            self.mostrar_error("El nombre no debe contener dobles espacios.")
            return

        # Longitud 3 - 60
        if not (3 <= len(nombre) <= 60):
            self.mostrar_error("El nombre debe tener entre 3 y 60 caracteres.")
            return

        # Solo letras y espacios, incluyendo acentos y Ñ/ñ
        patron = r'^[A-Za-zÁÉÍÓÚáéíóúÑñ ]+$'
        if not re.match(patron, nombre):
            self.mostrar_error("El nombre solo puede contener letras y espacios.")
            return

        # Si todo está bien
        QMessageBox.information(self, "Éxito", "Registro completado correctamente.")

    def mostrar_error(self, mensaje):
        QMessageBox.warning(self, "Error", mensaje)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = RegistroNombre()
    ventana.show()
    sys.exit(app.exec_())
