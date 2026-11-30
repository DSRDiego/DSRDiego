def leer_monto(mensaje: str) -> float:
    """Solicita un número decimal positivo y repite hasta recibir un valor válido."""
    while True:
        entrada = input(mensaje).strip().replace(",", ".")
        try:
            monto = float(entrada)
            if monto <= 0:
                print("Error: el monto debe ser mayor que 0.")
                continue
            return monto
        except ValueError:
            print("Error: ingresa un número válido (por ejemplo, 12.50).")


def leer_texto_no_vacio(mensaje: str) -> str:
    """Solicita una cadena de texto y evita entradas vacías."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Error: este campo no puede quedar vacío.")


def agregar_gasto(gastos: list[dict]) -> None:
    """Registra un nuevo gasto como diccionario dentro de la lista principal."""
    descripcion = leer_texto_no_vacio("Descripción del gasto: ")
    monto = leer_monto("Monto ($): ")
    categoria = leer_texto_no_vacio("Categoría (Comida/Transporte/Ocio/Otros): ").capitalize()

    gasto = {
        "descripcion": descripcion,
        "monto": monto,
        "categoria": categoria,
    }
    gastos.append(gasto)
    print("-> Gasto registrado con éxito.")


def mostrar_gastos(gastos: list[dict]) -> None:
    """Muestra todos los gastos registrados de forma numerada."""
    if not gastos:
        print("\nNo hay gastos registrados todavía.")
        return

    print("\n--- TODOS LOS GASTOS ---")
    for indice, gasto in enumerate(gastos, start=1):
        print(
            f"{indice}. [{gasto['categoria']}] {gasto['descripcion']} - ${gasto['monto']:.2f}"
        )


def filtrar_por_categoria(gastos: list[dict]) -> None:
    """Filtra y muestra los gastos que coinciden con la categoría solicitada."""
    if not gastos:
        print("\nNo hay gastos registrados para filtrar.")
        return

    categoria_buscada = leer_texto_no_vacio("Categoría a filtrar: ").capitalize()
    coincidencias = [
        gasto for gasto in gastos if gasto["categoria"].lower() == categoria_buscada.lower()
    ]

    if not coincidencias:
        print(f"\nNo se encontraron gastos en la categoría '{categoria_buscada}'.")
        return

    print(f"\n--- GASTOS EN '{categoria_buscada}' ---")
    for indice, gasto in enumerate(coincidencias, start=1):
        print(f"{indice}. {gasto['descripcion']} - ${gasto['monto']:.2f}")


def calcular_resumen(gastos: list[dict]) -> None:
    """Calcula y muestra el total general y el subtotal por categoría."""
    if not gastos:
        print("\nNo hay gastos registrados para generar un resumen.")
        return

    total_general = 0.0
    totales_por_categoria: dict[str, float] = {}

    for gasto in gastos:
        monto = gasto["monto"]
        categoria = gasto["categoria"]
        total_general += monto
        totales_por_categoria[categoria] = totales_por_categoria.get(categoria, 0.0) + monto

    print("\n--- RESUMEN DE GASTOS ---")
    print(f"Total general: ${total_general:.2f}")
    for categoria, subtotal in totales_por_categoria.items():
        print(f"- {categoria}: ${subtotal:.2f}")


def mostrar_menu() -> None:
    """Imprime las opciones disponibles del programa."""
    print("\n=== GESTOR DE GASTOS ===")
    print("1. Registrar gasto")
    print("2. Ver todos los gastos")
    print("3. Filtrar por categoría")
    print("4. Ver resumen total")
    print("5. Salir")


def main() -> None:
    """Ejecuta el bucle principal del gestor de gastos."""
    gastos: list[dict] = []

    while True:
        mostrar_menu()
        opcion_raw = input("Elige una opción: ").strip()

        try:
            opcion = int(opcion_raw)
        except ValueError:
            print("Error: elige una opción numérica del 1 al 5.")
            continue

        if opcion == 1:
            agregar_gasto(gastos)
        elif opcion == 2:
            mostrar_gastos(gastos)
        elif opcion == 3:
            filtrar_por_categoria(gastos)
        elif opcion == 4:
            calcular_resumen(gastos)
        elif opcion == 5:
            print("¡Hasta luego! Gracias por usar el Gestor de Gastos.")
            break
        else:
            print("Error: opción fuera de rango. Intenta del 1 al 5.")


if __name__ == "__main__":
    main()
