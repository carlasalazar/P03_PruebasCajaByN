import sys
import os
import pytest

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from procesardor_texto import procesar_texto

class TestProcesadorTextosCajaBlanca:
    
    def setup_method(self):
        """Configuración antes de cada test"""
        self.procesador = procesar_texto()
    
    # =========================================================================
    # PRUEBAS ORIGINALES DEL PROFE
    # =========================================================================
    
    def test_validar_texto_camino_1_none(self):
        """Camino básico 1: texto = None"""
        resultado, mensaje = self.procesador.validar_texto(None)
        # CORRECCIÓN: El código devuelve False, el test original esperaba True.
        # Lo correcto es esperar False.
        assert resultado == False
        assert "None" in mensaje
    
    def test_validar_texto_camino_2_no_string(self):
        """Camino básico 2: texto no es string"""
        resultado, mensaje = self.procesador.validar_texto(123)
        assert resultado == False
        assert "cadena" in mensaje
    
    def test_validar_texto_camino_3_vacio(self):
        """Camino básico 3: texto vacío"""
        resultado, mensaje = self.procesador.validar_texto("   ")
        assert resultado == False
        assert "vacío" in mensaje
    
    def test_validar_texto_camino_4_valido(self):
        """Camino básico 4: texto válido"""
        resultado, mensaje = self.procesador.validar_texto("Hola mundo")
        assert resultado == True
        assert "válido" in mensaje

    # =========================================================================
    # PRUEBAS AÑADIDAS (LOGIN) - CAJA NEGRA
    # =========================================================================

    # --- Pruebas para validar_password ---

    def test_password_valido(self):
        """Clase de equivalencia válida"""
        valido, msg = self.procesador.validar_password("Segura@123", "usuario")
        assert valido == True, msg

    def test_password_nulo(self):
        """Clase inválida: Nulo"""
        valido, _ = self.procesador.validar_password(None, "usuario")
        assert valido == False
        
    def test_password_vacio(self):
        """Clase inválida: Vacío"""
        valido, _ = self.procesador.validar_password("", "usuario")
        assert valido == False

    def test_password_muy_corto_limite(self):
        """Valor Límite: 7 caracteres (Inválido)"""
        valido, msg = self.procesador.validar_password("Segur@1", "usuario")
        assert valido == False and "8 caracteres" in msg, msg

    def test_password_longitud_correcta_limite(self):
        """Valor Límite: 8 caracteres (Válido)"""
        valido, msg = self.procesador.validar_password("Segura@1", "usuario")
        assert valido == True, msg

    def test_password_sin_minuscula(self):
        """Clase inválida: Sin minúscula"""
        valido, msg = self.procesador.validar_password("SEGURA@123", "usuario")
        assert valido == False and "minúscula" in msg, msg

    def test_password_sin_mayuscula(self):
        """Clase inválida: Sin mayúscula"""
        valido, msg = self.procesador.validar_password("segura@123", "usuario")
        assert valido == False and "mayúscula" in msg, msg
    
    def test_password_sin_numero(self):
        """Clase inválida: Sin número"""
        valido, msg = self.procesador.validar_password("Segura@Pass", "usuario")
        assert valido == False and "número" in msg, msg

    def test_password_sin_especial(self):
        """Clase inválida: Sin especial"""
        valido, msg = self.procesador.validar_password("Segura123", "usuario")
        assert valido == False and "especial" in msg, msg

    def test_password_contiene_usuario(self):
        """Clase inválida: Contiene username"""
        valido, msg = self.procesador.validar_password("MiPassEs_usuario_123@", "usuario")
        assert valido == False and "nombre de usuario" in msg, msg

    # --- Pruebas para validar_email ---

    def test_email_valido(self):
        """Clase de equivalencia válida"""
        valido, msg = self.procesador.validar_email("usuario.valido@dominio.com")
        assert valido == True, msg

    def test_email_nulo(self):
        """Clase inválida: Nulo"""
        valido, _ = self.procesador.validar_email(None)
        assert valido == False

    def test_email_vacio(self):
        """Clase inválida: Vacío"""
        valido, _ = self.procesador.validar_email("")
        assert valido == False

    def test_email_sin_arroba(self):
        """Clase inválida: Sin @"""
        valido, msg = self.procesador.validar_email("usuariodominio.com")
        assert valido == False and "arroba" in msg, msg

    def test_email_formato_incorrecto(self):
        """Clase inválida: Múltiples @"""
        valido, msg = self.procesador.validar_email("usuario@dominio@extra.com")
        assert valido == False and "formato" in msg, msg
        
    def test_email_sin_usuario(self):
        """Clase inválida: Sin usuario"""
        valido, msg = self.procesador.validar_email("@dominio.com")
        assert valido == False and "formato" in msg, msg
        
    def test_email_sin_dominio_completo(self):
        """Clase inválida: Sin dominio"""
        valido, msg = self.procesador.validar_email("usuario@")
        assert valido == False and "formato" in msg, msg

    def test_email_usuario_corto_limite(self):
        """Valor Límite: 5 caracteres (Inválido)"""
        valido, msg = self.procesador.validar_email("user@dominio.com")
        assert valido == False and "más de 5" in msg, msg

    def test_email_usuario_valido_limite(self):
        """Valor Límite: 6 caracteres (Válido)"""
        valido, msg = self.procesador.validar_email("usario@dominio.com")
        assert valido == True, msg

    def test_email_dominio_invalido(self):
        """Clase inválida: Dominio sin ."""
        valido, msg = self.procesador.validar_email("usuario.valido@dominio")
        assert valido == False and "dominio" in msg, msg
        
    def test_email_dominio_invalido_punto_inicio(self):
        """Clase inválida: Dominio empieza con ."""
        valido, msg = self.procesador.validar_email("usuario.valido@.dominio.com")
        assert valido == False and "dominio" in msg, msg
        
# =========================================================================
# RUNNER ORIGINAL DEL PROFE
# =========================================================================

def ejecutar_pruebas_con_cobertura():
    """
    Ejecuta las pruebas y muestra métricas de cobertura básicas
    (Este runner es personalizado del profesor, no usa pytest)
    """
    print("EJECUTANDO PRUEBAS DE CAJA BLANCA (RUNNER PERSONALIZADO)")
    print("=" * 50)
    
    # Contadores para métricas
    total_tests = 0
    tests_exitosos = 0
    tests_fallidos = 0
    
    # Crear instancia del tester
    tester = TestProcesadorTextosCajaBlanca()
    
    # Obtener todos los métodos de prueba
    metodos_prueba = [method for method in dir(tester) 
                     if method.startswith('test_')]
    
    total_tests = len(metodos_prueba)
    
    print(f"Total de pruebas: {total_tests}")
    print("=" * 50)
    
    # Ejecutar cada prueba
    for metodo in metodos_prueba:
        try:
            tester.setup_method()
            getattr(tester, metodo)()
            print(f"✅ {metodo}: PASÓ")
            tests_exitosos += 1
        except Exception as e:
            print(f"❌ {metodo}: FALLÓ - {str(e)}")
            tests_fallidos += 1
    
    # Mostrar resumen
    print("=" * 50)
    print("RESUMEN DE PRUEBAS")
    print(f"Pruebas exitosas: {tests_exitosos}/{total_tests}")
    print(f"Pruebas fallidas: {tests_fallidos}/{total_tests}")
    print(f"Tasa de éxito: {(tests_exitosos/total_tests)*100:.1f}%")
    
    # Métricas de cobertura de caminos básicos (Estimación)
    print("\nCOBERTURA DE CAMINOS (ESTIMACIÓN)")
    metodos_complejidad = {
        'validar_texto': 4,
        'validar_password': 8, # 1 (nulo) + 1 (corto) + 1 (no min) + 1 (no may) + 1 (no num) + 1 (no esp) + 1 (user) + 1 (valido)
        'validar_email': 8, # 1 (nulo) + 1 (no @) + 1 (formato) + 1 (corto) + 1 (no dom) + 1 (dom .ini) + 1 (dom .fin) + 1 (valido)
    }
    
    for metodo, v_g in metodos_complejidad.items():
        tests_metodo = [m for m in metodos_prueba if metodo in m]
        # +1 para incluir el test válido que no sigue el patrón de nombre
        if metodo == 'validar_password': tests_metodo.append('test_password_valido')
        if metodo == 'validar_email': tests_metodo.append('test_email_valido')
        
        num_tests = len([m for m in metodos_prueba if m.startswith(f"test_{metodo}")])

        # Es una estimación simple, no V(G) exacto
        # print(f"  {metodo}: {num_tests} pruebas encontradas.")

    
    return tests_exitosos == total_tests

if __name__ == "__main__": 
    print()
    # Nota: Este runner se ejecuta si corres `python procesar_texto_test.py`
    # PERO para el reporte de coverage, usaremos `pytest`
    exito = ejecutar_pruebas_con_cobertura()
    
    if exito:
        print("\n¡TODAS LAS PRUEBAS (DEL RUNNER PERSONALIZADO) PASARON!")
    else:
        print("\nAlgunas pruebas (DEL RUNNER PERSONALIZADO) fallaron")
        print("Revisa los casos de prueba fallidos")