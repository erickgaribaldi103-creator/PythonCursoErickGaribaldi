# Academia AXITY | Prácticas de Java y Python | Bloques 5 y 6

**Estudiante:** Erick Garibaldi

Versión de práctica creada con asistencia de ChatGPT, a partir de los temas del repositorio de referencia del curso. No es una transcripción del código de otro alumno ni el proyecto final de renta de vehículos. El nombre identifica al estudiante; revisa y comprende cada ejercicio antes de presentarlo.

## Objetivo

Reforzar los conceptos aprendidos en Python mediante ejemplos breves, un catálogo de papelería, una consulta de API y pruebas unitarias. Las primeras cuatro sesiones son las prácticas Python conservadas. Las sesiones 5–11 complementan los temas de los bloques 5 y 6, según los PDF de calendario. No se proporcionaron los enunciados de cada clase, por lo que son ejercicios originales de repaso.

## Cómo iniciar en Windows

1. Extrae el ZIP en el disco D:, por ejemplo en `D:\Academia_AXITY`.
2. Abre CMD y ejecuta:

```cmd
cd /d D:\Academia_AXITY\PythonCursoErickGaribaldi
python --version
python main.py
```

Necesitas Python 3.10 o superior. No se necesitan dependencias externas para las prácticas Python ni las pruebas con unittest. Las prácticas de Java y Angular tienen sus propios requisitos.

## Sesión 1 | Fundamentos

Archivo: `sesion1/fundamentos.py`. Incluye tipos de datos, operaciones, listas, tuplas, conjuntos, diccionarios, condicionales, operador ternario y ciclos. El ejercicio muestra los productos disponibles y calcula un descuento. Resultado: dos cuadernos de $45 con descuento del 10% cuestan $81.00.

```cmd
python -m sesion1.fundamentos
```

## Sesión 2 | Funciones

Archivo: `sesion2/funciones.py`. Incluye funciones con parámetros, retorno, decoradores, manejo de errores y validaciones. El decorador registra el inicio y fin de una llamada. Tres artículos de $50 con IVA del 16% cuestan $174.00. La tasa es un valor didáctico fijo del ejemplo.

```cmd
python -m sesion2.funciones
```

## Sesión 3 | API REST

La API permite obtener datos desde otro sistema mediante una petición HTTP. El ejemplo consulta PokeAPI (la misma fuente pública usada por el ejercicio de referencia) y transforma la respuesta JSON. Los módulos separan la consulta de la escritura de archivos. El menú utiliza modo local, con una pequeña muestra de los datos de Bulbasaur del ZIP de referencia, sin necesitar Internet. Para probar la conexión real, utiliza:

```cmd
python -m sesion3.main --online
```

También puedes hacer la demostración sin conexión:

```cmd
python -m sesion3.main
```

El programa genera `sesion3/salida/data.json` y `sesion3/salida/app.log`. La consulta en línea requiere conectividad y disponibilidad del servicio; los fallos se manejan sin inventar resultados.

## Sesión 4 | Programación orientada a objetos

- **Encapsulamiento:** una propiedad `precio` valida sus cambios.
- **Herencia y polimorfismo:** distintas formas de entrega implementan un método de costo.
- **Composición:** Pedido reúne un Producto y una modalidad de Entrega.
- **Inyección de dependencias:** Tienda recibe un proveedor de precios y una calculadora, facilitando sustituirlos durante las pruebas.
- **Pruebas:** los casos originales verifican cálculos, validaciones, JSON, API simulada y comportamiento de objetos.

```cmd
python -m sesion4.main
python -m unittest discover -s tests -v
```

Si en clase usaron pytest, las mismas pruebas también son compatibles con él. Si ya lo tienes instalado:

```cmd
python -m pytest -v
```

## Preguntas para repasar antes de presentar

1. ¿Cuál es la diferencia entre lista, conjunto y diccionario?
2. ¿Qué ventaja tiene un decorador?
3. ¿Qué es JSON y qué diferencia hay entre una API y un archivo local?
4. ¿Cómo protege un setter el estado de un objeto?
5. ¿Por qué Tienda recibe una calculadora en lugar de crearla siempre?
6. ¿Qué comprueba un Mock y por qué evita depender de la red?

## Nota

El desarrollo es un material de aprendizaje independiente del sistema de renta de vehículos de la evaluación final. Si AXITY proporciona requisitos formales distintos para Python, será necesario adaptar el contenido a esos requisitos.

## Ampliación | Bloques 5 y 6

Las opciones 5–11 del menú conservan la separación por sesión. Para herramientas externas, el menú muestra los comandos; no instala ni ejecuta servicios automáticamente.

| Sesión | Bloque | Tema oficial | Material |
|---|---|---|---|
| 1–4 | 6 | Python de Cero | Python, POO, API y pruebas |
| 5 | 5 | Docker | Dockerfile y Compose |
| 6 | 5 | Calidad de código | Refactorización en Python |
| 7 | 5 | TDD + Pruebas Unitarias | Java, Maven, JUnit 5, Mockito, AssertJ y JaCoCo |
| 8 | 5 | DevOps: Ciclo de CI/CD | GitHub Actions |
| 9 | 5 | Fundamentos HTML, CSS y JavaScript | Cotizador web |
| 10 | 5 | Angular + UNIT TEST | Angular 21 con TestBed y Vitest |
| 11 | 6 | Fundamentos de IA Desarrollo de Software | Prompt y revisión |

Cada carpeta nueva contiene su propia guía. Los ejercicios son originales y se basan en los temas del calendario, no en una reproducción de las grabaciones.

**Importante para el disco D:** extrae el proyecto en D:. No inicies instalaciones de Java, Docker o Angular desde el menú; consulta primero los requisitos de espacio y la configuración de las cachés de esas herramientas, que pueden usar C: por defecto.

## Validación de esta versión

- Python: 15 pruebas unitarias aprobadas; menú de las 11 sesiones comprobado.
- JavaScript: 3 pruebas aprobadas.
- Angular 21: compilación correcta y 3 pruebas aprobadas (incluidas las de TestBed).
- Java: código de producción compilado en Java 21; cálculo y validación básicos comprobados. Maven no pudo resolver dependencias en el entorno de verificación, por lo que sus pruebas JUnit/Mockito/AssertJ y el informe JaCoCo se deben ejecutar localmente.
- Docker y GitHub Actions: archivos de configuración preparados, no ejecutados.
- PokeAPI: la prueba simulada y el ejemplo local funcionan; no se comprobó una solicitud en vivo en esta versión.

Fuentes del temario: los calendarios de AXITY Bloque 5 Grupo Intermedio y Bloque 6 proporcionados por el estudiante. No se tuvieron las grabaciones ni consignas de cada práctica.
