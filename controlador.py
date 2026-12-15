from base64 import b64encode
from datetime import datetime
from html import escape
from io import BytesIO
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, TemplateError, select_autoescape
from PySide6.QtWidgets import QFileDialog, QMessageBox
from xhtml2pdf import pisa

class main_controlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista
        self.vista.mostrar_ventas(self.modelo.get_ventas())
        self.vista.boton_clientes.clicked.connect(self.exportar_clientes)
        self.vista.boton_pedidos.clicked.connect(self.exportar_pedidos)
        self.vista.boton_salir.clicked.connect(self.confirmar_salida)

    def confirmar_salida(self):
        botones = QMessageBox.StandardButton
        respuesta = QMessageBox.question(
            self.vista,
            "Confirmar salida",
            "¿Estás seguro de que quieres salir?",
            botones.Yes | botones.No,
            botones.No,
        )
        if respuesta == botones.Yes:
            self.vista.close()

    def exportar_clientes(self):

        entorno = Environment(
            loader=FileSystemLoader(Path(__file__).resolve().parent / "plantillas"),
            autoescape=select_autoescape(["html"]),
        )

        plantilla = entorno.get_template("clientes.html")
        html = plantilla.render(clientes=self.modelo.get_clientes())
        with open("clientes_html.html", "w", encoding="utf-8") as archivo:
            archivo.write(html)


    def exportar_pedidos(self):

        entorno = Environment(
            loader=FileSystemLoader(Path(__file__).resolve().parent / "plantillas"),
            autoescape=select_autoescape(["html"]),
        )
        plantilla = entorno.get_template("pedidos.html")

        fecha_actual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        html = plantilla.render(pedidos=self.modelo.get_pedidos(), fecha_actual=fecha_actual)
        pdf = BytesIO()
        resultado = pisa.CreatePDF(html, dest=pdf, encoding="utf-8")

        with open("pedidos_pdf.pdf","wb") as archivo:
            archivo.write(pdf.getvalue())






