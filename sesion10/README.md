# Sesión 10 | Angular 21 y pruebas unitarias (23–26 de noviembre)
Aplicación Angular basada en componentes standalone, un servicio inyectable, signals, plantillas y TestBed. Calcula el IVA de una compra.
Requisitos: Node.js 20.19+, 22.12+ o 24.x en la rama compatible con Angular 21. No es necesario instalar CLI globalmente: npm utiliza la local.
Desde CMD:
```cmd
cd sesion10
node --version
npm ci
npm start
```
Abre http://localhost:4200. Para detener, Ctrl+C. Para pruebas y compilación:
```cmd
npm test
npm run build
```
Se usa Vitest con TestBed. La instalación descarga dependencias y requiere espacio; no se incluyen node_modules en el ZIP. Se elige Angular 21 por el temario oficial. Referencias: https://angular.dev/reference/versions y https://v21.angular.dev/cli/test .
