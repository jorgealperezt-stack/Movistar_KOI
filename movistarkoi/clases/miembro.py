"""
Módulo que define la clase padre MiembroKOI.
Representa a cualquier empleado del club de KOI.
"""

class MiembroKOI:
    """
    Clase base que representa a un miembro del equipo Movistar KOI.
    """

    def __init__(self, id_miembro, nombre_completo, salario_anual):
        """
        Constructor de la clase MiembroKOI.

        Args:
            id_miembro (str): Identificador único del empleado.
            nombre_completo (str): Nombre y apellidos reales.
            salario_anual (float): Salario bruto anual en euros.
        """
        self.id_miembro = id_miembro
        self.nombre_completo = nombre_completo
        self.salario_anual = salario_anual

    def calcular_coste_mensual(self):
        """
        Calcula el coste mensual del miembro para el club.

        Returns:
            float: El salario mensual aproximado.
        """
        return round(self.salario_anual / 12, 2)

    def __str__(self):
        """
        Representación en cadena del objeto.
        """
        return f"[{self.id_miembro}] {self.nombre_completo} - {self.salario_anual}€/año"