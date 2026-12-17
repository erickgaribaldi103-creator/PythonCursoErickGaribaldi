package mx.axity.practica;
import java.math.BigDecimal;
import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.*;
import static org.mockito.Mockito.*;

class TiendaTest {
    @Test void calculaTotalConIva() {
        Catalogo catalogo = mock(Catalogo.class);
        when(catalogo.precioDe("cuaderno")).thenReturn(new BigDecimal("50"));
        assertThat(new Tienda(catalogo).totalConIva("cuaderno", 2))
            .isEqualByComparingTo("116.00");
        verify(catalogo).precioDe("cuaderno");
    }
    @Test void rechazaCantidadInvalida() {
        Catalogo catalogo = mock(Catalogo.class);
        assertThatIllegalArgumentException().isThrownBy(
            () -> new Tienda(catalogo).totalConIva("cuaderno", 0));
        verifyNoInteractions(catalogo);
    }
    @Test void rechazaProductoSinPrecio() {
        Catalogo catalogo = mock(Catalogo.class);
        assertThatIllegalArgumentException().isThrownBy(
            () -> new Tienda(catalogo).totalConIva("desconocido", 1));
    }
}
