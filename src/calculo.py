def calcular_total_productos(productos):
    """Calcula el total de productos y el precio total"""
    if not productos:
        return 0, 0.0
    
    total_cantidad = sum(producto['cantidad'] for producto in productos)
    total_precio = sum(producto['precio'] * producto['cantidad'] for producto in productos)
    
    return total_cantidad, total_precio

def aplicar_descuento(total, porcentaje_descuento):
    """Aplica un descuento al total"""
    if porcentaje_descuento < 0 or porcentaje_descuento > 100:
        raise ValueError("El porcentaje de descuento debe estar entre 0 y 100")
    
    return total * (1 - porcentaje_descuento / 100)

def calcular_impuestos(total, tasa_impuestos=0.16):
    """Calcula impuestos sobre el total"""
    if tasa_impuestos < 0:
        raise ValueError("La tasa de impuestos no puede ser negativa")
    
    return total * tasa_impuestos