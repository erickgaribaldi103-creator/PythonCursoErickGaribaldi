package mx.axity.practica;
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.Objects;

public class Tienda {
    private static final BigDecimal IVA = new BigDecimal("0.16");
    private final Catalogo catalogo;
    public Tienda(Catalogo catalogo) {
        this.catalogo = Objects.requireNonNull(catalogo);
    }
    public BigDecimal totalConIva(String producto, int cantidad) {
        if (cantidad <= 0) throw new IllegalArgumentException("Cantidad positiva requerida");
        BigDecimal precio = catalogo.precioDe(producto);
        if (precio == null || precio.signum() <= 0) {
            throw new IllegalArgumentException("Precio válido requerido");
        }
        return precio.multiply(BigDecimal.valueOf(cantidad))
                     .multiply(BigDecimal.ONE.add(IVA))
                     .setScale(2, RoundingMode.HALF_UP);
    }
}
