# edificio.py

from conserjeria import Conserjeria
from departamento import Departamento


class Edificio:
    def __init__(self, nombre: str, nombre_conserje: str, telefono_conserje: str):
        self.nombre = nombre
        # Composición: se crea dentro del edificio
        self.conserjeria = Conserjeria(nombre_conserje, telefono_conserje)
        # Agregación: lista de departamentos
        self.departamentos: list[Departamento] = []

    def agregar_depto(self, depto: Departamento) -> bool:
        if not isinstance(depto, Departamento):
            return False

        # Evitar duplicados por número
        if any(d.numero == depto.numero for d in self.departamentos):
            return False

        self.departamentos.append(depto)
        return True

    def buscar_departamento(self, dato):
        """
        Sobrecarga simulada:
        - int -> busca por número
        - str -> busca por propietario (case-insensitive)
        Retorna Departamento o None.
        """
        if isinstance(dato, int):
            for d in self.departamentos:
                if d.numero == dato:
                    return d
            return None

        if isinstance(dato, str):
            objetivo = dato.strip().lower()
            for d in self.departamentos:
                if d.propietario.strip().lower() == objetivo:
                    return d
            return None

        return None

    def __str__(self) -> str:
        return f"Edificio: {self.nombre} | {self.conserjeria} | Deptos: {len(self.departamentos)}"