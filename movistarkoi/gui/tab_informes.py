"""
Módulo para la generación de informes y gráficas.
Utiliza matplotlib para visualizar los datos almacenados en los JSON.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import matplotlib.pyplot as plt

# Rutas a los datos
PATH_JUGADORES = "datos/jugadores.json"
PATH_STAFF = "datos/staff.json"

class PestanaInformes:
    """Clase que gestiona la pestaña de estadísticas y reportes."""

    def __init__(self, parent_frame):
        self.frame = parent_frame
        
        # Título
        lbl_titulo = ttk.Label(self.frame, text="Centro de Datos y Estadísticas KOI", font=('Arial', 16, 'bold'))
        lbl_titulo.pack(pady=20)

        # Panel de botones
        frame_botones = ttk.LabelFrame(self.frame, text="Seleccione un Informe", padding=20)
        frame_botones.pack(pady=10)

        # Botón 1: Distribución de Roles
        btn_roles = ttk.Button(frame_botones, text="Ver Distribución de Roles (Gráfica Circular)", command=self.grafico_roles)
        btn_roles.pack(fill='x', pady=10)

        # Botón 2: Top Salarios
        btn_salarios = ttk.Button(frame_botones, text="Top 5 Salarios del Club (Gráfica Barras)", command=self.grafico_salarios)
        btn_salarios.pack(fill='x', pady=10)
        
        # Nota informativa
        lbl_nota = ttk.Label(self.frame, text="Las gráficas se abrirán en una ventana emergente.", font=('Arial', 9, 'italic'))
        lbl_nota.pack(pady=30)

    def cargar_datos(self):
        """Helper para cargar todos los datos de los JSON."""
        jugadores = []
        staff = []
        
        if os.path.exists(PATH_JUGADORES):
            with open(PATH_JUGADORES, 'r', encoding='utf-8') as f:
                jugadores = json.load(f)
                
        if os.path.exists(PATH_STAFF):
            with open(PATH_STAFF, 'r', encoding='utf-8') as f:
                staff = json.load(f)
                
        return jugadores, staff

    def grafico_roles(self):
        """Genera un gráfico circular con los roles de los jugadores."""
        jugadores, _ = self.cargar_datos()
        
        if not jugadores:
            messagebox.showwarning("Sin datos", "No hay jugadores registrados para generar la gráfica.")
            return

        # Contar roles
        conteo = {}
        for j in jugadores:
            rol = j.get("rol", "Desconocido")
            conteo[rol] = conteo.get(rol, 0) + 1

        # Preparar datos para matplotlib
        etiquetas = list(conteo.keys())
        valores = list(conteo.values())

        # Crear gráfico
        plt.figure(figsize=(8, 6))
        plt.pie(valores, labels=etiquetas, autopct='%1.1f%%', startangle=140, colors=['#ff9999','#66b3ff','#99ff99','#ffcc99', '#c2c2f0'])
        plt.title('Distribución de Roles en el Roster')
        plt.axis('equal')  # Para que salga redondo perfecto
        plt.show()

    def grafico_salarios(self):
        """Genera un gráfico de barras con los 5 miembros mejor pagados (Jugadores + Staff)."""
        jugadores, staff = self.cargar_datos()
        todos = jugadores + staff
        
        if not todos:
            messagebox.showwarning("Sin datos", "No hay datos suficientes.")
            return

        # Ordenar por salario de mayor a menor
        todos_ordenados = sorted(todos, key=lambda x: x['salario'], reverse=True)
        
        # Coger solo el Top 5
        top_5 = todos_ordenados[:5]
        
        nombres = [p['nombre'] for p in top_5]
        salarios = [p['salario'] for p in top_5]
        
        # Crear gráfico de barras
        plt.figure(figsize=(10, 6))
        plt.bar(nombres, salarios, color='skyblue')
        plt.xlabel('Miembro del Equipo')
        plt.ylabel('Salario Anual (€)')
        plt.title('Top 5 Salarios Más Altos (Jugadores y Staff)')
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.show()