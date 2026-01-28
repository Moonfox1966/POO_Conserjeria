# departamento.py

class Departamento:
    # Atributo de clase (UF compartida por todos)
    valor_uf = 37500.0

    def __init__(self, numero: int, propietario: str, m2: float, deuda_inicial: float = 0.0):
        self.numero = numero
        self.propietario = propietario
        self.m2 = m2
        # Encapsulamiento: deuda privada
        self.__saldo_gastos_comunes = float(deuda_inicial)

    def pagar_gastos(self, monto: float) -> bool:
        """
        Setter inteligente: solo acepta montos positivos y reduce la deuda.
        Retorna True si pagó, False si no (monto inválido).
        """
        try:
            monto = float(monto)
        except (TypeError, ValueError):
            return False

        if monto <= 0:
            return False

        self.__saldo_gastos_comunes -= monto
        if self.__saldo_gastos_comunes < 0:
            self.__saldo_gastos_comunes = 0.0
        return True

    @classmethod
    def cambiar_valor_uf(cls, nuevo_valor: float) -> bool:
        """
        Actualiza el valor de UF para todas las unidades.
        """
        try:
            nuevo_valor = float(nuevo_valor)
        except (TypeError, ValueError):
            return False

        if nuevo_valor <= 0:
            return False

        cls.valor_uf = nuevo_valor
        return True

    def obtener_deuda(self) -> float:
        """
        Getter controlado (opcional pero útil para reportes/pruebas).
        """
        return self.__saldo_gastos_comunes

    def __str__(self) -> str:
        deuda = self.__saldo_gastos_comunes
        deuda_formateada = f"${deuda:,.0f}".replace(",", ".")
        return f"Unidad: {self.numero} | Propietario: {self.propietario} | Deuda Total: {deuda_formateada}"