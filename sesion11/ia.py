"""Fundamentos de IA: práctica de revisión humana sin depender de un modelo."""

def construir_prompt(tarea, contexto, criterios):
    return (
        f"Tarea: {tarea}\n"
        f"Contexto: {contexto}\n"
        f"Criterios de aceptación: {criterios}\n"
        "Explica la solución, identifica riesgos y propone casos de prueba. "
        "No inventes resultados: indica qué debe verificarse."
    )


def revisar_resultado(codigo_revisado, pruebas_ejecutadas, datos_protegidos):
    criterios = {
        "Revisión humana del código": codigo_revisado,
        "Pruebas ejecutadas": pruebas_ejecutadas,
        "Sin datos sensibles compartidos": datos_protegidos,
    }
    pendientes = [nombre for nombre, estado in criterios.items() if not estado]
    return pendientes


def ejecutar():
    prompt = construir_prompt(
        "Proponer una función que calcule un descuento.",
        "Una compra de papelería. Usar Python y Decimal.",
        "Validar precios y porcentajes; incluir pruebas de límites."
    )
    print("Ejemplo de instrucción para un asistente de IA:\n")
    print(prompt)
    print("\nLista de verificación (ejemplo, no evaluación automática de IA):")
    for pendiente in revisar_resultado(True, False, True):
        print("-", pendiente)
    print("Esta actividad no utiliza un modelo de IA ni envía información a Internet.")
