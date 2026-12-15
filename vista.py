from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractItemView,
    QHBoxLayout,
    QHeaderView,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget, QLabel,
)


class main_window(QWidget):
    columnas = (
        ("sale_date", "Fecha"),
        ("customer", "Cliente"),
        ("product", "Producto"),
        ("quantity", "Cantidad"),
        ("unit_price", "Precio unitario"),
    )

    def __init__(self):
        super().__init__()
        self.setWindowTitle("App de Ventas")
        self.resize(800, 600)

        self.titulo = QLabel("App para generar listados de Ventas")
        fuente_titulo = self.titulo.font()
        fuente_titulo.setPointSize(24)
        fuente_titulo.setBold(True)
        self.titulo.setFont(fuente_titulo)
        self.titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.titulo.setContentsMargins(0, 30, 0, 30)


        self.tabla_ventas = QTableWidget(0, len(self.columnas))
        self.tabla_ventas.setHorizontalHeaderLabels(
            [titulo for _, titulo in self.columnas]
        )
        self.tabla_ventas.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla_ventas.setAlternatingRowColors(True)
        self.tabla_ventas.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.boton_clientes = QPushButton("Listado de clientes (HTML)")
        self.boton_pedidos = QPushButton("Informe de pedidos (PDF)")
        self.boton_salir = QPushButton("Salir")
        fuente_boton = self.boton_clientes.font()
        fuente_boton.setPointSize(14)
        self.boton_clientes.setFont(fuente_boton)
        self.boton_pedidos.setFont(fuente_boton)
        self.boton_salir.setFont(fuente_boton)

        botones = QHBoxLayout()
        botones.setContentsMargins(0,20,0,20)
        botones.addWidget(self.boton_clientes)
        botones.addWidget(self.boton_pedidos)
        botones.addStretch()
        botones.addWidget(self.boton_salir)

        layout = QVBoxLayout(self)
        layout.addWidget(self.titulo)
        layout.addWidget(self.tabla_ventas)
        layout.addLayout(botones)

    def mostrar_ventas(self, ventas):
        self.tabla_ventas.setRowCount(len(ventas))
        for fila, venta in enumerate(ventas):
            for columna, (campo, _) in enumerate(self.columnas):
                valor = f"{venta[campo]:.2f}" if campo == "unit_price" else str(venta[campo])
                self.tabla_ventas.setItem(fila, columna, QTableWidgetItem(valor))
