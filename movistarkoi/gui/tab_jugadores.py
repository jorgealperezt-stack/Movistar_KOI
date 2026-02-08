"""
Módulo que gestiona la pestaña de Jugadores (Roster).
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from clases.jugador import Jugador

FILE_PATH = "datos/jugadores.json"

class PestanaJugadores:
    """Clase que construye y gestiona la pestaña de jugadores."""

    def __init__(self, parent_frame):
        self.frame = parent_frame
        
        # Variables para los campos del formulario
        self.var_id = tk.StringVar()
        self.var_nombre = tk.StringVar()
        self.var_salario = tk.DoubleVar(value=0.0)
        self.var_nick = tk.StringVar()
        self.var_rol = tk.StringVar()
        self.var_nacionalidad = tk.StringVar()

        # Lista interna de objetos Jugador
        self.lista_jugadores = []

        # Construir la interfaz
        self.crear_formulario()
        self.crear_tabla()
        
        # Cargar datos existentes al iniciar
        self.cargar_datos_json()
        self.actualizar_tabla()

    def crear_formulario(self):
        """Crea los campos de entrada y botones."""
        frame_form = ttk.LabelFrame(self.frame, text="Gestión de Jugador", padding=10)
        frame_form.pack(fill='x', padx=10, pady=5)

        # Grid layout para el formulario
        # Fila 0
        ttk.Label(frame_form, text="ID:").grid(row=0, column=0, sticky='e', padx=5, pady=5)
        ttk.Entry(frame_form, textvariable=self.var_id, width=10).grid(row=0, column=1, sticky='w', padx=5)

        ttk.Label(frame_form, text="Nombre Real:").grid(row=0, column=2, sticky='e', padx=5)
        ttk.Entry(frame_form, textvariable=self.var_nombre, width=30).grid(row=0, column=3, sticky='w', padx=5)

        # Fila 1
        ttk.Label(frame_form, text="Salario Anual (€):").grid(row=1, column=0, sticky='e', padx=5, pady=5)
        ttk.Entry(frame_form, textvariable=self.var_salario, width=15).grid(row=1, column=1, sticky='w', padx=5)

        ttk.Label(frame_form, text="Nickname:").grid(row=1, column=2, sticky='e', padx=5)
        ttk.Entry(frame_form, textvariable=self.var_nick, width=20).grid(row=1, column=3, sticky='w', padx=5)

        # Fila 2
        ttk.Label(frame_form, text="Rol (Posición):").grid(row=2, column=0, sticky='e', padx=5, pady=5)
        combo_rol = ttk.Combobox(frame_form, textvariable=self.var_rol, values=["TOP", "JUNGLE", "MID", "ADC", "SUPPORT"], state="readonly")
        combo_rol.grid(row=2, column=1, sticky='w', padx=5)

        ttk.Label(frame_form, text="Nacionalidad:").grid(row=2, column=2, sticky='e', padx=5)
        ttk.Entry(frame_form, textvariable=self.var_nacionalidad, width=15).grid(row=2, column=3, sticky='w', padx=5)

        # Botones de Acción
        frame_btns = ttk.Frame(frame_form)
        frame_btns.grid(row=3, column=0, columnspan=4, pady=10)

        ttk.Button(frame_btns, text="Alta / Guardar", command=self.accion_alta).pack(side='left', padx=5)
        ttk.Button(frame_btns, text="Actualizar Seleccionado", command=self.accion_actualizar).pack(side='left', padx=5)
        ttk.Button(frame_btns, text="Borrar Seleccionado", command=self.accion_borrar).pack(side='left', padx=5)
        ttk.Button(frame_btns, text="Limpiar Formulario", command=self.limpiar_form).pack(side='left', padx=5)

    def crear_tabla(self):
        """Crea el TreeView para listar los jugadores."""
        frame_tabla = ttk.LabelFrame(self.frame, text="Roster Actual (Movistar KOI)", padding=10)
        frame_tabla.pack(fill='both', expand=True, padx=10, pady=5)

        columns = ("id", "nombre", "salario", "nick", "rol", "pais")
        self.tree = ttk.Treeview(frame_tabla, columns=columns, show='headings', selectmode='browse')
        
        # Definir encabezados
        self.tree.heading("id", text="ID")
        self.tree.heading("nombre", text="Nombre Completo")
        self.tree.heading("salario", text="Salario")
        self.tree.heading("nick", text="Nickname")
        self.tree.heading("rol", text="Rol")
        self.tree.heading("pais", text="País")

        # Definir ancho de columnas
        self.tree.column("id", width=50)
        self.tree.column("nombre", width=150)
        self.tree.column("salario", width=80)
        self.tree.column("nick", width=100)
        self.tree.column("rol", width=80)
        self.tree.column("pais", width=80)

        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Evento al hacer clic en una fila
        self.tree.bind("<<TreeviewSelect>>", self.cargar_formulario_desde_tabla)

    def accion_alta(self):
        """Crea un objeto Jugador y lo añade a la lista."""
        # Recoger datos
        try:
            nuevo_jugador = Jugador(
                self.var_id.get(),
                self.var_nombre.get(),
                float(self.var_salario.get()),
                self.var_nick.get(),
                self.var_rol.get(),
                self.var_nacionalidad.get()
            )
            
            # Comprobar si ID ya existe
            for j in self.lista_jugadores:
                if j.id_miembro == nuevo_jugador.id_miembro:
                    messagebox.showerror("Error", "El ID ya existe. Use 'Actualizar' si desea modificarlo.")
                    return

            self.lista_jugadores.append(nuevo_jugador)
            self.guardar_datos_json()
            self.actualizar_tabla()
            self.limpiar_form()
            messagebox.showinfo("Éxito", "Jugador añadido correctamente.")
            
        except ValueError:
            messagebox.showerror("Error", "El salario debe ser un número.")

    def accion_borrar(self):
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Seleccione un jugador para borrar.")
            return
        
        id_borrar = self.tree.item(seleccion[0])['values'][0]
        
        # Filtrar la lista para quitar el jugador con ese ID
        # Convertimos a str ambos para asegurar coincidencia
        self.lista_jugadores = [j for j in self.lista_jugadores if str(j.id_miembro) != str(id_borrar)]
        
        self.guardar_datos_json()
        self.actualizar_tabla()
        self.limpiar_form()
        messagebox.showinfo("Borrado", "Jugador eliminado.")

    def accion_actualizar(self):
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Seleccione un jugador de la tabla para editar.")
            return

        # Buscamos el jugador por ID y actualizamos sus datos
        id_objetivo = self.var_id.get()
        encontrado = False
        
        for j in self.lista_jugadores:
            if str(j.id_miembro) == str(id_objetivo):
                j.nombre_completo = self.var_nombre.get()
                j.salario_anual = float(self.var_salario.get())
                j.nickname = self.var_nick.get()
                j.rol = self.var_rol.get()
                j.nacionalidad = self.var_nacionalidad.get()
                encontrado = True
                break
        
        if encontrado:
            self.guardar_datos_json()
            self.actualizar_tabla()
            messagebox.showinfo("Éxito", "Jugador actualizado.")
        else:
            messagebox.showerror("Error", "No se encontró el ID original para actualizar.")

    def cargar_formulario_desde_tabla(self, event):
        seleccion = self.tree.selection()
        if not seleccion:
            return
        vals = self.tree.item(seleccion[0])['values']
        
        self.var_id.set(vals[0])
        self.var_nombre.set(vals[1])
        self.var_salario.set(vals[2])
        self.var_nick.set(vals[3])
        self.var_rol.set(vals[4])
        self.var_nacionalidad.set(vals[5])

    def actualizar_tabla(self):
        # Limpiar tabla actual
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Rellenar con la lista
        for j in self.lista_jugadores:
            self.tree.insert("", "end", values=(j.id_miembro, j.nombre_completo, j.salario_anual, j.nickname, j.rol, j.nacionalidad))

    def limpiar_form(self):
        self.var_id.set("")
        self.var_nombre.set("")
        self.var_salario.set(0.0)
        self.var_nick.set("")
        self.var_rol.set("")
        self.var_nacionalidad.set("")

    def guardar_datos_json(self):
        data = []
        for j in self.lista_jugadores:
            # Convertimos el objeto a diccionario
            diccionario = {
                "id": j.id_miembro,
                "nombre": j.nombre_completo,
                "salario": j.salario_anual,
                "nick": j.nickname,
                "rol": j.rol,
                "pais": j.nacionalidad
            }
            data.append(diccionario)
        
        with open(FILE_PATH, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)

    def cargar_datos_json(self):
        if not os.path.exists(FILE_PATH):
            return
        
        try:
            with open(FILE_PATH, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.lista_jugadores = []
                for d in data:
                    nuevo = Jugador(d["id"], d["nombre"], d["salario"], d["nick"], d["rol"], d["pais"])
                    self.lista_jugadores.append(nuevo)
        except Exception as e:
            messagebox.showerror("Error Carga", f"Error al leer JSON: {e}")