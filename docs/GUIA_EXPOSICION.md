# BeeWeek: guía para la exposición

## Antes de empezar

1. Comprueba que hay internet y que el proyecto BeeWeeb aparece activo en Supabase.
2. Desde la carpeta del proyecto ejecuta `py main.py`.
3. Ten a mano el archivo local `C:\Users\Javier\Documents\beeweek_credenciales_demo.txt`. Contiene las contraseñas de prueba y **no se sube a GitHub ni se proyecta**.
4. Entra primero con tu cuenta habitual `yohanbarahona`, que conserva el rol Administrador.

La base preparada para la exposición contiene 5 docentes, 5 materias de Ingeniería de Software, 2 paralelos, 2 aulas, 10 horarios publicados, 5 estudiantes de prueba, 25 inscripciones y 25 registros de asistencia. Son datos ficticios.

## Recorrido sugerido: 8 a 10 minutos

| Tiempo | Rol y pantalla | Qué mostrar | Qué explicar |
| --- | --- | --- | --- |
| 0–2 min | Administrador, Inicio y Calendario | Métricas y clases de lunes a viernes | Los horarios publicados se consultan desde Supabase. |
| 2–4 min | Administrador, Registro de Horario | Selección de aula, docente, curso y vista previa de disponibilidad | La aplicación comprueba aforo y cruces; la base los vuelve a validar al guardar. No es necesario crear otro horario durante la exposición. |
| 4–5 min | Administrador, Gestión de Usuarios | Cuentas docentes vinculadas a fichas académicas | El registro público no crea administradores; solo una cuenta administradora puede cambiar roles y vincular docentes. |
| 5–6 min | Administrador, Reportes | Resumen Institucional y exportación CSV o PDF | Strategy selecciona el formato y Visitor calcula el resumen sin mezclarlo con los modelos. |
| 6–8 min | Docente `demo_sofia`, Mis clases y Asistencia | Su clase y lista de alumnos | Cada docente consulta solo sus clases; puede registrar asistencia por fecha. |
| 8–10 min | Estudiante `demo_camila`, Mis materias y Mi asistencia | Cinco materias inscritas y su historial | El estudiante consulta sus datos y puede retirarse o inscribirse sujeto a cupos y cruces. |

Para cambiar de rol, pulsa **Cerrar sesión** e inicia con la siguiente cuenta. Consulta las contraseñas en el archivo local; no están incluidas en esta guía.

## Guion corto para explicar el diseño

- **MVC:** `vistas/` recoge acciones y muestra resultados; `controladores/` valida y coordina; `modelos/` representa los datos. `main.py` conecta las piezas.
- **Singleton, Factory Method y Builder:** se usan para compartir el cliente de Supabase, crear personas según su tipo y preparar horarios completos.
- **Observer:** cuando cambia un horario, `HorarioController` avisa a Inicio, Calendario y Reportes para actualizar o invalidar su contenido.
- **State:** un horario puede ser Borrador, Publicado o Cancelado. Solo los publicados aparecen en el calendario.
- **Strategy:** Reportes puede exportar el mismo resultado como CSV o PDF.
- **Visitor:** el Resumen Institucional recorre aulas, docentes, cursos y horarios para reunir métricas.

## Preguntas que podrían hacerte

**¿Dónde se guardan los datos?** En Supabase. La interfaz Python usa la URL y la clave pública configuradas en `.env`; las contraseñas de las cuentas se validan mediante funciones de base de datos y no se guardan en el repositorio.

**¿Cómo evitan dos clases en la misma aula y hora?** Se comprueba antes de enviar el formulario y se vuelve a validar en Supabase al guardar. Así también se contemplan cambios de otra sesión.

**¿Por qué un estudiante no ve la gestión de usuarios?** La interfaz oculta esa opción según el rol y las funciones protegidas de la base comprueban el permiso otra vez.

**¿El correo de prueba tiene que existir?** La versión actual no verifica el correo ni envía mensajes. Los correos de las cuentas de demostración son ficticios.

## Verificación rápida antes de presentar

```powershell
py -m unittest discover -s tests -q
py test_conexion.py
py main.py
```

Si falla la conexión, comprueba internet, que Supabase esté activo y que `.env` tenga la URL y la clave pública correctas. No compartas `.env` ni el archivo de contraseñas.
