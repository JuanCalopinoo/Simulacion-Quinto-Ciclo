"""Punto de entrada para ejecutar la Práctica 08."""

from pathlib import Path

from simulacion import SimulacionTransformadaInversa


def main() -> None:
    carpeta_ape = Path(__file__).resolve().parent.parent
    practica = SimulacionTransformadaInversa(
        cantidad=10_000,
        tasas=(0.5, 1.0, 2.0),
        semilla=42,
        carpeta_datos=carpeta_ape / "datos",
        carpeta_graficas=carpeta_ape / "graficas",
    )
    resultados = practica.ejecutar()

    uniformes = resultados["uniformes"]
    muestras = resultados["muestras_exponenciales"]
    estadisticas_uniformes = resultados["estadisticas_uniformes"]
    tabla = resultados["tabla_comparativa"]

    print("\n========== PRÁCTICA 08: TRANSFORMADA INVERSA ==========")
    print(f"Cantidad de datos generados: {len(uniformes):,}".replace(",", "."))
    print("\nPrimeros 10 números uniformes:")
    print(uniformes[:10])
    print("\nEstadísticas de la muestra uniforme:")
    print(f"Media experimental:     {estadisticas_uniformes['media_experimental']:.6f}")
    print(f"Varianza experimental:  {estadisticas_uniformes['varianza_experimental']:.6f}")

    tasa_principal = 0.5
    if tasa_principal in muestras:
        print(f"\nPrimeras 10 variables exponenciales (lambda = {tasa_principal}):")
        print(muestras[tasa_principal][:10])
        print(f"Cantidad de variables exponenciales: {len(muestras[tasa_principal]):,}".replace(",", "."))

    print("\n========== COMPARACIÓN ESTADÍSTICA ==========")
    tabla_impresa = tabla.rename(
        columns={
            "lambda": "Lambda",
            "media_teorica": "Media teórica",
            "media_experimental": "Media experimental",
            "error_media_porcentual": "Error media (%)",
            "varianza_teorica": "Varianza teórica",
            "varianza_experimental": "Varianza experimental",
            "error_varianza_porcentual": "Error varianza (%)",
        }
    )
    print(tabla_impresa.to_string(index=False, float_format=lambda valor: f"{valor:.6f}"))

    print(f"\nDatos guardados en: {resultados['carpeta_datos']}")
    print(f"Gráficas guardadas en: {resultados['carpeta_graficas']}")
    print("La ejecución terminó correctamente.")


if __name__ == "__main__":
    main()
