def validar_producto(producto):
    """Valida que un producto tenga la estructura correcta"""
    if not isinstance(producto, dict):
        return False, "El producto debe ser un diccionario"
    
    required_fields = ['nombre', 'precio', 'cantidad']
    for field in required_fields:
        if field not in producto:
            return False, f"Campo requerido faltante: {field}"
    
    if not isinstance(producto['nombre'], str) or not producto['nombre'].strip():
        return False, "El nombre debe ser un string no vacío"
    
    if producto['precio'] <= 0:
        return False, "El precio debe ser mayor a 0"
    
    if producto['cantidad'] <= 0:
        return False, "La cantidad debe ser mayor a 0"
    
    return True, "Producto válido"

def validar_stock(producto, stock_disponible):
    """Valida si hay suficiente stock para el producto"""
    if producto['cantidad'] > stock_disponible:
        return False, f"Stock insuficiente. Disponible: {stock_disponible}, Solicitado: {producto['cantidad']}"
    
    return True, "Stock suficiente"

def validar_pedido_completo(productos, stock_disponible):
    """Valida todo el pedido"""
    if not productos:
        return False, "El pedido no puede estar vacío"
    
    for producto in productos:
        es_valido, mensaje = validar_producto(producto)
        if not es_valido:
            return False, mensaje
        
        # Simulamos stock disponible (en un caso real vendría de BD)
        stock_prod = stock_disponible.get(producto['nombre'], 0)
        stock_ok, mensaje_stock = validar_stock(producto, stock_prod)
        if not stock_ok:
            return False, mensaje_stock
    
    return True, "Pedido válido"