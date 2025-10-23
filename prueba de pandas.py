# prueba_instalacion.py
import sys

print("=== VERIFICACIÓN DE INSTALACIÓN ===")
print(f"Python ejecutable: {sys.executable}")
print(f"Ruta de Python: {sys.prefix}")

try:
    import pandas as pd
    print(f"✅ Pandas instalado - Versión: {pd.__version__}")
except ImportError as e:
    print(f"❌ Pandas NO instalado: {e}")

try:
    import openpyxl
    print("✅ Openpyxl instalado")
except ImportError as e:
    print(f"❌ Openpyxl NO instalado: {e}")

# Probar funcionalidades básicas
try:
    # Crear un DataFrame simple
    df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
    print("✅ Funcionalidad básica de Pandas OK")
except Exception as e:
    print(f"❌ Error en funcionalidad: {e}")