import { TestBed } from '@angular/core/testing';
import { describe, it, expect } from 'vitest';
import { App } from './app';
describe('App', () => {
  it('calcula el total cuando se pulsa el botón', async () => {
    await TestBed.configureTestingModule({imports:[App]}).compileComponents();
    const fixture = TestBed.createComponent(App);
    fixture.detectChanges();
    fixture.nativeElement.querySelector('button').click();
    fixture.detectChanges();
    expect(fixture.componentInstance.total()).toBe(116);
    expect(fixture.nativeElement.querySelector('.total').textContent).toContain('116.00');
  });
});
