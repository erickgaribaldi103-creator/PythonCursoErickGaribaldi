"use strict";
function calcularCompra(precio, cantidad) {
    if (!Number.isFinite(precio) || precio <= 0 || !Number.isInteger(cantidad) || cantidad < 1 || cantidad > 100) {
        throw new Error("Precio válido y cantidad entera entre 1 y 100.");
    }
    const subtotal = Math.round(precio * 100) * cantidad;
    const impuesto = Math.round(subtotal * 0.16);
    return {subtotal: subtotal / 100, impuesto: impuesto / 100, total: (subtotal + impuesto) / 100};
}
if (typeof module !== "undefined") module.exports = {calcularCompra};
