from datos import ventas

class main_modelo():
    def __init__(self):
        self.ventas = []
        self.ventas.append(ventas[0])
        ventas.pop(0)

        for pedido in ventas:
            fecha_pedido = pedido['sale_date']
            i = 0
            while i < len(self.ventas) and self.ventas[i]['sale_date'] < fecha_pedido:
                i += 1
            self.ventas.insert(i, pedido)

    def get_ventas(self)->list[dict]:
        return self.ventas

    def get_clientes(self) -> list[str]:
        clientes = []

        for pedido in self.ventas:
            if pedido['customer'] not in clientes:
                clientes.append(pedido['customer'])

        return clientes

    def get_pedidos(self):
        articulos_por_cliente = {}
        for pedido in self.ventas:
            cliente = pedido['customer']
            articulos_por_cliente.setdefault(cliente, []).append(pedido.copy())

        return articulos_por_cliente