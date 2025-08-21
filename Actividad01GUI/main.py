import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import time
import random

class SearchComparator:
    def __init__(self, root):
        self.root = root
        self.root.title("Comparador de Algoritmos de Búsqueda")
        self.root.geometry("1200x800")
        
        # Variables
        self.listaDatos = []
        self.listaOriginal = []  # Lista original sin ordenar
        self.resultadosTiempo = {
            'linear': {},
            'binaria': {}
        }
        self.ultimoResultadoBusqueda = {"index": None, "element": None}
        
        self.setupInterfaz()
    
    def setupInterfaz(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar pesos para que se expanda
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(5, weight=3)  # Más espacio para el contenido
        
        # Sección de generación de datos
        ttk.Label(main_frame, text="Generación de Datos", font=('Arial', 12, 'bold')).grid(
            row=0, column=0, columnspan=2, pady=(0, 10), sticky=tk.W)
        
        ttk.Label(main_frame, text="Tamaño de la lista:").grid(
            row=1, column=0, sticky=tk.W, padx=(0, 5))
        
        self.size_var = tk.StringVar(value="1000")
        size_combo = ttk.Combobox(main_frame, textvariable=self.size_var, 
                                 values=["100", "1000", "10000", "100000", "1000000", "10000000"],
                                 width=15, state="readonly")
        size_combo.grid(row=1, column=1, sticky=tk.W, padx=(0, 10))
        
        ttk.Button(main_frame, text="Generar datos", 
                  command=self.generate_data).grid(row=1, column=2, padx=(10, 0))
        
        # Separador
        ttk.Separator(main_frame, orient='horizontal').grid(
            row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        # Sección de búsqueda
        ttk.Label(main_frame, text="Búsqueda", font=('Arial', 12, 'bold')).grid(
            row=3, column=0, columnspan=2, pady=(0, 10), sticky=tk.W)
        
        ttk.Label(main_frame, text="Valor a buscar:").grid(
            row=4, column=0, sticky=tk.W, padx=(0, 5))
        
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(main_frame, textvariable=self.search_var, width=15)
        search_entry.grid(row=4, column=1, sticky=tk.W, padx=(0, 10))
        
        # Botones de búsqueda
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=2, padx=(10, 0))
        
        ttk.Button(button_frame, text="Búsqueda Lineal", 
                  command=self.linear_search).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="Búsqueda Binaria", 
                  command=self.binaria_search).pack(side=tk.LEFT)
        
        # Frame para contenido principal
        content_frame = ttk.Frame(main_frame)
        content_frame.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        content_frame.columnconfigure(0, weight=1)
        content_frame.columnconfigure(1, weight=1)
        content_frame.rowconfigure(1, weight=1)
        
        # Panel de lista de elementos
        list_frame = ttk.LabelFrame(content_frame, text="Lista de Elementos", padding="5")
        list_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 5))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # Text widget para mostrar la lista
        self.list_text = tk.Text(list_frame, width=35, height=6, wrap=tk.WORD)
        list_scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.list_text.yview)
        self.list_text.configure(yscrollcommand=list_scrollbar.set)
        
        self.list_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        list_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Panel de información de búsqueda (arriba de la gráfica)
        info_frame = ttk.LabelFrame(content_frame, text="Información de Búsqueda", padding="5")
        info_frame.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(5, 0))
        
        self.search_info_label = ttk.Label(info_frame, text="Realice una búsqueda para ver información", 
                                          font=('Arial', 10))
        self.search_info_label.pack(pady=5)
        
        # Panel de gráfica
        graph_frame = ttk.LabelFrame(content_frame, text="Comparación de Tiempos (Big O)", padding="5")
        graph_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        graph_frame.columnconfigure(0, weight=1)
        graph_frame.rowconfigure(0, weight=1)
        
        # Crear figura para la gráfica
        self.fig, self.ax = plt.subplots(figsize=(8, 4))
        self.canvas = FigureCanvasTkAgg(self.fig, master=graph_frame)
        self.canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Panel de resultados (abajo)
        results_frame = ttk.LabelFrame(content_frame, text="Historial de Resultados", padding="5")
        results_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        results_frame.columnconfigure(0, weight=1)
        
        self.result_text = tk.Text(results_frame, width=80, height=8, wrap=tk.WORD)
        result_scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.result_text.yview)
        self.result_text.configure(yscrollcommand=result_scrollbar.set)
        
        self.result_text.grid(row=0, column=0, sticky=(tk.W, tk.E))
        result_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Botón para generar comparación completa
        ttk.Button(main_frame, text="Generar Comparación Completa", 
                  command=self.comparacionCompleta).grid(row=6, column=0, columnspan=3, pady=(10, 0))
        
        self.actualizarDisplayResultados("Aplicación iniciada. Genere datos para comenzar.")
        
    def generate_data(self):
        try:

            size = int(self.size_var.get())

            # Generar números aleatorios en el rango 1 al tamaño
            self.listaOriginal = random.sample(range(1, size+1), size)
            self.listaDatos = self.listaOriginal.copy()

            # Mostrar la lista en el panel
            self.actualizarDisplayLista()

            self.actualizarDisplayResultados(f"Lista generada con {size} elementos\n"
                                    f"Rango: 1 - {size}\n"
                                    f"Algunos valores de ejemplo: {sorted(self.listaDatos[:5])}")

        except Exception as e:
            messagebox.showerror("Error", f"Error al generar datos: {str(e)}")

    
    def actualizarDisplayLista(self):
        """Actualiza la visualización de la lista"""
        self.list_text.delete(1.0, tk.END)
        
        if not self.listaDatos:
            self.list_text.insert(tk.END, "No hay datos generados")
            return
        
        # Mostrar los primeros elementos, luego "...", luego los últimos
        size = len(self.listaDatos)
        if size <= 20:
            # Si es pequeña, mostrar toda
            elements_str = ", ".join(map(str, self.listaDatos))
        else:
            # Si es grande, mostrar primeros y últimos
            first_10 = ", ".join(map(str, self.listaDatos[:10]))
            last_10 = ", ".join(map(str, self.listaDatos[-10:]))
            elements_str = f"{first_10}, ..., {last_10}"
        
        self.list_text.insert(tk.END, f"Elementos ({size} total):\n{elements_str}")
    
    def actualizarInfoBusqueda(self, algorithm, found_index, search_value, time_ms, is_sorted=False):
        """Actualiza la información de búsqueda arriba de la gráfica"""
        if found_index != -1:
            if is_sorted:
                # Para búsqueda binaria, el índice es en la lista ordenada
                sorted_list = sorted(self.listaDatos)
                element = sorted_list[found_index]
                info_text = f"{algorithm} | Índice en lista ordenada: {found_index} | Elemento: {element} | Tiempo: {time_ms:.4f} ms"
            else:
                # Para búsqueda lineal, el índice es en la lista original
                element = self.listaDatos[found_index]
                info_text = f"{algorithm} | Índice: {found_index} | Elemento: {element} | Tiempo: {time_ms:.4f} ms"
        else:
            info_text = f"{algorithm} | No encontrado | Valor: {search_value} | Tiempo: {time_ms:.4f} ms"
        
        self.search_info_label.config(text=info_text)
    
    def busqueda_lineal(self, lista, x):
        """Implementación de búsqueda lineal"""
        for i in range(len(lista)):
            if lista[i] == x:
                return i
        return -1
    
    def busqueda_binaria(self, lista_ordenada, x):
        """Implementación de búsqueda binaria iterativa (requiere lista ordenada)"""
        # Asegurar que la lista esté ordenada
        izquierda, derecha = 0, len(lista_ordenada) - 1
        
        while izquierda <= derecha:
            medio = (izquierda + derecha) // 2
            
            if lista_ordenada[medio] == x:
                return medio
            elif lista_ordenada[medio] < x:
                izquierda = medio + 1
            else:
                derecha = medio - 1
        
        return -1
    
    def medirTiempo(self, search_function, lista, x, repetitions=5):
        """Mide el tiempo promedio de ejecución de una función de búsqueda"""
        times = []
        
        for _ in range(repetitions):
            start_time = time.perf_counter()
            result = search_function(lista, x)
            end_time = time.perf_counter()
            times.append((end_time - start_time) * 1000)  # Convertir a milisegundos
        
        avg_time = sum(times) / len(times)
        return result, avg_time
    
    def linear_search(self):
        """Ejecuta búsqueda lineal y muestra resultados"""
        if not self.listaDatos:
            messagebox.showwarning("Advertencia", "Primero debe generar datos")
            return
        
        try:
            search_value = int(self.search_var.get())
            
            result, avg_time = self.medirTiempo(self.busqueda_lineal, self.listaDatos, search_value)
            
            size = len(self.listaDatos)
            found_text = f"Encontrado en índice {result}" if result != -1 else "No encontrado"
            
            # Actualizar info arriba de la gráfica
            self.actualizarInfoBusqueda("Búsqueda Lineal", result, search_value, avg_time)
            
            result_message = (f"=== BÚSQUEDA LINEAL ===\n"
                            f"Tamaño de la lista: {size:,}\n"
                            f"Valor buscado: {search_value}\n"
                            f"Resultado: {found_text}\n"
                            f"Tiempo promedio: {avg_time:.4f} ms\n"
                            f"{'='*30}\n")
            
            self.actualizarDisplayResultados(result_message)
            
        except ValueError:
            messagebox.showerror("Error", "Ingrese un valor numérico válido")
    
    def binaria_search(self):
        """Ejecuta búsqueda binaria y muestra resultados"""
        if not self.listaDatos:
            messagebox.showwarning("Advertencia", "Primero debe generar datos")
            return
        
        try:
            search_value = int(self.search_var.get())
            
            # Primero ordenamos los datos para búsqueda binaria
            self.actualizarDisplayResultados("Ordenando datos para búsqueda binaria...")

            self.actualizarDisplayResultados("Datos ordenados, iniciando ejecucion...")

            lista_ordenada = sorted(self.listaDatos)
            
            result, avg_time = self.medirTiempo(self.busqueda_binaria, lista_ordenada, search_value)
            
            size = len(self.listaDatos)
            found_text = f"Encontrado en índice {result}" if result != -1 else "No encontrado"
            
            # Actualizar info arriba de la gráfica
            self.actualizarInfoBusqueda("Búsqueda Binaria", result, search_value, avg_time)
            
            result_message = (f"=== BÚSQUEDA BINARIA ===\n"
                            f"Datos ordenados automáticamente\n"
                            f"Tamaño de la lista: {size:,}\n"
                            f"Valor buscado: {search_value}\n"
                            f"Resultado: {found_text}\n"
                            f"Tiempo promedio: {avg_time:.4f} ms\n"
                            f"{'='*30}\n")
            
            self.actualizarDisplayResultados(result_message)
            
        except ValueError:
            messagebox.showerror("Error", "Ingrese un valor numérico válido")
    
    def comparacionCompleta(self):
        """Genera comparación completa con diferentes tamaños"""
        sizes = [100, 1000, 10000, 100000, 1000000, 10000000]
        linear_times = []
        binaria_times = []

        self.actualizarDisplayResultados("Iniciando comparación completa...\n")

        for size in sizes:
            self.actualizarDisplayResultados(f"Probando con tamaño: {size:,}")
            self.root.update()  # Actualizar interfaz

            # Generar datos para este tamaño (rango 1 al tamaño)
            test_data = random.sample(range(1, size+1), size)
            # Buscar un elemento que esté en la lista
            search_value = test_data[size // 2]

            # Medir búsqueda lineal
            _, linear_time = self.medirTiempo(self.busqueda_lineal, test_data, search_value, 10)
            linear_times.append(linear_time)

            # Medir búsqueda binaria (que internamente ordenará)
            _, binaria_time = self.medirTiempo(self.busqueda_binaria, test_data, search_value, 10)
            binaria_times.append(binaria_time)

            self.actualizarDisplayResultados(f"  Lineal: {linear_time:.4f} ms | Binaria: {binaria_time:.4f} ms")

        # Resto del código permanece igual...
        
        # Guardar resultados
        self.resultadosTiempo['linear'] = dict(zip(sizes, linear_times))
        self.resultadosTiempo['binaria'] = dict(zip(sizes, binaria_times))
        
        # Actualizar gráfica
        self.update_graph(sizes, linear_times, binaria_times)
        
        self.actualizarDisplayResultados("\n¡Comparación completa terminada!")
    
    def update_graph(self, sizes, linear_times, binaria_times):
        """Actualiza la gráfica con los resultados (estilo Big O)"""
        self.ax.clear()
        
        # Crear gráfica de líneas estilo Big O
        self.ax.plot(sizes, linear_times, 'o-', color='red', linewidth=2, 
                    markersize=8, label='Búsqueda Lineal O(n)', alpha=0.8)
        self.ax.plot(sizes, binaria_times, 's-', color='blue', linewidth=2,
                    markersize=8, label='Búsqueda Binaria O(log n)', alpha=0.8)
        
        # Configurar gráfica
        self.ax.set_xlabel('Tamaño de la Lista (n)')
        self.ax.set_ylabel('Tiempo Promedio (ms)')
        self.ax.set_title('Comparación de Complejidad Temporal: O(n) vs O(log n)')
        
        # Configurar eje X con los valores específicos
        self.ax.set_xticks(sizes)
        self.ax.set_xticklabels([f'{size:,}' for size in sizes])
        
        # Añadir cuadrícula y leyenda
        self.ax.grid(True, alpha=0.3, linestyle='--')
        self.ax.legend(loc='upper left')
        
        # Añadir valores en los puntos
        for i, (size, lin_time, bin_time) in enumerate(zip(sizes, linear_times, binaria_times)):
            # Etiquetas para búsqueda lineal
            self.ax.annotate(f'{lin_time:.3f}',
                           xy=(size, lin_time),
                           xytext=(5, 10),
                           textcoords="offset points",
                           ha='left', va='bottom', fontsize=9,
                           bbox=dict(boxstyle='round,pad=0.3', facecolor='red', alpha=0.1))
            
            # Etiquetas para búsqueda binaria
            self.ax.annotate(f'{bin_time:.3f}',
                           xy=(size, bin_time),
                           xytext=(5, -15),
                           textcoords="offset points",
                           ha='left', va='top', fontsize=9,
                           bbox=dict(boxstyle='round,pad=0.3', facecolor='blue', alpha=0.1))
        
        # Usar escala logarítmica en Y si la diferencia es muy grande
        max_linear = max(linear_times)
        max_binaria = max(binaria_times) if max(binaria_times) > 0 else 0.001
        if max_linear / max_binaria > 50:
            self.ax.set_yscale('log')
            self.ax.set_ylabel('Tiempo Promedio (ms) - Escala Logarítmica')
        
        # Ajustar márgenes
        self.ax.margins(x=0.1, y=0.1)
        
        self.fig.tight_layout()
        self.canvas.draw()
    
    def actualizarDisplayResultados(self, message):
        """Actualiza el panel de resultados"""
        self.result_text.insert(tk.END, message + "\n")
        self.result_text.see(tk.END)
        self.root.update_idletasks()


def main():
    root = tk.Tk()
    app = SearchComparator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
