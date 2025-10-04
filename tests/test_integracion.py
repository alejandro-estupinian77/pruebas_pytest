import pytest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from calculo import calcular_total_productos, aplicar_descuento, calcular_impuestos
from validacion import validar_pedido_completo
from accion import generar_factura, actualizar_stock

class TestPruebasIntegracion:
    
    def test_integracion_calculo_validacion(self):
        """Integración entre cálculo y validación"""
        # Datos de prueba
        productos = [
            {'nombre': 'Laptop', 'precio': 1000.0, 'cantidad': 1},
            {'nombre': 'Mouse', 'precio': 25.0, 'cantidad': 2}
        ]
        
        stock = {'Laptop': 5, 'Mouse': 10}
        
        # Validar el pedido
        es_valido, mensaje = validar_pedido_completo(productos, stock)
        assert es_valido == True
        
        # Calcular totales
        total_cantidad, total_precio = calcular_total_productos(productos)
        assert total_cantidad == 3
        assert total_precio == 1050.0
    
    def test_integracion_calculo_accion(self):
        """Integración entre cálculo y acción"""
        productos = [
            {'nombre': 'Tablet', 'precio': 300.0, 'cantidad': 1}
        ]
        
        # Calcular
        _, subtotal = calcular_total_productos(productos)
        total_con_descuento = aplicar_descuento(subtotal, 10)
        impuestos = calcular_impuestos(total_con_descuento)
        total_final = total_con_descuento + impuestos
        
        # Generar factura
        factura = generar_factura(productos, subtotal, 30.0, impuestos, total_final)
        
        assert factura['resumen']['subtotal'] == 300.0
        assert factura['resumen']['total_final'] == total_final
    
    def test_integracion_validacion_accion(self):
        """Integración entre validación y acción"""
        productos = [
            {'nombre': 'Teclado', 'precio': 50.0, 'cantidad': 3}
        ]
        
        stock_inicial = {'Teclado': 5}
        
        # Validar
        es_valido, mensaje = validar_pedido_completo(productos, stock_inicial)
        assert es_valido == True
        
        # Actualizar stock
        stock_actualizado = actualizar_stock(productos, stock_inicial)
        
        assert stock_actualizado['Teclado'] == 2  # 5 - 3 = 2