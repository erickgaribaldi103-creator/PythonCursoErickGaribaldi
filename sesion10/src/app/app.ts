import { Component, inject, signal } from '@angular/core';
import { CurrencyPipe } from '@angular/common';
import { CotizadorService } from './cotizador.service';

@Component({
  selector:'app-root', standalone:true, imports:[CurrencyPipe],
  template: `
  <header><span>Academia AXITY</span><h1>Cotizador Angular</h1></header>
  <main>
    <section><h2>Cuaderno — $50.00</h2>
      <label for="cantidad">Cantidad</label>
      <input id="cantidad" type="number" min="1" max="100" [value]="cantidad()" (input)="actualizar($event)">
      <button (click)="calcular()">Calcular total</button>
      @if (error()) { <p role="alert">{{ error() }}</p> }
    </section>
    <section class="resultado" aria-live="polite"><h2>Total con IVA</h2>
      @if (total() !== null) { <strong class="total">{{ total() | currency:'MXN':'symbol':'1.2-2' }}</strong> }
      @else { <p>—</p> }
    </section>
  </main><footer>Práctica de Erick Garibaldi</footer>`
})
export class App {
  private cotizador = inject(CotizadorService);
  cantidad = signal(2);
  total = signal<number|null>(null);
  error = signal('');
  actualizar(evento: Event) {
    this.cantidad.set(Number((evento.target as HTMLInputElement).value));
    this.total.set(null);
    this.error.set('');
  }
  calcular() {
    try { this.total.set(this.cotizador.total(50, this.cantidad())); this.error.set(''); }
    catch (error) { this.total.set(null); this.error.set(error instanceof Error ? error.message : 'Error al calcular.'); }
  }
}
