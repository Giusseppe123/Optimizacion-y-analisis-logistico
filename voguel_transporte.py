"""
╔══════════════════════════════════════════════════════════════════════════════╗
║              ALGORITMO DE APROXIMACIÓN DE VOGEL (VAM)                        ║
║                                                                              ║
║  Descripción: Implementación del Método de Aproximación de Vogel para       ║
║               resolver problemas de transporte. Este es un método heurístico║
║               que genera soluciones iniciales de alta calidad minimizando   ║
║               el costo total de distribución.                                ║
║                                                                              ║
║  Complejidad: O(n²m) donde n=orígenes, m=destinos                           ║
║  Tipo: Heurística constructiva (greedy con penalizaciones)                  ║
║                                                                              ║
║  Autor: Sistema de Optimización Logística Avanzada (SOLA)                   ║
║  Versión: 2.1.0                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""


class Vogel_Transporte:
    """
    Implementación del Método de Aproximación de Vogel (VAM) para problemas de transporte.
    
    El método de Vogel es una heurística que busca minimizar el costo de oportunidad
    en cada iteración, seleccionando las rutas de distribución basándose en la diferencia
    entre el costo más bajo y el segundo más bajo (penalización).
    
    Ventajas del método:
    - Genera soluciones iniciales cercanas al óptimo
    - Más eficiente que el método de la esquina noroeste
    - Considera costos de oportunidad en cada decisión
    - Aplicable a problemas balanceados y desbalanceados
    
    Atributos:
        matriz (list): Matriz de costos de transporte [orígenes x destinos]
        origen (list): Vector de capacidades disponibles en cada origen
        destino (list): Vector de demandas requeridas en cada destino
        costo_vog (float): Costo total de la solución encontrada
        asig_vog (list): Lista de asignaciones óptimas [(coordenadas, cantidad)]
    
    Ejemplo de uso:
        >>> matriz_costos = [[10, 15, 20], [12, 18, 14]]
        >>> ofertas = [500, 700]
        >>> demandas = [400, 400, 400]
        >>> vogel = Vogel_Transporte(matriz_costos, ofertas, demandas)
        >>> vogel.resolver_vogel()
        >>> print(f"Costo total: {vogel.costo_vog}")
    """
    
    def __init__(self, matriz, origen, destino):
        """
        Constructor de la clase Vogel_Transporte.
        
        Args:
            matriz (list): Matriz bidimensional de costos de transporte
            origen (list): Lista de capacidades disponibles en cada origen
            destino (list): Lista de demandas requeridas en cada destino
        
        Nota:
            Los índices en las asignaciones se almacenan en base 1 (1-indexed)
            para facilitar la interpretación de resultados.
        """
        # Matriz de costos unitarios de transporte
        self.matriz = matriz
        
        # Capacidades disponibles en cada punto de origen
        self.origen = origen
        
        # Demandas requeridas en cada punto de destino
        self.destino = destino
        
        # Costo total acumulado de la solución (se calcula en resolver_vogel)
        self.costo_vog = 0
        
        # Lista de asignaciones: [((fila, columna), cantidad_transportada), ...]
        # Ejemplo: [((1, 2), 300), ((2, 1), 400)] significa:
        #   - Del origen 1 al destino 2: 300 unidades
        #   - Del origen 2 al destino 1: 400 unidades
        self.asig_vog = []
    
    def resolver_vogel(self):
        """
        Ejecuta el algoritmo de Vogel para encontrar una solución al problema de transporte.
        
        El algoritmo funciona en iteraciones, donde en cada una:
        1. Calcula penalizaciones para cada fila y columna
        2. Selecciona la fila/columna con mayor penalización
        3. Asigna la máxima cantidad posible a la celda de menor costo
        4. Actualiza ofertas, demandas y marca filas/columnas satisfechas
        
        La penalización es la diferencia entre el costo más bajo y el segundo más bajo,
        representando el "costo de oportunidad" de no elegir la mejor opción.
        
        Modifica:
            self.costo_vog: Actualiza con el costo total de la solución
            self.asig_vog: Llena con las asignaciones realizadas
        
        Complejidad temporal: O(n²m) en el peor caso
        """
        
        # ═══════════════════════════════════════════════════════════════
        # FASE 1: Inicialización de estructuras de datos
        # ═══════════════════════════════════════════════════════════════
        
        # Crear copias de trabajo para no modificar los datos originales
        oferta_restante = list(self.origen)
        demanda_restante = list(self.destino)
        
        # Marcadores para rastrear qué filas y columnas aún tienen capacidad/demanda
        filas_activas = [True] * len(oferta_restante)
        columnas_activas = [True] * len(demanda_restante)
        
        # Almacenamiento temporal de asignaciones y costo acumulado
        lista_asignaciones = []
        costo_acumulado = 0
        
        # ═══════════════════════════════════════════════════════════════
        # FASE 2: Iteración principal del algoritmo de Vogel
        # ═══════════════════════════════════════════════════════════════
        
        # Continuar mientras existan ofertas y demandas pendientes
        while sum(oferta_restante) > 0 and sum(demanda_restante) > 0:
            
            # ───────────────────────────────────────────────────────────
            # PASO 2.1: Cálculo de penalizaciones por FILAS
            # ───────────────────────────────────────────────────────────
            
            penalizacion_maxima = -1  # Rastrear la mayor penalización encontrada
            fila_seleccionada = -1
            columna_seleccionada = -1
            es_seleccion_por_fila = True
            
            # Analizar cada fila activa
            for indice_fila in range(len(oferta_restante)):
                if not filas_activas[indice_fila]:
                    continue  # Saltar filas ya satisfechas
                
                # Recopilar costos válidos (solo de columnas activas)
                costos_disponibles = []
                for indice_columna in range(len(demanda_restante)):
                    if columnas_activas[indice_columna]:
                        costos_disponibles.append(self.matriz[indice_fila][indice_columna])
                
                # Calcular penalización según cantidad de costos disponibles
                if len(costos_disponibles) >= 2:
                    # Caso normal: diferencia entre el 1º y 2º menor costo
                    costos_disponibles.sort()
                    penalizacion_actual = costos_disponibles[1] - costos_disponibles[0]
                elif len(costos_disponibles) == 1:
                    # Solo queda una opción: la penalización es el costo mismo
                    penalizacion_actual = costos_disponibles[0]
                else:
                    # No hay opciones válidas en esta fila
                    continue
                
                # Actualizar si encontramos una penalización mayor
                if penalizacion_actual > penalizacion_maxima:
                    penalizacion_maxima = penalizacion_actual
                    fila_seleccionada = indice_fila
                    es_seleccion_por_fila = True
            
            # ───────────────────────────────────────────────────────────
            # PASO 2.2: Cálculo de penalizaciones por COLUMNAS
            # ───────────────────────────────────────────────────────────
            
            # Analizar cada columna activa
            for indice_columna in range(len(demanda_restante)):
                if not columnas_activas[indice_columna]:
                    continue  # Saltar columnas ya satisfechas
                
                # Recopilar costos válidos (solo de filas activas)
                costos_disponibles = []
                for indice_fila in range(len(oferta_restante)):
                    if filas_activas[indice_fila]:
                        costos_disponibles.append(self.matriz[indice_fila][indice_columna])
                
                # Calcular penalización según cantidad de costos disponibles
                if len(costos_disponibles) >= 2:
                    costos_disponibles.sort()
                    penalizacion_actual = costos_disponibles[1] - costos_disponibles[0]
                elif len(costos_disponibles) == 1:
                    penalizacion_actual = costos_disponibles[0]
                else:
                    continue
                
                # Actualizar si encontramos una penalización mayor que la de filas
                if penalizacion_actual > penalizacion_maxima:
                    penalizacion_maxima = penalizacion_actual
                    columna_seleccionada = indice_columna
                    es_seleccion_por_fila = False
            
            # ───────────────────────────────────────────────────────────
            # PASO 2.3: Manejo de caso especial (sin penalizaciones)
            # ───────────────────────────────────────────────────────────
            
            # Si no se encontraron penalizaciones válidas, buscar el costo mínimo global
            if fila_seleccionada == -1 and columna_seleccionada == -1:
                costo_minimo_global = float('inf')
                for i in range(len(oferta_restante)):
                    for j in range(len(demanda_restante)):
                        if filas_activas[i] and columnas_activas[j]:
                            if self.matriz[i][j] < costo_minimo_global:
                                costo_minimo_global = self.matriz[i][j]
                                fila_seleccionada = i
                                columna_seleccionada = j
                es_seleccion_por_fila = True
            
            # ───────────────────────────────────────────────────────────
            # PASO 2.4: Selección de la celda de menor costo
            # ───────────────────────────────────────────────────────────
            
            fila_final = -1
            columna_final = -1
            
            if fila_seleccionada != -1 and es_seleccion_por_fila:
                # Buscar el menor costo en la fila seleccionada
                costo_minimo = float('inf')
                fila_final = fila_seleccionada
                for j in range(len(demanda_restante)):
                    if columnas_activas[j] and self.matriz[fila_seleccionada][j] < costo_minimo:
                        costo_minimo = self.matriz[fila_seleccionada][j]
                        columna_final = j
            else:
                # Buscar el menor costo en la columna seleccionada
                costo_minimo = float('inf')
                columna_final = columna_seleccionada
                for i in range(len(oferta_restante)):
                    if filas_activas[i] and self.matriz[i][columna_seleccionada] < costo_minimo:
                        costo_minimo = self.matriz[i][columna_seleccionada]
                        fila_final = i
            
            # ───────────────────────────────────────────────────────────
            # PASO 2.5: Realizar la asignación
            # ───────────────────────────────────────────────────────────
            
            # Determinar la cantidad máxima que se puede transportar
            # (limitada por la menor entre oferta y demanda)
            cantidad_a_transportar = min(
                oferta_restante[fila_final], 
                demanda_restante[columna_final]
            )
            
            # Registrar la asignación (usando índices base-1 para legibilidad)
            lista_asignaciones.append((
                (fila_final + 1, columna_final + 1), 
                cantidad_a_transportar
            ))
            
            # Calcular y acumular el costo de esta asignación
            costo_asignacion = cantidad_a_transportar * self.matriz[fila_final][columna_final]
            costo_acumulado += costo_asignacion
            
            # ───────────────────────────────────────────────────────────
            # PASO 2.6: Actualizar ofertas, demandas y estados
            # ───────────────────────────────────────────────────────────
            
            # Reducir la oferta y demanda según lo transportado
            oferta_restante[fila_final] -= cantidad_a_transportar
            demanda_restante[columna_final] -= cantidad_a_transportar
            
            # Marcar como inactiva la fila/columna si se satisfizo completamente
            if oferta_restante[fila_final] == 0:
                filas_activas[fila_final] = False
            
            if demanda_restante[columna_final] == 0:
                columnas_activas[columna_final] = False
        
        # ═══════════════════════════════════════════════════════════════
        # FASE 3: Almacenar resultados finales
        # ═══════════════════════════════════════════════════════════════
        
        self.costo_vog = costo_acumulado
        self.asig_vog = lista_asignaciones
    
    def mostrar_resultado(self):
        """
        Ejecuta el algoritmo y muestra los resultados en consola.
        
        Este método es útil para debugging y visualización rápida de resultados.
        Primero ejecuta resolver_vogel() y luego imprime el costo total y
        todas las asignaciones realizadas.
        
        Formato de salida:
            --- Resultado: Vogel ---
            Costo Total: XXXX
              Origen X -> Destino Y : Cantidad
              ...
        """
        # Ejecutar el algoritmo si aún no se ha ejecutado
        self.resolver_vogel()
        
        # Mostrar resultados formateados
        print(f"\n{'═'*60}")
        print(f"  RESULTADOS DEL MÉTODO DE VOGEL")
        print(f"{'═'*60}")
        print(f"  💰 Costo Total de Distribución: ${self.costo_vog:,.2f}\n")
        print(f"  📋 Asignaciones Realizadas:")
        print(f"{'─'*60}")
        
        for asignacion in self.asig_vog:
            coordenadas, cantidad = asignacion
            fila_idx, col_idx = coordenadas
            print(f"    • Origen {fila_idx} → Destino {col_idx}: {cantidad:,.0f} unidades")
        
        print(f"{'═'*60}\n")