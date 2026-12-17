"use strict";
const formato = new Intl.NumberFormat("es-MX", {style:"currency", currency:"MXN"});
const formulario = document.getElementById("cotizador");
formulario.addEventListener("submit", evento => {
    evento.preventDefault();
    const mensaje = document.getElementById("mensaje");
    try {
        const compra = calcularCompra(Number(document.getElementById("producto").value), Number(document.getElementById("cantidad").value));
        for (const campo of ["subtotal","impuesto","total"]) document.getElementById(campo).textContent = formato.format(compra[campo]);
        mensaje.textContent = "";
    } catch (error) {
        for (const campo of ["subtotal","impuesto","total"]) document.getElementById(campo).textContent = "—";
        mensaje.textContent = error.message;
    }
});
formulario.requestSubmit();
