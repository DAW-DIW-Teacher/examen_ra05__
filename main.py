import sys

from PySide6.QtWidgets import QApplication

from controlador import main_controlador
from modelo import main_modelo
from vista import main_window

if __name__ == "__main__":
    app = QApplication(sys.argv)
    vista = main_window()
    modelo = main_modelo()
    controlador = main_controlador(modelo, vista)
    vista.show()
    sys.exit(app.exec())