def numero_positivo(mensaje: str, es_entero: bool = False):
    """Solicita un número mayor que 0 y evita errores si escriben letras."""
    while True:
        entrada = input(mensaje).strip().replace(",", ".")
        try:
            valor = int(entrada) if es_entero else float(entrada)
            if valor <= 0:
                print("Error: el valor debe ser mayor que cero. Intenta de nuevo.")
                continue
            return valor
        except ValueError:
            print("Error: debes ingresar un valor numérico válido (sin letras).")


def cuota_mensual(monto: float, tasa_mensual_pct: float, meses: int) -> float:
    """Calcula la cuota fija mensual usando la fórmula de amortización."""
    i = tasa_mensual_pct / 100.0
    return monto * (i / (1 - (1 + i) ** (-meses)))





def generar_tabla_amortizacion(monto: float, tasa_mensual_pct: float, meses: int, cuota: float):
    """Imprime la tabla mes a mes con interés, abono a capital y saldo restante."""
    i = tasa_mensual_pct / 100.0
    saldo = monto

    print("\n" + "=" * 78)
    print(f"{'Mes':<6} | {'Cuota':>14} | {'Interés':>14} | {'Abono a Capital':>16} | {'Saldo Restante':>16}")
    print("=" * 78)

    for mes in range(1, meses + 1):
        interes = saldo * i
        abono_capital = cuota - interes
        saldo -= abono_capital

        # Evita residuos mínimos tipo -0.00000000001 en el último mes por punto flotante
        if mes == meses or saldo < 0:
            abono_capital += saldo
            saldo = 0.0

        print(
            f"{mes:<6} | "
            f"${cuota:>13,.2f} | "
            f"${interes:>13,.2f} | "
            f"${abono_capital:>15,.2f} | "
            f"${saldo:>15,.2f}"
        )

    print("=" * 78)

def main():
    print("=== SIMULADOR BANCARIO DE PRÉSTAMOS ===")
    monto = numero_positivo("Ingresar el monto del préstamo: ", es_entero=False)
    tasa_mensual = numero_positivo("Ingresar la tasa de interés mensual (%): ", es_entero=False)
    meses = numero_positivo("Ingresar el plazo en meses: ", es_entero=True)

    cuota = cuota_mensual(monto, tasa_mensual, meses)
    print(f"\nCuota mensual fija calculada: ${cuota:,.2f}")

    generar_tabla_amortizacion(monto, tasa_mensual, meses, cuota)





if __name__ == "__main__":
    main()