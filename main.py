import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from calculo import calcular_total_productos, aplicar_descuento, calcular_impuestos
from validacion import validar_pedido_completo
from accion import procesar_pago, generar_factura, actualizar_stock

def procesar_pedido(productos, stock_disponible, metodo_pago, descuento=0):
    """
    Función principal que orquesta el flujo completo del pedido
    """
    print("=== INICIANDO PROCESAMIENTO DE PEDIDO ===")
    
    # 1. Validación
    print("1. Validando pedido...")
    es_valido, mensaje = validar_pedido_completo(productos, stock_disponible)
    if not es_valido:
        print(f"❌ Error en validación: {mensaje}")
        return None
    
    print("✅ Pedido válido")
    
    # 2. Cálculos
    print("2. Realizando cálculos...")
    total_cantidad, subtotal = calcular_total_productos(productos)
    subtotal_con_descuento = aplicar_descuento(subtotal, descuento)
    impuestos = calcular_impuestos(subtotal_con_descuento)
    total_final = subtotal_con_descuento + impuestos
    
    print(f"   - Subtotal: ${subtotal:.2f}")
    print(f"   - Descuento ({descuento}%): ${subtotal - subtotal_con_descuento:.2f}")
    print(f"   - Impuestos: ${impuestos:.2f}")
    print(f"   - Total final: ${total_final:.2f}")
    
    # 3. Acciones
    print("3. Ejecutando acciones...")
    resultado_pago = procesar_pago(total_final, metodo_pago)
    print(f"   - {resultado_pago}")
    
    factura = generar_factura(productos, subtotal, subtotal - subtotal_con_descuento, impuestos, total_final)
    
    stock_actualizado = actualizar_stock(productos, stock_disponible)
    
    print("4. Actualizando stock...")
    for producto, cantidad in stock_actualizado.items():
        print(f"   - {producto}: {cantidad} unidades")
    
    print("✅ Pedido procesado exitosamente!")
    return factura

if __name__ == "__main__":
    # Ejemplo de uso
    productos_ejemplo = [
        {'nombre': 'Laptop', 'precio': 1200.0, 'cantidad': 1},
        {'nombre': 'Mouse', 'precio': 30.0, 'cantidad': 2}
    ]
    
    stock_ejemplo = {'Laptop': 5, 'Mouse': 10}
    
    factura = procesar_pedido(
        productos=productos_ejemplo,
        stock_disponible=stock_ejemplo,
        metodo_pago='tarjeta',
        descuento=10
    )
    
    if factura:
        print("\n📄 FACTURA GENERADA:")
        print(factura)