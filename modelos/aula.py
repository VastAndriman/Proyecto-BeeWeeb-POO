from conexion.supabase_client import SupabaseConnection

class Aula:
    def __init__(self, numero: str, capacidad: int, tipo: str, db_client=None):
        self.__numero = numero          # Atributo privado
        self.__capacidad = capacidad
        self.__tipo = tipo
        self.db = db_client

    def validar_aforo(self, cantidad_estudiantes: int) -> bool:
        return self >= cantidad_estudiantes

    def __ge__(self, cantidad_estudiantes):
        """Sobrecarga >= para comparar el aforo con un número de estudiantes."""
        if not isinstance(cantidad_estudiantes, int):
            return NotImplemented
        return self.__capacidad >= cantidad_estudiantes

    @property
    def capacidad(self):
        return self.__capacidad

    def aceptar(self, visitante):
        visitante.visitar_aula(self)

    def guardar(self):
        client = self.db if self.db is not None else SupabaseConnection.get_client()
        data = {
            "numero": self.__numero,
            "capacidad": self.__capacidad,
            "tipo": self.__tipo
        }
        client.table("aulas").insert(data).execute()
