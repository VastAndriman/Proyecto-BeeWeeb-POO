# BeeWeek: documentación técnica

## Objetivo y alcance

BeeWeek es una aplicación de escritorio en Python para administrar recursos académicos, organizar horarios, validar cruces y aforo, consultar el calendario, inscribir estudiantes, registrar asistencia y exportar reportes. La interfaz usa CustomTkinter y los datos persisten en Supabase PostgreSQL.

## Componentes

| Capa | Ubicación | Responsabilidad |
| --- | --- | --- |
| Composición e interfaz | `main.py`, `vistas/`, `componentes/` | Construir pantallas, recibir acciones, mostrar resultados y ejecutar consultas de red sin bloquear la ventana. |
| Controladores | `controladores/` | Validar entradas, coordinar casos de uso y llamar a la capa de datos. |
| Modelos | `modelos/` | Representar usuarios, personas, recursos académicos y estados de horario. |
| Datos | `conexion/supabase_client.py`, `supabase_*.sql` | Compartir el cliente y ejecutar consultas o funciones protegidas de la base. |
| Reportes | `reportes/` | Crear el resumen institucional y exportarlo a CSV o PDF. |
| Pruebas | `tests/`, `test_conexion.py` | Comprobar reglas locales y conexión de solo lectura. |

El flujo habitual es **Vista → Controlador → Modelo/cliente Supabase → función o tabla protegida → respuesta a la Vista**. `main.py` inyecta los controladores en las vistas y crea cada módulo cuando se abre.

## Datos y reglas

- **Usuarios y sesión:** el registro permite Docente o Estudiante. Un Administrador puede cambiar roles y vincular una cuenta Docente con su ficha académica. La aplicación emplea sesiones temporales y el servidor comprueba los permisos.
- **Recursos académicos:** aulas, docentes, estudiantes, materias y cursos alimentan la creación de horarios. La relación entre estudiantes y cursos permite identificar el paralelo.
- **Horarios:** contienen día, inicio y fin, aula, docente, materia, curso y estado. La validación evita intervalos inválidos, cruces y exceso de capacidad. Borrador no aparece en el calendario; Publicado sí; Cancelado deja de mostrarse.
- **Inscripciones:** el estudiante puede inscribirse o retirarse. La base revisa cupos y cruces, y conserva el historial de retiros.
- **Asistencia:** el docente consulta alumnos de sus clases y marca el estado por fecha. El estudiante ve su historial y el administrador un resumen.

Las migraciones `supabase_*.sql` se aplican en el orden indicado en el [README](../README.md). El código del repositorio no contiene la base ya poblada: los datos de exposición residen en el proyecto Supabase conectado.

## Patrones de diseño implementados

| Patrón | Clase o módulo | Uso concreto |
| --- | --- | --- |
| MVC | `vistas/`, `controladores/`, `modelos/`, `main.py` | Separa interacción, coordinación y datos. |
| Singleton | `SupabaseConnection` en `conexion/supabase_client.py` | Reutiliza un cliente de Supabase. |
| Factory Method | `CreadorDocente`, `CreadorEstudiante` en `patrones_creacionales_beeweek.py` | Crea el modelo concreto mediante una interfaz común. |
| Builder | `HorarioBuilder` en `patrones_creacionales_beeweek.py` | Reúne y valida los campos antes de preparar un horario. |
| Observer | `HorarioController` y sus suscripciones en `main.py` | Notifica cambios confirmados a Inicio, Calendario y Reportes. |
| State | `modelos/estado_horario.py` | Define comportamiento y transiciones de Borrador, Publicado y Cancelado. |
| Strategy | `reportes/estrategias_exportacion.py` | Cambia entre exportación CSV y PDF. |
| Visitor | `reportes/visitante_resumen.py` | Calcula métricas al recorrer modelos académicos. |

## Seguridad y límites conocidos

- `.env` contiene la URL y la clave **pública** de Supabase. Nunca se debe incluir una clave `service_role` en el cliente de escritorio ni subir `.env` a Git.
- La interfaz limita opciones por rol y las funciones SQL vuelven a verificar permisos. El ocultamiento visual por sí solo no es la protección.
- Las contraseñas de las cuentas de demostración están en un archivo local externo al repositorio. No deben aparecer en capturas ni en entregables.
- El correo institucional se valida por formato, pero **no se verifica su existencia**. No hay recuperación de contraseña por correo en esta versión.
- La aplicación necesita conexión con el proyecto Supabase activo. La base de datos de demostración no se recrea solo con clonar GitHub.
- No se ha generado un respaldo completo de la base. Antes de la entrega, debe exportarse por separado si se requiere conservar sus datos.

## Instalación, ejecución y pruebas

Con Python 3.13 en Windows:

```powershell
py -m pip install -r requirements.txt
Copy-Item .env.example .env
# Edita .env con la URL y la clave pública del proyecto.
py main.py
```

Después de aplicar las migraciones y configurar la conexión:

```powershell
py -m unittest discover -s tests -q
py test_conexion.py
```

La primera orden prueba reglas locales sin modificar Supabase. La segunda comprueba la conexión mediante una consulta de solo lectura. La [guía de exposición](GUIA_EXPOSICION.md) describe el recorrido por los tres roles.
