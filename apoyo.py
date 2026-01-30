"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    MÓDULO DE GESTIÓN DE MATRICES                             ║
║                                                                              ║
║  Descripción: Este módulo contiene la clase Matriz que se encarga de        ║
║               gestionar y validar las matrices de costos para problemas      ║
║               de transporte y asignación en investigación de operaciones.    ║
║                                                                              ║
║  Autor: Sistema de Optimización Logística Avanzada (SOLA)                   ║
║  Versión: 2.1.0                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import sys


class Matriz:
    """
    Clase para representar y gestionar matrices de costos en problemas de optimización.
    
    Esta clase maneja tanto problemas de transporte (Vogel) como de asignación (Húngaro),
    proporcionando funcionalidades para:
    - Cargar datos desde JSON o entrada manual
    - Balancear automáticamente oferta y demanda
    - Validar dimensiones y consistencia de datos
    - Visualizar matrices de forma estructurada
    
    Atributos:
        matriz (list): Matriz bidimensional de costos [filas x columnas]
        oferta (list): Capacidades disponibles en cada origen (valores numéricos)
        demanda (list): Requerimientos en cada destino (valores numéricos)
        nombres_origen (list): Etiquetas descriptivas para cada fila (orígenes)
        nombres_destino (list): Etiquetas descriptivas para cada columna (destinos)
    """
    
    def __init__(self):
        """
        Constructor de la clase Matriz.
        
        Inicializa todas las estructuras de datos necesarias para almacenar
        la información de costos, oferta, demanda y sus respectivas etiquetas.
        """
        # Matriz principal de costos (se llena dinámicamente)
        self.matriz = []
        
        # Valores numéricos de capacidad en cada origen
        self.oferta = []
        
        # Valores numéricos de requerimientos en cada destino
        self.demanda = []
        
        # Etiquetas legibles para identificar cada origen (ej: "Planta A", "Almacén Central")
        self.nombres_origen = [] 
        
        # Etiquetas legibles para identificar cada destino (ej: "Centro 1", "Tienda Norte")
        self.nombres_destino = []
    
    def cargar_desde_json(self, datos_escenario):
        """
        Carga y valida datos de un escenario desde un diccionario JSON.
        
        Este método es ideal para procesamiento automatizado de múltiples escenarios.
        Extrae la información de costos, oferta, demanda y nombres desde un diccionario
        estructurado y realiza validaciones automáticas de consistencia.
        
        Args:
            datos_escenario (dict): Diccionario con las claves:
                - 'origenes': Lista de nombres de orígenes
                - 'destinos': Lista de nombres de destinos
                - 'matriz_costos': Matriz bidimensional de costos
                - 'oferta': Lista de capacidades por origen
                - 'demanda': Lista de requerimientos por destino
        
        Raises:
            KeyError: Si falta alguna clave requerida en el diccionario
            ValueError: Si las dimensiones no son consistentes
            SystemExit: En caso de error crítico de formato
        """
        try:
            # ═══════════════════════════════════════════════════════════════
            # PASO 1: Extracción de datos del diccionario JSON
            # ═══════════════════════════════════════════════════════════════
            
            # Cargar etiquetas descriptivas para orígenes y destinos
            self.nombres_origen = datos_escenario['origenes']
            self.nombres_destino = datos_escenario['destinos']
            
            # Cargar la matriz de costos (núcleo del problema)
            self.matriz = datos_escenario['matriz_costos']
            
            # Cargar vectores de oferta y demanda
            self.oferta = datos_escenario['oferta']
            self.demanda = datos_escenario['demanda']
            
            # ═══════════════════════════════════════════════════════════════
            # PASO 2: Validación de consistencia dimensional
            # ═══════════════════════════════════════════════════════════════
            
            # Verificar que el número de filas coincida con el número de orígenes
            if len(self.matriz) != len(self.oferta):
                raise ValueError(
                    f"Inconsistencia: La matriz tiene {len(self.matriz)} filas pero "
                    f"hay {len(self.oferta)} valores de oferta."
                )
            
            # Verificar que el número de columnas coincida con el número de destinos
            if len(self.matriz[0]) != len(self.demanda):
                raise ValueError(
                    f"Inconsistencia: La matriz tiene {len(self.matriz[0])} columnas pero "
                    f"hay {len(self.demanda)} valores de demanda."
                )
            
            # ═══════════════════════════════════════════════════════════════
            # PASO 3: Balanceo automático del sistema
            # ═══════════════════════════════════════════════════════════════
            
            # Ajustar matriz si oferta total ≠ demanda total (agregar ficticios)
            self._balancear_matriz("Vogel (JSON)")
            
            # Verificar si se requiere ajuste para el método Húngaro (matriz cuadrada)
            self._verificar_balance_hungaro()
            
        except KeyError as e:
            # Manejo de errores cuando falta una clave en el JSON
            print(f"\n❌ ERROR DE FORMATO JSON: Falta la clave requerida '{e}'")
            print(f"   Asegúrese de que el archivo JSON contenga todas las claves necesarias.")
            sys.exit(1)
        except ValueError as e:
            # Manejo de errores de validación dimensional
            print(f"\n❌ ERROR DE VALIDACIÓN: {e}")
            sys.exit(1)

    def cargar_desde_consola(self):
        """
        Método interactivo para capturar datos manualmente desde la consola.
        
        Este método guía al usuario paso a paso para ingresar:
        1. Valores de oferta para cada origen
        2. Valores de demanda para cada destino
        3. Costos de transporte entre cada par origen-destino
        
        El proceso es intuitivo y permite crear problemas de optimización
        sin necesidad de archivos de configuración externos.
        
        Nota: Los nombres de orígenes y destinos se generan automáticamente
              como "Origen 1", "Origen 2", etc.
        """
        
        # ═══════════════════════════════════════════════════════════════
        # SECCIÓN 1: Captura de Oferta (Capacidades de Orígenes)
        # ═══════════════════════════════════════════════════════════════
        
        print("\n" + "="*60)
        print("    CONFIGURACIÓN DE ORÍGENES (Capacidad Disponible)")
        print("="*60)
        
        self.oferta = []
        self.nombres_origen = []
        contador_origen = 1
        
        print("\n💡 Ingrese los valores de oferta para cada origen.")
        print("   Presione ENTER sin escribir nada para finalizar.\n")
        
        while True:
            try:
                entrada = input(f"  📦 Oferta del Origen {contador_origen}: ")
                
                # Si el usuario presiona ENTER sin escribir, terminamos
                if entrada.strip() == "":
                    if contador_origen == 1:
                        print("   ⚠️  Debe ingresar al menos un origen.")
                        continue
                    break
                
                # Convertir a número y validar que sea positivo
                valor_oferta = float(entrada)
                if valor_oferta < 0:
                    print("   ❌ La oferta no puede ser negativa. Intente nuevamente.")
                    continue
                
                self.oferta.append(valor_oferta)
                self.nombres_origen.append(f"Origen {contador_origen}")
                contador_origen += 1
                
            except ValueError:
                print("   ❌ Por favor ingrese un número válido.")

        # ═══════════════════════════════════════════════════════════════
        # SECCIÓN 2: Captura de Demanda (Requerimientos de Destinos)
        # ═══════════════════════════════════════════════════════════════
        
        print("\n" + "="*60)
        print("    CONFIGURACIÓN DE DESTINOS (Demanda Requerida)")
        print("="*60)
        
        self.demanda = []
        self.nombres_destino = []
        contador_destino = 1
        
        print("\n💡 Ingrese los valores de demanda para cada destino.")
        print("   Presione ENTER sin escribir nada para finalizar.\n")
        
        while True:
            try:
                entrada = input(f"  🎯 Demanda del Destino {contador_destino}: ")
                
                # Si el usuario presiona ENTER sin escribir, terminamos
                if entrada.strip() == "":
                    if contador_destino == 1:
                        print("   ⚠️  Debe ingresar al menos un destino.")
                        continue
                    break
                
                # Convertir a número y validar que sea positivo
                valor_demanda = float(entrada)
                if valor_demanda < 0:
                    print("   ❌ La demanda no puede ser negativa. Intente nuevamente.")
                    continue
                
                self.demanda.append(valor_demanda)
                self.nombres_destino.append(f"Destino {contador_destino}")
                contador_destino += 1
                
            except ValueError:
                print("   ❌ Por favor ingrese un número válido.")
        
        # ═══════════════════════════════════════════════════════════════
        # SECCIÓN 3: Inicialización de la Matriz de Costos
        # ═══════════════════════════════════════════════════════════════
        
        # Crear matriz vacía con dimensiones [orígenes x destinos]
        # Usamos comprensión de listas para mayor eficiencia
        self.matriz = [[0.0 for _ in range(len(self.demanda))] 
                       for _ in range(len(self.oferta))]
        
        # ═══════════════════════════════════════════════════════════════
        # SECCIÓN 4: Captura de Costos de Transporte
        # ═══════════════════════════════════════════════════════════════
        
        print("\n" + "="*60)
        print("    MATRIZ DE COSTOS DE TRANSPORTE")
        print("="*60)
        print(f"\n💡 Ingrese el costo de transportar desde cada origen a cada destino.")
        print(f"   Total de costos a ingresar: {len(self.oferta) * len(self.demanda)}\n")
        
        for i in range(len(self.oferta)):
            for j in range(len(self.demanda)):
                while True:
                    try:
                        costo = float(input(
                            f"  💰 Costo [{self.nombres_origen[i]}] → [{self.nombres_destino[j]}]: "
                        ))
                        
                        if costo < 0:
                            print("     ⚠️  El costo no puede ser negativo. Intente nuevamente.")
                            continue
                        
                        self.matriz[i][j] = costo
                        break
                        
                    except ValueError:
                        print("     ❌ Por favor ingrese un número válido.")
        
        # ═══════════════════════════════════════════════════════════════
        # SECCIÓN 5: Procesamiento Final y Balanceo
        # ═══════════════════════════════════════════════════════════════
        
        print("\n✅ Datos capturados exitosamente. Procesando...\n")
        
        # Balancear el sistema (agregar ficticios si es necesario)
        self._balancear_matriz("Vogel (Consola)")
        
        # Verificar compatibilidad con el método Húngaro
        self._verificar_balance_hungaro()

    def _balancear_matriz(self, contexto):
        """
        Balancea automáticamente el problema de transporte agregando nodos ficticios.
        
        En problemas de transporte, la suma de oferta debe ser igual a la suma de demanda.
        Si no lo es, este método agrega automáticamente:
        - Un DESTINO ficticio si: Oferta Total > Demanda Total
        - Un ORIGEN ficticio si: Demanda Total > Oferta Total
        
        Los nodos ficticios tienen costo 0, lo que significa que "absorben" el excedente
        sin afectar el costo total de la solución.
        
        Args:
            contexto (str): Descripción del contexto de ejecución (para mensajes informativos)
        
        Nota:
            Este método modifica directamente los atributos de la instancia:
            - self.matriz: Agrega fila o columna según sea necesario
            - self.oferta o self.demanda: Agrega el valor del desbalance
            - self.nombres_origen o self.nombres_destino: Agrega etiqueta "Ficticio"
        """
        
        # Calcular totales para detectar desbalance
        suma_oferta_total = sum(self.oferta)
        suma_demanda_total = sum(self.demanda)
        
        print(f"\n" + "═"*70)
        print(f"  ANÁLISIS DE BALANCE DEL SISTEMA ({contexto})")
        print("═"*70)
        print(f"  📦 Oferta Total:  {suma_oferta_total:,.2f}")
        print(f"  🎯 Demanda Total: {suma_demanda_total:,.2f}")
        print("─"*70)
        
        # ═══════════════════════════════════════════════════════════════
        # CASO 1: Exceso de Oferta (Oferta > Demanda)
        # ═══════════════════════════════════════════════════════════════
        if suma_oferta_total > suma_demanda_total:
            diferencia = suma_oferta_total - suma_demanda_total
            
            print(f"  ⚠️  DESBALANCE DETECTADO: Exceso de Oferta")
            print(f"  🔧 Solución: Agregando DESTINO FICTICIO")
            print(f"  📊 Capacidad del Ficticio: {diferencia:,.2f}")
            
            # Agregar columna de costo 0 a cada fila de la matriz
            for fila in self.matriz:
                fila.append(0.0)  # Costo 0 hacia el destino ficticio
            
            # Registrar la demanda ficticia
            self.demanda.append(diferencia)
            self.nombres_destino.append("🔳 Ficticio")
            
            print(f"  ✅ Sistema balanceado exitosamente.")
            
        # ═══════════════════════════════════════════════════════════════
        # CASO 2: Exceso de Demanda (Demanda > Oferta)
        # ═══════════════════════════════════════════════════════════════
        elif suma_demanda_total > suma_oferta_total:
            diferencia = suma_demanda_total - suma_oferta_total
            
            print(f"  ⚠️  DESBALANCE DETECTADO: Exceso de Demanda")
            print(f"  🔧 Solución: Agregando ORIGEN FICTICIO")
            print(f"  📊 Capacidad del Ficticio: {diferencia:,.2f}")
            
            # Crear fila completa de costos 0 (desde origen ficticio a todos los destinos)
            fila_ficticia = [0.0] * len(self.demanda)
            self.matriz.append(fila_ficticia)
            
            # Registrar la oferta ficticia
            self.oferta.append(diferencia)
            self.nombres_origen.append("🔳 Ficticio")
            
            print(f"  ✅ Sistema balanceado exitosamente.")
            
        # ═══════════════════════════════════════════════════════════════
        # CASO 3: Sistema Perfectamente Balanceado
        # ═══════════════════════════════════════════════════════════════
        else:
            print(f"  ✅ SISTEMA PERFECTAMENTE BALANCEADO")
            print(f"  🎉 No se requieren ajustes. Oferta = Demanda")
        
        print("═"*70 + "\n")

    def _verificar_balance_hungaro(self):
        """
        Verifica si la matriz es cuadrada para el Método Húngaro.
        
        El algoritmo Húngaro requiere una matriz cuadrada (n x n) para funcionar.
        Este método solo informa al usuario si la matriz es rectangular, ya que
        el archivo hungaro_asignacion.py se encarga automáticamente de ajustarla.
        
        Nota Importante:
            - Si filas > columnas: Se agregarán columnas ficticias
            - Si columnas > filas: Se agregarán filas ficticias
            - El ajuste real lo hace la clase Hungaro_Asignacion
        """
        
        num_filas = len(self.matriz)
        num_columnas = len(self.matriz[0]) if num_filas > 0 else 0
        
        # Solo mostrar advertencia si la matriz no es cuadrada
        if num_filas != num_columnas:
            print(f"📐 NOTA PARA MÉTODO HÚNGARO:")
            print(f"   Matriz rectangular detectada: {num_filas} filas x {num_columnas} columnas")
            print(f"   🔧 Se ajustará automáticamente a matriz cuadrada durante el cálculo.\n")

    def mostrar_matriz(self):
        """
        Muestra la matriz de costos de forma visual y estructurada.
        
        Genera una tabla formateada que incluye:
        - Nombres de orígenes (filas)
        - Nombres de destinos (columnas)
        - Valores de oferta por origen
        - Valores de demanda por destino
        - Costos de transporte en cada celda
        
        El formato facilita la visualización rápida de la estructura del problema
        y permite identificar patrones en los costos.
        """
        
        print("\n" + "═"*80)
        print("  MATRIZ DE COSTOS - PROBLEMA DE OPTIMIZACIÓN")
        print("═"*80)
        print()
        
        # ═══════════════════════════════════════════════════════════════
        # Encabezado: Nombres de Destinos
        # ═══════════════════════════════════════════════════════════════
        
        # Espacio inicial para alinear con los nombres de orígenes
        print(f"{'':15}", end="")
        
        # Imprimir nombres de destinos (columnas)
        for nombre_destino in self.nombres_destino:
            print(f"{nombre_destino:10}", end="")
        
        # Columna adicional para mostrar la oferta
        print(f"{'OFERTA':10}")
        
        # ═══════════════════════════════════════════════════════════════
        # Cuerpo de la Matriz: Filas con Costos y Oferta
        # ═══════════════════════════════════════════════════════════════
        
        for indice_fila, fila_costos in enumerate(self.matriz):
            # Nombre del origen (fila)
            print(f"{self.nombres_origen[indice_fila]:15}", end="")
            
            # Costos de transporte a cada destino
            for costo in fila_costos:
                print(f"{costo:10.2f}", end="")
            
            # Valor de oferta para este origen
            print(f"{self.oferta[indice_fila]:10.2f}")
        
        # ═══════════════════════════════════════════════════════════════
        # Pie de Tabla: Fila de Demanda
        # ═══════════════════════════════════════════════════════════════
        
        # Etiqueta "DEMANDA"
        print(f"{'DEMANDA':15}", end="")
        
        # Valores de demanda para cada destino
        for valor_demanda in self.demanda:
            print(f"{valor_demanda:10.2f}", end="")
        
        print("\n" + "═"*80 + "\n")