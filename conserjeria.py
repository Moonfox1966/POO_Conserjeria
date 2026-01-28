# conserjeria.py

class Conserjeria:
    def __init__(self, nombre: str, telefono: str):
        self.nombre = nombre
        self.telefono = telefono

    def __str__(self) -> str:
        return f"Conserjería: {self.nombre} | Tel: {self.telefono}"