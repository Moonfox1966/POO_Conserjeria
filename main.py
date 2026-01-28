# main.py

from edificio import Edificio
from departamento import Departamento


def main():
    edificio = Edificio(
        nombre="TuCondominio - Torre A",
        nombre_conserje="Roberto Luna",
        telefono_conserje="+56 9 1234 5678"
    )

    # Crear departamentos
    d301 = Departamento(301, "Marina Verdugo", 55.0, deuda_inicial=150000)
    d302 = Departamento(302, "Rodrigo Arevalo", 60.0, deuda_inicial=90000)

    # Agregar al edificio (agregación)
    edificio.agregar_depto(d301)
    edificio.agregar_depto(d302)

    print("\n", edificio)
    print("\n--- Reportes ---")
    print(d301)
    print(d302)

    print("\n--- Pago (controlado) ---")
    ok = d301.pagar_gastos(50000)
    print("Pago realizado:", ok)
    print(d301)

    print("\n--- Búsquedas ---")
    print("Buscar por número 302 ->", edificio.buscar_departamento(302))
    print("Buscar por propietario 'Marina Verdugo' ->", edificio.buscar_departamento("Marina Verdugo"))

    print("\n--- Cambiar UF (atributo de clase) ---")
    print("UF antes:", Departamento.valor_uf)
    Departamento.cambiar_valor_uf(39500)
    print("UF después:", Departamento.valor_uf)


if __name__ == "__main__":
    main()