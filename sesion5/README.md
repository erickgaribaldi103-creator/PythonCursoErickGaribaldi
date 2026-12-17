# Sesión 5 | Docker (29 y 30 de octubre)
## Objetivo
Empaquetar y ejecutar las pruebas de Python en un entorno aislado y reproducible. Una imagen es la plantilla; un contenedor es una instancia de la imagen. Compose describe los servicios.
## Práctica
Desde la raíz, con Docker Desktop abierto:
```cmd
docker compose -f sesion5/compose.yaml config
docker compose -f sesion5/compose.yaml up --build --abort-on-container-exit --exit-code-from pruebas
docker compose -f sesion5/compose.yaml down
```
El contenedor ejecutará las pruebas de Python y terminará. No se exponen puertos ni se usa base de datos. La primera construcción descarga una imagen: si tu disco C: está saturado, asegúrate de que Docker guarda sus datos en D: antes de ejecutar. No borres imágenes o volúmenes de otros proyectos.
