"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                  ALGORITMO HÚNGARO (MÉTODO DE ASIGNACIÓN)                   ║
║                                                                              ║
║  Descripción: Implementación del Algoritmo Húngaro (Kuhn-Munkres) para      ║
║               resolver problemas de asignación óptima. Encuentra la         ║
║               asignación de costo mínimo en problemas de emparejamiento     ║
║               bipartito con restricción 1-a-1.                               ║
║                                                                              ║
║  Complejidad: O(n³) donde n es el tamaño de la matriz cuadrada             ║
║  Tipo: Algoritmo exacto (garantiza solución óptima)                         ║
║                                                                              ║
║  Aplicaciones: Asignación de trabajadores a tareas, distribución de         ║
║                recursos, scheduling, emparejamiento óptimo, etc.             ║
║                                                                              ║
║  Autor: Sistema de Optimización Logística Avanzada (SOLA)                   ║
║  Versión: 2.1.0                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

from munkres import Munkres


class Hungaro_Asignacion:
    """
    Implementación del Algoritmo Húngaro para problemas de asignación óptima.
    
    El Algoritmo Húngaro (también conocido como método de Kuhn-Munkres) resuelve
    el problema de asignación: dado un conjunto de trabajadores y un conjunto de
    tareas, con costos asociados para cada par trabajador-tarea, encuentra la
    asignación que minimiza el costo total, asignando exactamente una tarea a
    cada trabajador (relación 1-a-1).
    
    Características principales:
    - Garantiza la solución óptima global (no es heurística)
    - Requiere matriz cuadrada (se ajusta automáticamente si es rectangular)
    - Complejidad polinomial O(n³)
    - Basado en teoría de grafos bipartitos
    
    Diferencias con Vogel:
    - Vogel: Problema de transporte (m-a-n), permite múltiples asignaciones
    - Húngaro: Problema de asignación (1-a-1), una tarea por recurso
    
    Atributos:
        matriz (list): Matriz de costos [recursos x tareas]
        asignacion_optima (list): Lista de pares (recurso, tarea) óptimos
        costo_total (float): Costo total de la asignación óptima
    
    Ejemplo de uso:
        >>> matriz_costos = [[10, 15, 20], [12, 18, 14], [8, 10, 12]]
        >>> hungaro = Hungaro_Asignacion(matriz_costos)
        >>> hungaro.aplicar_metodo_hungaro()
        >>> print(f"Costo total: {hungaro.costo_total}")
        >>> print(f"Asignaciones: {hungaro.asignacion_optima}")
    """
    
    def __init__(self, matriz):
        """
        Constructor de la clase Hungaro_Asignacion.
        
        Args:
            matriz (list): Matriz bidimensional de costos de asignación.
                          Puede ser rectangular (se ajustará automáticamente).
        
        Nota:
            Si la matriz es rectangular (m×n donde m≠n), se convertirá
            automáticamente en cuadrada agregando filas o columnas con costo 0.
        """
        # Matriz de costos de asignación (puede ser modificada para hacerla cuadrada)
        self.matriz = matriz
        
        # Lista de asignaciones óptimas: [(recurso_idx, tarea_idx), ...]
        # Los índices están en base-1 para facilitar interpretación
        self.asignacion_optima = []
        
        # Costo total acumulado de todas las asignaciones óptimas
        self.costo_total = 0

    def verificar_tamaño_matriz(self):
        """
        Verifica y ajusta la matriz para que sea cuadrada (requisito del algoritmo).
        
        El Algoritmo Húngaro requiere una matriz cuadrada (n×n). Si la matriz
        de entrada es rectangular, este método la convierte en cuadrada agregando:
        - Columnas ficticias (costo 0) si hay más filas que columnas
        - Filas ficticias (costo 0) si hay más columnas que filas
        
        Las filas/columnas ficticias representan "tareas/recursos dummy" que
        absorben los recursos/tareas no asignados sin costo adicional.
        
        Modifica:
            self.matriz: Agrega filas o columnas según sea necesario
        
        Ejemplo:
            Matriz 2×3:              Matriz 3×3 ajustada:
            [[10, 15, 20],     →     [[10, 15, 20],
             [12, 18, 14]]            [12, 18, 14],
                                      [ 0,  0,  0]]  ← Fila ficticia
        """
        
        # Obtener dimensiones actuales de la matriz
        num_filas = len(self.matriz)
        num_columnas = len(self.matriz[0]) if num_filas > 0 else 0
        
        # Calcular diferencia entre filas y columnas
        diferencia_dimensional = num_filas - num_columnas
        
        # ═══════════════════════════════════════════════════════════════
        # CASO 1: Más filas que columnas (agregar columnas ficticias)
        # ═══════════════════════════════════════════════════════════════
        if diferencia_dimensional > 0:
            print(f"\n🔧 AJUSTE DE MATRIZ PARA MÉTODO HÚNGARO:")
            print(f"   Matriz rectangular detectada: {num_filas} filas × {num_columnas} columnas")
            print(f"   Agregando {diferencia_dimensional} columna(s) ficticia(s) con costo 0...")
            
            # Agregar columnas de costo 0 a cada fila existente
            for fila in self.matriz:
                for _ in range(diferencia_dimensional):
                    fila.append(0)  # Columna ficticia con costo 0
            
            print(f"   ✅ Matriz ajustada a {num_filas}×{num_filas} (cuadrada)\n")
        
        # ═══════════════════════════════════════════════════════════════
        # CASO 2: Más columnas que filas (agregar filas ficticias)
        # ═══════════════════════════════════════════════════════════════
        elif diferencia_dimensional < 0:
            filas_a_agregar = -diferencia_dimensional  # Convertir a positivo
            
            print(f"\n🔧 AJUSTE DE MATRIZ PARA MÉTODO HÚNGARO:")
            print(f"   Matriz rectangular detectada: {num_filas} filas × {num_columnas} columnas")
            print(f"   Agregando {filas_a_agregar} fila(s) ficticia(s) con costo 0...")
            
            # Crear y agregar filas completas de costo 0
            for _ in range(filas_a_agregar):
                fila_ficticia = [0] * num_columnas
                self.matriz.append(fila_ficticia)
            
            print(f"   ✅ Matriz ajustada a {num_columnas}×{num_columnas} (cuadrada)\n")
        
        # ═══════════════════════════════════════════════════════════════
        # CASO 3: Matriz ya es cuadrada (no requiere ajustes)
        # ═══════════════════════════════════════════════════════════════
        else:
            print(f"\n✅ Matriz ya es cuadrada ({num_filas}×{num_columnas})")
            print(f"   No se requieren ajustes para el Método Húngaro.\n")

    def aplicar_metodo_hungaro(self):
        """
        Ejecuta el Algoritmo Húngaro para encontrar la asignación óptima.
        
        Este método:
        1. Verifica y ajusta la matriz para que sea cuadrada
        2. Aplica el algoritmo de Munkres (implementación del Húngaro)
        3. Extrae las asignaciones óptimas y calcula el costo total
        
        El algoritmo de Munkres funciona mediante:
        - Reducción de filas y columnas
        - Marcado de ceros independientes
        - Ajuste iterativo hasta encontrar asignación completa
        
        Modifica:
            self.asignacion_optima: Lista de pares (recurso, tarea) óptimos
            self.costo_total: Costo total de la solución óptima
        
        Complejidad: O(n³) donde n es el tamaño de la matriz cuadrada
        
        Raises:
            Exception: Si hay problemas con la librería munkres
        """
        
        # ═══════════════════════════════════════════════════════════════
        # PASO 1: Preparación de la matriz (asegurar que sea cuadrada)
        # ═══════════════════════════════════════════════════════════════
        self.verificar_tamaño_matriz()
        
        # ═══════════════════════════════════════════════════════════════
        # PASO 2: Aplicar el algoritmo de Munkres (Húngaro)
        # ═══════════════════════════════════════════════════════════════
        
        print(f"🔄 Ejecutando Algoritmo Húngaro (Munkres)...")
        print(f"   Buscando asignación óptima para matriz {len(self.matriz)}×{len(self.matriz)}...")
        
        # Crear instancia del algoritmo de Munkres
        algoritmo_munkres = Munkres()
        
        # Ejecutar el algoritmo sobre la matriz de costos
        # Retorna una lista de tuplas (fila, columna) representando la asignación óptima
        asignaciones_indices = algoritmo_munkres.compute(self.matriz)
        
        # ═══════════════════════════════════════════════════════════════
        # PASO 3: Procesar resultados y calcular costo total
        # ═══════════════════════════════════════════════════════════════
        
        lista_asignaciones = []
        costo_acumulado = 0
        
        print(f"\n📊 Procesando asignaciones óptimas encontradas...")
        
        # Iterar sobre cada asignación encontrada por el algoritmo
        for indice_fila, indice_columna in asignaciones_indices:
            # Obtener el costo de esta asignación específica
            costo_asignacion = self.matriz[indice_fila][indice_columna]
            
            # Almacenar la asignación (convertir a base-1 para legibilidad)
            # Base-1 significa: Recurso 1, Recurso 2, etc. (en lugar de 0, 1, ...)
            lista_asignaciones.append((indice_fila + 1, indice_columna + 1))
            
            # Acumular el costo total
            costo_acumulado += costo_asignacion
        
        # ═══════════════════════════════════════════════════════════════
        # PASO 4: Almacenar resultados finales
        # ═══════════════════════════════════════════════════════════════
        
        self.asignacion_optima = lista_asignaciones
        self.costo_total = costo_acumulado
        
        print(f"✅ Algoritmo completado exitosamente.")
        print(f"   Total de asignaciones: {len(lista_asignaciones)}")
        print(f"   Costo total óptimo: ${costo_acumulado:,.2f}\n")
    
    def mostrar_resultado(self):
        """
        Ejecuta el algoritmo y muestra los resultados en consola de forma estructurada.
        
        Este método es útil para debugging y visualización rápida de resultados.
        Primero ejecuta aplicar_metodo_hungaro() y luego imprime las asignaciones
        y el costo total en un formato legible y profesional.
        
        Formato de salida:
            ═══════════════════════════════════════════════
            RESULTADOS DEL MÉTODO HÚNGARO
            ═══════════════════════════════════════════════
            💰 Costo Total Óptimo: $XXX
            
            📋 Asignaciones Óptimas:
            ───────────────────────────────────────────────
              • Recurso X → Tarea Y (Costo: $ZZ)
              ...
        """
        # Ejecutar el algoritmo si aún no se ha ejecutado
        self.aplicar_metodo_hungaro()
        
        # Mostrar resultados formateados
        print(f"{'═'*60}")
        print(f"  RESULTADOS DEL MÉTODO HÚNGARO (ASIGNACIÓN ÓPTIMA)")
        print(f"{'═'*60}")
        print(f"  💰 Costo Total Óptimo: ${self.costo_total:,.2f}\n")
        print(f"  📋 Asignaciones Óptimas (1-a-1):")
        print(f"{'─'*60}")
        
        # Mostrar cada asignación con su costo individual
        for asignacion in self.asignacion_optima:
            recurso_idx, tarea_idx = asignacion
            
            # Obtener el costo de esta asignación (convertir de base-1 a base-0)
            costo_individual = self.matriz[recurso_idx - 1][tarea_idx - 1]
            
            # Mostrar la asignación
            if costo_individual == 0:
                # Asignación ficticia (no tiene costo real)
                print(f"    • Recurso {recurso_idx} → Tarea {tarea_idx} [FICTICIO]")
            else:
                # Asignación real con costo
                print(f"    • Recurso {recurso_idx} → Tarea {tarea_idx} (Costo: ${costo_individual:,.2f})")
        
        print(f"{'═'*60}\n")