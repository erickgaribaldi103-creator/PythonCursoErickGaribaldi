import { Injectable } from '@angular/core';

@Injectable({providedIn:'root'})
export class CotizadorService {
  total(precio: number, cantidad: number): number {
    if (!Number.isFinite(precio) || precio <= 0 || !Number.isInteger(cantidad) || cantidad < 1 || cantidad > 100) {
      throw new Error('Cantidad entre 1 y 100 y precio válido.');
    }
    const subtotal = Math.round(precio * 100) * cantidad;
    return (subtotal + Math.round(subtotal * .16)) / 100;
  }
}
