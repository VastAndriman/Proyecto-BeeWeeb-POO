# Diagrama de clases de BeeWeek

El diagrama refleja las clases Python principales. Las relaciones de `HorarioPreparado` con `Aula`, `Docente`, `Materia` y `Curso` se guardan mediante identificadores (`*_id`), respaldados por claves foráneas en Supabase. No se representan como objetos anidados en memoria.

```mermaid
classDiagram
    direction TB

    class Persona {
        <<abstract>>
        #identificacion: str
        #nombre: str
        #apellido: str
        #email: str
        +get_nombre_completo() str
        +obtener_tipo()* str
    }
    class Usuario {
        -id: int
        -username: str
        -rol: str
        -activo: bool
        +guardar(contrasena_plana)
        +obtener_tipo() str
    }
    class Docente {
        -especialidad: str
        +guardar()
        +aceptar(visitante)
        +obtener_tipo() str
    }
    class Estudiante {
        -matricula: str
        -carrera: str
        -curso_id: int
        +guardar()
        +obtener_tipo() str
    }
    class Aula {
        -numero: str
        -capacidad: int
        -tipo: str
        +validar_aforo(cantidad) bool
        +guardar()
    }
    class Materia {
        +nombre: str
        +creditos: int
        +semestre: int
        +guardar()
    }
    class Curso {
        +paralelo: str
        +num_estudiantes: int
        +guardar()
    }
    class HorarioPreparado {
        +dia: str
        +hora_inicio: str
        +hora_fin: str
        +aula_id: int
        +docente_id: int
        +materia_id: int
        +curso_id: int
        +para_guardar() dict
    }
    class HorarioBuilder {
        -datos: dict
        +dia(valor) HorarioBuilder
        +horas(inicio, fin) HorarioBuilder
        +aula(id) HorarioBuilder
        +docente(id) HorarioBuilder
        +materia(id) HorarioBuilder
        +curso(id) HorarioBuilder
        +construir() HorarioPreparado
    }

    Persona <|-- Usuario
    Persona <|-- Docente
    Persona <|-- Estudiante
    HorarioBuilder ..> HorarioPreparado : construye
    HorarioPreparado --> Aula : aula_id
    HorarioPreparado --> Docente : docente_id
    HorarioPreparado --> Materia : materia_id
    HorarioPreparado --> Curso : curso_id
    Estudiante --> Curso : curso_id
```

`Persona` demuestra abstracción y herencia. `HorarioBuilder` construye `HorarioPreparado`. Las asociaciones de horario corresponden a las relaciones de la base; la referencia del estudiante a curso determina su paralelo. El diagrama se puede visualizar directamente en GitHub o en un editor compatible con Mermaid.
