const {test} = require("node:test");
const assert = require("node:assert/strict");
const {calcularCompra} = require("./calculadora.js");
test("calcula IVA y total de 2 cuadernos", () => assert.deepEqual(calcularCompra(50,2), {subtotal:100, impuesto:16, total:116}));
test("rechaza cantidades no enteras y cero", () => {assert.throws(()=>calcularCompra(50,1.5)); assert.throws(()=>calcularCompra(50,0));});
test("redondea IVA en centavos", () => assert.equal(calcularCompra(10.01,1).total,11.61));
