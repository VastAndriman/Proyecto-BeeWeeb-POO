import calendar
from datetime import datetime, timezone


def plazo_retiro(inscrito_en, ahora=None):
    """Devuelve el vencimiento y si aún se puede retirar la inscripción."""
    fecha = (inscrito_en if isinstance(inscrito_en, datetime)
             else datetime.fromisoformat(str(inscrito_en).replace("Z", "+00:00")))
    if fecha.tzinfo is None:
        raise ValueError("La fecha de inscripción debe incluir zona horaria")
    anio = fecha.year + (fecha.month == 12)
    mes = fecha.month % 12 + 1
    dia = min(fecha.day, calendar.monthrange(anio, mes)[1])
    limite = fecha.replace(year=anio, month=mes, day=dia)
    actual = ahora if ahora is not None else datetime.now(timezone.utc)
    if actual.tzinfo is None:
        raise ValueError("La fecha actual debe incluir zona horaria")
    return limite, actual <= limite


class InscripcionesController:
    "Operaciones del alumno; la identidad y los permisos se validan en la base."

    def __init__(self, db_client):
        self.db = db_client

    def catalogo(self):
        return self.db.catalogo_materias_estudiante()

    def inscribir(self, materia_id, curso_id):
        return self.db.inscribir_materia(materia_id, curso_id)

    def retirar(self, materia_id, curso_id):
        return self.db.retirar_materia(materia_id, curso_id)
