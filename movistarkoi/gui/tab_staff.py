"""
Módulo que gestiona la pestaña del Staff Técnico.
Adaptado para gestionar entrenadores y analistas.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from clases.staff import StaffTecnico

FILE_PATH = "datos/staff.json"

class PestanaStaff:
    """Clase que construye y gestiona la pestaña de Staff Técnico."""

    def __init__(self, parent_frame):
        self.frame = parent_frame
        
        # Variables para los campos del formulario
        self.var_id = tk.StringVar()
        self.var_nombre = tk.StringVar()
        self.var_salario = tk.DoubleVar(value=0.0)
        self.var_cargo = tk.StringVar()
        self.var_especialidad = tk.StringVar()

        self.lista_staff = []

        # Construir la interfaz
        self.crear_formulario()
        self.crear_tabla()
        
        # Cargar datos
        self.cargar_datos_json()
        self.actualizar_tabla()

    def crear_formulario(self):
        """Crea los campos específicos para el Staff."""
        frame_form = ttk.LabelFrame(self.frame, text="Gestión de Staff Técnico", padding=10)
        frame_form.pack(fill='x', padx=10, pady=5)

        # Fila 0
        ttk.Label(frame_form, text="ID Empleado:").grid(row=0, column=0, sticky='e', padx=5, pady=5)
        ttk.Entry(frame_form, textvariable=self.var_id, width=10).grid(row=0, column=1, sticky='w', padx=5)

        ttk.Label(frame_form, text="Nombre Completo:").grid(row=0, column=2, sticky='e', padx=5)
        ttk.Entry(frame_form, textvariable=self.var_nombre, width=30).grid(row=0, column=3, sticky='w', padx=5)

        # Fila 1
        ttk.Label(frame_form, text="Salario Anual (€):").grid(row=1, column=0, sticky='e', padx=5, pady=5)
        ttk.Entry(frame_form, textvariable=self.var_salario, width=15).grid(row=1, column=1, sticky='w', padx=5)

        ttk.Label(frame_form, text="Cargo:").grid(row=1, column=2, sticky='e', padx=5)
        # Combo con cargos típicos de eSports
        combo_cargo = ttk.Combobox(frame_form, textvariable=self.var_cargo, 
                                   values=["Head Coach", "Assistant Coach", "Analista", "Psicólogo", "Manager"], 
                                   state="readonly")
        combo_cargo.grid(row=1, column=3, sticky='w', padx=5)

        # Fila 2
        ttk.Label(frame_form, text="Especialidad:").grid(row=2, column=0, sticky='e', padx=5, pady=5)
        ttk.Entry(frame_form, textvariable=self.var_especialidad, width=30).grid(row=2, column=1, columnspan=3, sticky='w', padx=5)
        ttk.Label(frame_form, text="(Ej: Drafting, Mental, Macro Game, Logística)").grid(row=2, column=3, sticky='w', padx=5)

        # Botones
        frame_btns = ttk.Frame(frame_form)
        frame_btns.grid(row=3, column=0, columnspan=4, pady=10)

        ttk.Button(frame_btns, text="Alta Staff", command=self.accion_alta).pack(side='left', padx=5)
        ttk.Button(frame_btns, text="Actualizar", command=self.accion_actualizar).pack(side='left', padx=5)
        ttk.Button(frame_btns, text="Borrar", command=self.accion_borrar).pack(side='left', padx=5)
        ttk.Button(frame_btns, text="Limpiar", command=self.limpiar_form).pack(side='left', padx=5)

    def crear_tabla(self):
        """Crea el TreeView para listar el Staff."""
        frame_tabla = ttk.LabelFrame(self.frame, text="Cuerpo Técnico KOI", padding=10)
        frame_tabla.pack(fill='both', expand=True, padx=10, pady=5)

        columns = ("id", "nombre", "salario", "cargo", "especialidad")
        self.tree = ttk.Treeview(frame_tabla, columns=columns, show='headings', selectmode='browse')
        
        self.tree.heading("id", text="ID")
        self.tree.heading("nombre", text="Nombre")
        self.tree.heading("salario", text="Salario")
        self.tree.heading("cargo", text="Cargo")
        self.tree.heading("especialidad", text="Especialidad")

        self.tree.column("id", width=50)
        self.tree.column("nombre", width=150)
        self.tree.column("salario", width=80)
        self.tree.column("cargo", width=120)
        self.tree.column("especialidad", width=150)

        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.tree.bind("<<TreeviewSelect>>", self.cargar_formulario_desde_tabla)

    def accion_alta(self):
        try:
            nuevo_staff = StaffTecnico(
                self.var_id.get(),
                self.var_nombre.get(),
                float(self.var_salario.get()),
                self.var_cargo.get(),
                self.var_especialidad.get()
            )
            
            # Verificar duplicados
            for s in self.lista_staff:
                if s.id_miembro == nuevo_staff.id_miembro:
                    messagebox.showerror("Error", "ID repetido.")
                    return

            self.lista_staff.append(nuevo_staff)
            self.guardar_datos_json()
            self.actualizar_tabla()
            self.limpiar_form()
            messagebox.showinfo("Éxito", "Miembro del staff añadido.")
            
        except ValueError:
            messagebox.showerror("Error", "El salario debe ser numérico.")

    def accion_borrar(self):
        seleccion = self.tree.selection()
        if not seleccion:
            return
        
        id_borrar = self.tree.item(seleccion[0])['values'][0]
        self.lista_staff = [s for s in self.lista_staff if str(s.id_miembro) != str(id_borrar)]
        
        self.guardar_datos_json()
        self.actualizar_tabla()
        self.limpiar_form()
        messagebox.showinfo("Borrado", "Miembro eliminado.")

    def accion_actualizar(self):
        seleccion = self.tree.selection()
        if not seleccion:
            return

        id_objetivo = self.var_id.get()
        for s in self.lista_staff:
            if str(s.id_miembro) == str(id_objetivo):
                s.nombre_completo = self.var_nombre.get()
                s.salario_anual = float(self.var_salario.get())
                s.cargo = self.var_cargo.get()
                s.especialidad = self.var_especialidad.get()
                break
        
        self.guardar_datos_json()
        self.actualizar_tabla()
        messagebox.showinfo("Actualizado", "Datos modificados correctamente.")

    def cargar_formulario_desde_tabla(self, event):
        seleccion = self.tree.selection()
        if not seleccion:
            return
        vals = self.tree.item(seleccion[0])['values']
        
        self.var_id.set(vals[0])
        self.var_nombre.set(vals[1])
        self.var_salario.set(vals[2])
        self.var_cargo.set(vals[3])
        self.var_especialidad.set(vals[4])

    def actualizar_tabla(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for s in self.lista_staff:
            self.tree.insert("", "end", values=(s.id_miembro, s.nombre_completo, s.salario_anual, s.cargo, s.especialidad))

    def limpiar_form(self):
        self.var_id.set("")
        self.var_nombre.set("")
        self.var_salario.set(0.0)
        self.var_cargo.set("")
        self.var_especialidad.set("")

    def guardar_datos_json(self):
        data = []
        for s in self.lista_staff:
            diccionario = {
                "id": s.id_miembro,
                "nombre": s.nombre_completo,
                "salario": s.salario_anual,
                "cargo": s.cargo,
                "especialidad": s.especialidad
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
                self.lista_staff = []
                for d in data:
                    nuevo = StaffTecnico(d["id"], d["nombre"], d["salario"], d["cargo"], d["especialidad"])
                    self.lista_staff.append(nuevo)
        except Exception:
            pass # Si falla, lista vacía