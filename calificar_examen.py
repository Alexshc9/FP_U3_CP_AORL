# ====================================================
# Nombre del algoritmo: Calificar Examen
# Autor: Alexis Omar Ramírez López
# Fecha: 22-oct-2025
# Descripción: algoritmo que automatiza la calificación de examenes con archivos de excel
# Versión: 1.0
# Entorno: Python
#=====================================================
import pandas as pd

def cargar_datos():
    """
    Carga los archivos de respuestas de estudiantes y respuestas correctas
    desde sus respectivos formatos (CSV y Excel)
    """
    print("Cargando archivos de datos...")
    
    # Cargar respuestas de estudiantes desde CSV
    df_estudiantes = pd.read_csv("respuestas_estudiantes.csv")
    print(f"✓ Cargadas respuestas de {len(df_estudiantes)} estudiantes")
    
    # Cargar respuestas correctas desde Excel
    df_correctas = pd.read_excel("respuestas_correctas.xlsx")
    print(f"✓ Cargadas {len(df_correctas)} preguntas con sus respuestas correctas")
    
    return df_estudiantes, df_correctas

def crear_diccionario_respuestas(df_correctas):
    """
    Crea un diccionario que mapea cada pregunta con su respuesta correcta
    """
    print("\nCreando diccionario de respuestas correctas...")
    
    clave_respuestas = {}
    for i in range(df_correctas.shape[0]):
        # Extraer pregunta y respuesta correcta
        pregunta = df_correctas['Pregunta'].iloc[i]
        respuesta = df_correctas['Respuesta'].iloc[i]
        
        # Almacenar en el diccionario
        clave_respuestas[pregunta] = respuesta
        print(f"  {pregunta}: {respuesta}")
    
    return clave_respuestas

def calcular_puntuaciones(df_estudiantes, clave_respuestas):
    """
    Calcula la puntuación de cada estudiante comparando sus respuestas
    con las respuestas correctas
    """
    print("\nCalculando puntuaciones...")
    
    # Inicializar columna de puntuación en cero
    df_estudiantes['Puntuación'] = 0
    
    # Obtener lista de preguntas a evaluar
    preguntas = list(clave_respuestas.keys())
    
    # Calcular puntuación para cada pregunta
    for pregunta in preguntas:
        respuesta_correcta = clave_respuestas[pregunta]
        
        # Comparar respuestas y sumar 1 punto por cada respuesta correcta
        respuestas_correctas = (df_estudiantes[pregunta] == respuesta_correcta).astype(int)
        df_estudiantes['Puntuación'] += respuestas_correctas
        
        print(f"  Procesada {pregunta} - Respuesta correcta: {respuesta_correcta}")
    
    return df_estudiantes, preguntas

def generar_reporte_detallado(df_estudiantes, preguntas, clave_respuestas):
    """
    Genera un reporte detallado marcando las respuestas incorrectas con 'X'
    """
    print("\nGenerando reporte detallado...")
    
    # Crear copia del DataFrame para el reporte detallado
    df_detalle = df_estudiantes.copy()
    
    # Marcar respuestas incorrectas añadiendo 'X'
    for pregunta in preguntas:
        df_detalle[pregunta] = df_detalle[pregunta].where(
            df_detalle[pregunta] == clave_respuestas[pregunta],
            df_detalle[pregunta] + 'X'  # Marcar incorrectas con 'X'
        )
    
    # Ordenar por puntuación descendente
    df_detalle = df_detalle.sort_values('Puntuación', ascending=False)
    
    return df_detalle

def mostrar_resultados(df_estudiantes, df_detalle):
    """
    Muestra los resultados en formato tabular
    """
    print("\n" + "="*50)
    print("REPORTE DETALLADO DE CALIFICACIONES")
    print("="*50)
    print("Leyenda: RespuestaX = Incorrecta")
    print(df_detalle.to_string(index=False))
    
    print("\n" + "="*40)
    print("RESULTADOS RESUMIDOS")
    print("="*40)
    resultados_resumidos = df_estudiantes[['Nombre', 'Puntuación']].sort_values('Puntuación', ascending=False)
    print(resultados_resumidos.to_string(index=False))
    
    # Mostrar estadísticas generales
    print("\n" + "="*30)
    print("ESTADÍSTICAS GENERALES")
    print("="*30)
    print(f"Total de estudiantes: {len(df_estudiantes)}")
    print(f"Puntuación máxima: {df_estudiantes['Puntuación'].max()}")
    print(f"Puntuación mínima: {df_estudiantes['Puntuación'].min()}")
    print(f"Puntuación promedio: {df_estudiantes['Puntuación'].mean():.2f}")
    print(f"Desviación estándar: {df_estudiantes['Puntuación'].std():.2f}")

def guardar_resultados(df_estudiantes, df_detalle):
    """
    Guarda los resultados en archivos CSV
    """
    print("\nGuardando resultados...")
    
    # Guardar resultados resumidos
    df_estudiantes[['Nombre', 'Puntuación']].sort_values('Puntuación', ascending=False).to_csv(
        "resultados_examen.csv", index=False
    )
    print("✓ Resultados guardados en 'resultados_examen.csv'")
    
    # Guardar reporte detallado
    df_detalle.to_csv("reporte_detallado_examen.csv", index=False)
    print("✓ Reporte detallado guardado en 'reporte_detallado_examen.csv'")

def main():
    """
    Función principal que coordina todo el proceso de calificación
    """
    print("INICIO DEL PROCESO DE CALIFICACIÓN AUTOMATIZADA")
    print("="*55)
    
    try:
        # 1. Cargar datos
        df_estudiantes, df_correctas = cargar_datos()
        
        # 2. Crear diccionario de respuestas correctas
        clave_respuestas = crear_diccionario_respuestas(df_correctas)
        
        # 3. Calcular puntuaciones
        df_estudiantes, preguntas = calcular_puntuaciones(df_estudiantes, clave_respuestas)
        
        # 4. Generar reporte detallado
        df_detalle = generar_reporte_detallado(df_estudiantes, preguntas, clave_respuestas)
        
        # 5. Mostrar resultados
        mostrar_resultados(df_estudiantes, df_detalle)
        
        # 6. Guardar resultados
        guardar_resultados(df_estudiantes, df_detalle)
        
        print("\n" + "="*55)
        print("PROCESO DE CALIFICACIÓN COMPLETADO EXITOSAMENTE")
        print("="*55)
        
    except FileNotFoundError as e:
        print(f"\n❌ Error: No se pudo encontrar el archivo: {e}")
        print("Asegúrate de que los archivos 'respuestas_estudiantes.csv' y 'respuestas_correctas.xlsx' estén en la misma carpeta")
    
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")

# Ejecutar el programa
if __name__ == "__main__":
    main()