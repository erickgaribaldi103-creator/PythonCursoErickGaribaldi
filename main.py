"""Menú de prácticas de la Academia AXITY - bloques 5 y 6."""
from sesion1.fundamentos import ejecutar as fundamentos
from sesion2.funciones import ejecutar as funciones
from sesion3.main import ejecutar as api
from sesion4.main import ejecutar as objetos
from sesion6.calidad import ejecutar as calidad
from sesion11.ia import ejecutar as ia


def instrucciones(titulo, carpeta, comandos):
    print(f"\n{titulo}\nMaterial: {carpeta}/README.md")
    print("Desde la raíz del proyecto, en CMD:")
    for comando in comandos:
        print(comando)


def main():
    opciones = {
        "1": fundamentos, "2": funciones, "3": api, "4": objetos,
        "5": lambda: instrucciones("Docker", "sesion5", [
            "docker compose -f sesion5/compose.yaml up --build --abort-on-container-exit --exit-code-from pruebas",
            "docker compose -f sesion5/compose.yaml down"]),
        "6": calidad,
        "7": lambda: instrucciones("TDD y pruebas unitarias en Java", "sesion7", [
            "cd sesion7", "mvn test", "cd .."]),
        "8": lambda: instrucciones("DevOps: CI/CD", "sesion8", [
            "python -m unittest discover -s tests -v",
            "node --test sesion9/calculadora.test.cjs",
            "Consulta .github/workflows/ci.yml para la ejecución en GitHub."]),
        "9": lambda: instrucciones("Frontend web", "sesion9", [
            "start sesion9\\index.html", "node --test sesion9/calculadora.test.cjs"]),
        "10": lambda: instrucciones("Angular 21 y pruebas unitarias", "sesion10", [
            "cd sesion10", "npm ci", "npm start",
            "En otra terminal dentro de sesion10: npm test"]),
        "11": ia,
    }
    while True:
        print("\n=== ACADEMIA AXITY | PRÁCTICAS JAVA Y PYTHON ===")
        print("Estudiante: Erick Garibaldi")
        print("\n Python y POO (Bloque 6)")
        print(" 1. Fundamentos de Python")
        print(" 2. Funciones y decoradores")
        print(" 3. API REST y JSON")
        print(" 4. Programación orientada a objetos")
        print("\n Temas del Bloque 5")
        print(" 5. Docker")
        print(" 6. Calidad de código")
        print(" 7. TDD y pruebas unitarias (Java)")
        print(" 8. DevOps: CI/CD")
        print(" 9. HTML, CSS y JavaScript")
        print("10. Angular 21 y pruebas unitarias")
        print("\n Tema del Bloque 6")
        print("11. Fundamentos de IA en desarrollo")
        print(" 0. Salir")
        try:
            opcion = input("Selecciona una opción: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if opcion == "0":
            print("Hasta pronto.")
            break
        accion = opciones.get(opcion)
        if accion:
            accion()
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
