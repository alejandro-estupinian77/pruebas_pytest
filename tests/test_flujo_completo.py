import pytest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from calculo import calcular_total_productos, aplicar_descuento, calcular_impuestos
from validacion import validar_pedido_completo
from accion import procesar_pago, generar_factura, actualizar_stock

class TestFlujoCompleto:
    
    def test_flujo_completo_pedido_exitoso(self):
        """Prueba del flujo completo de un pedido exitoso"""
        # 1. Datos iniciales
        productos = [
            {'nombre': 'Laptop', 'precio': 1200.0, 'cantidad': 1},
            {'nombre': 'Mouse', 'precio': 30.0, 'cantidad': 2}
        ]
        
        stock_disponible = {'Laptop': 3, 'Mouse': 15}
        metodo_pago = 'tarjeta'
        descuento = 15  # 15%
        
        # 2. Validación
        es_valido, mensaje_validacion = validar_pedido_completo(productos, stock_disponible)
        assert es_valido == True
        assert mensaje_validacion == "Pedido válido"
        
        # 3. Cálculos
        total_cantidad, subtotal = calcular_total_productos(productos)
        assert total_cantidad == 3
        assert subtotal == 1260.0  # 1200 + (30*2)
        
        subtotal_con_descuento = aplicar_descuento(subtotal, descuento)
        assert subtotal_con_descuento == pytest.approx(1071.0, abs=0.01)  # Usamos approx para comparación
        
        impuestos = calcular_impuestos(subtotal_con_descuento)
        assert impuestos == pytest.approx(171.36, abs=0.01)  # 1071 * 0.16
        
        total_final = subtotal_con_descuento + impuestos
        assert total_final == pytest.approx(1242.36, abs=0.01)
        
        # 4. Acciones
        resultado_pago = procesar_pago(total_final, metodo_pago)
        assert "procesado" in resultado_pago
        assert "1242.36" in resultado_pago
        
        factura = generar_factura(productos, subtotal, 189.0, impuestos, total_final)
        
        stock_actualizado = actualizar_stock(productos, stock_disponible)
        
        # 5. Verificaciones finales
        assert factura['resumen']['total_final'] == pytest.approx(total_final, abs=0.01)
        assert stock_actualizado['Laptop'] == 2  # 3 - 1
        assert stock_actualizado['Mouse'] == 13  # 15 - 2