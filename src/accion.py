def procesar_pago(total, metodo_pago):
    """Simula el procesamiento de un pago"""
    metodos_validos = ['tarjeta', 'efectivo', 'transferencia']
    
    if metodo_pago not in metodos_validos:
        raise ValueError(f"Método de pago no válido. Use: {metodos_validos}")
    
    # Simulamos diferentes comportamientos según el método de pago
    if metodo_pago == 'tarjeta':
        return f"Pago con tarjeta procesado: ${total:.2f}"
    elif metodo_pago == 'efectivo':
        return f"Pago en efectivo recibido: ${total:.2f}"
    else:  # transferencia
        return f"Transferencia procesada: ${total:.2f}"

def generar_factura(productos, total, descuento, impuestos, total_final):
    """Genera una factura del pedido"""
    factura = {
        'productos': productos,
        'resumen': {
            'subtotal': total,
            'descuento_aplicado': descuento,
            'impuestos': impuestos,
            'total_final': total_final
        },
        'detalle_productos': []
    }
    
    for producto in productos:
        factura['detalle_productos'].append({
            'nombre': producto['nombre'],
            'cantidad': producto['cantidad'],
            'precio_unitario': producto['precio'],
            'total_producto': producto['precio'] * producto['cantidad']
        })
    
    return factura

def actualizar_stock(productos, stock_disponible):
    """Actualiza el stock después de un pedido exitoso"""
    stock_actualizado = stock_disponible.copy()
    
    for producto in productos:
        nombre = producto['nombre']
        cantidad = producto['cantidad']
        
        if nombre in stock_actualizado:
            stock_actualizado[nombre] -= cantidad
    
    return stock_actualizado