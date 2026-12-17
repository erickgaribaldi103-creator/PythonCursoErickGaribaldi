import { TestBed } from '@angular/core/testing';
import { describe, beforeEach, it, expect } from 'vitest';
import { CotizadorService } from './cotizador.service';
describe('CotizadorService', () => {
  let servicio: CotizadorService;
  beforeEach(() => { TestBed.configureTestingModule({}); servicio = TestBed.inject(CotizadorService); });
  it('calcula el total de dos cuadernos', () => expect(servicio.total(50, 2)).toBe(116));
  it('rechaza cantidades inválidas', () => expect(() => servicio.total(50, 0)).toThrow());
});
