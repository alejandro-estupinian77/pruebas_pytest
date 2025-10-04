import pytest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from calculo import calcular_total_productos, aplicar_descuento, calcular_impuestos
from validacion import validar_producto, validar_stock
from accion import procesar_pago, generar_factura

class TestPruebasUnitarias:
    
    def test_calcular_total_productos(self):
        productos = [
            {'nombre': 'Producto A', 'precio': 10.0, 'cantidad': 2},
            {'nombre': 'Producto B', 'precio': 5.0, 'cantidad': 3}
        ]
        
        total_cantidad, total_precio = calcular_total_productos(productos)
        
        assert total_cantidad == 5
        assert total_precio == 35.0
    
    def test_calcular_total_productos_vacio(self):
        total_cantidad, total_precio = calcular_total_productos([])
        
        assert total_cantidad == 0
        assert total_precio == 0.0
    
    def test_aplicar_descuento_valido(self):
        resultado = aplicar_descuento(100.0, 10)
        assert resultado == 90.0
    
    def test_aplicar_descuento_invalido(self):
        with pytest.raises(ValueError):
            aplicar_descuento(100.0, 150)
    
    def test_validar_producto_correcto(self):
        producto = {'nombre': 'Producto A', 'precio': 10.0, 'cantidad': 2}
        es_valido, mensaje = validar_producto(producto)
        
        assert es_valido == True
        assert mensaje == "Producto válido"
    
    def test_validar_producto_invalido(self):
        producto = {'nombre': '', 'precio': -10, 'cantidad': 0}
        es_valido, mensaje = validar_producto(producto)
        
        assert es_valido == False
    
    def test_procesar_pago_tarjeta(self):
        resultado = procesar_pago(100.0, 'tarjeta')
        assert "tarjeta" in resultado
        assert "100.00" in resultado