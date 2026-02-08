"""
Módulo que define la clase StaffTecnico, heredada de KOI.
Para entrenadores, analistas y psicólogos.
"""

from clases.miembro import MiembroKOI

class StaffTecnico(MiembroKOI):
    """
    Clase para el cuerpo técnico del equipo.
    Hereda de MiembroKOI.
    """

    def __init__(self, id_miembro, nombre_completo, salario_anual, cargo, especialidad):
        """
        Constructor del Staff Técnico.

        Args:
            id_miembro (str): ID único.
            nombre_completo (str): Nombre real.
            salario_anual (float): Salario anual.
            cargo (str): Puesto (Head Coach, Assistant Coach, Analista...).
            especialidad (str): Área de dominio (Draft, Macro, Mental...).
        """
        super().__init__(id_miembro, nombre_completo, salario_anual)
        self.cargo = cargo
        self.especialidad = especialidad

    def es_head_coach(self):
        """
        Verifica si el miembro es el entrenador principal.

        Returns:
            bool: True si es Head Coach, False en caso contrario.
        """
        return self.cargo.lower() == "head coach"

    def __str__(self):
        """
        Sobrescribe el método string para incluir cargo.
        """
        base_info = super().__str__()
        return f"{base_info} | Cargo: {self.cargo}"