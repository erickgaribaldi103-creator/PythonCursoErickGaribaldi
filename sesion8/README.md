# Sesión 8 | DevOps: CI/CD (11 y 12 de noviembre)
CI integra y verifica cambios automáticamente: análisis, compilación y pruebas. CD prepara o despliega el producto una vez que pasa los controles.
El archivo `.github/workflows/ci.yml` está en la raíz del repositorio para que GitHub Actions lo detecte. Ejecuta trabajos independientes de Python, Java/Maven y web/Angular. Si falla un trabajo, el flujo queda marcado como fallido; el artefacto web se publica solo si su propio trabajo termina correctamente.
Para probar localmente, utiliza los comandos de las sesiones 7, 9 y 10 y las pruebas Python. Para activar el flujo, sube la carpeta completa a tu repositorio GitHub y realiza un push o pull request. No contiene credenciales ni despliegue automático a servidores.
El flujo permite descargar los resultados de la compilación de Angular: es entrega de artefacto, no despliegue en producción.
