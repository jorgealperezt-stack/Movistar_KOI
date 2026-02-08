"""
Módulo que define la clase Jugador, heredada de MiembroKOI.
Específico para los players del roster de LEC.
"""

from clases.miembro import MiembroKOI

class Jugador(MiembroKOI):
    """
    Clase que representa a un jugador profesional de League of Legends.
    Hereda de KOI.
    """

    def __init__(self, id_miembro, nombre_completo, salario_anual, nickname, rol, nacionalidad):
        """
        Constructor de la clase Jugador.

        Args:
            id_miembro (str): ID único.
            nombre_completo (str): Nombre real.
            salario_anual (float): Salario anual.
            nickname (str): Alias en el juego (ej. Elyoya).
            rol (str): Posición (Top, Jungla, Mid, ADC, Support).
            nacionalidad (str): País de origen.
        """
        super().__init__(id_miembro, nombre_completo, salario_anual)
        self.nickname = nickname
        self.rol = rol
        self.nacionalidad = nacionalidad

    def get_ficha_tecnica(self):
        """
        Devuelve un resumen técnico del jugador para las pantallas de carga.

        Returns:
            str: Resumen con Apodo, Rol y Nacionalidad.
        """
        return f"Summoner: {self.nickname} | Lane: {self.rol} ({self.nacionalidad})"

    def __str__(self):
        base_info = super().__str__()
        return f"{base_info} | Nick: {self.nickname} | Rol: {self.rol}"
    