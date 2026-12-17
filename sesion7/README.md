# Sesión 7 | TDD y pruebas unitarias (5, 9 y 10 de noviembre)
TDD tiene tres pasos: **Red** (prueba que falla), **Green** (implementación mínima que pasa) y **Refactor** (mejorar sin cambiar el resultado).
Esta práctica es un ejemplo terminado, no un registro de que ya se siguieron las tres etapas. Para reproducir el ciclo: crea una nueva prueba de descuento, observa que falla, implementa el descuento y vuelve a ejecutar.
Requisitos: JDK 17 o 21 y Maven 3.9 o superior.
```cmd
cd sesion7
mvn test
mvn verify
```
JUnit ejecuta las pruebas; Mockito simula el catálogo; AssertJ permite aserciones legibles; JaCoCo genera el reporte en `target/site/jacoco/index.html` después de verify. Maven descargará dependencias en la primera ejecución. No se incluye el proyecto de renta de vehículos.
