# BeeWeek

Aplicación de escritorio para registrar recursos académicos y crear horarios con
validación de cruces y aforo.

Para la entrega, consulta la [guía de exposición](docs/GUIA_EXPOSICION.md) y la
[documentación técnica](docs/DOCUMENTACION_TECNICA.md).
El [informe final](docs/Informe_Final_BeeWeek_POO.pdf) resume el problema,
requerimientos, arquitectura, modelado, código, pruebas y conclusiones.
El [UML ampliado](docs/Diagrama_UML_BeeWeek.pdf) muestra la herencia de
personas y las relaciones usadas al construir los horarios.
El [diagrama de arquitectura](docs/Diagrama_Arquitectura_BeeWeek.pdf) muestra
los tres roles y el recorrido por las capas del sistema.

## Instalación

1. Instala Python 3.13 y las dependencias: `py -m pip install -r requirements.txt`
   en Windows (`python -m pip install -r requirements.txt` en otros sistemas).
2. Copia `.env.example` a `.env` y coloca la URL y la clave pública de Supabase.
   La clave `service_role` nunca debe ir en esta aplicación.
3. Ejecuta `py main.py` en Windows (`python main.py` en otros sistemas).

## Migración de la base existente

Antes de ejecutar esta versión de BeeWeek, haz una copia de seguridad en Supabase
y aplica en su SQL Editor, en este orden:

1. `supabase_login.sql`: restringe la tabla de usuarios y habilita funciones de
   registro e inicio de sesión. Conserva las cuentas existentes y cambia su hash
   antiguo a bcrypt cuando cada persona inicia sesión correctamente. Desactiva
   las dos cuentas de ejemplo cuyas contraseñas estaban publicadas en el
   script anterior; no afecta a las cuentas personales.
2. `supabase_relaciones.sql`: añade la relación opcional entre estudiante y curso,
   las claves foráneas de horarios y una validación de cruces y aforo en la base.
3. `supabase_horario_restricciones.sql`: exige datos completos y valores válidos
   para horarios, cursos y aulas.
4. `supabase_sesiones_academicas.sql`: crea sesiones temporales para el login y
   protege las seis tablas academicas con RLS y sin acceso directo de la clave
   publica. Esta migracion y el cliente Python actualizado deben usarse juntos.
5. `supabase_roles_academicos.sql`: solo Administrador puede registrar recursos
   y horarios. Docente y Estudiante consultan el calendario; no pueden ver la
   lista de estudiantes y de docentes solo reciben los nombres necesarios.
6. `supabase_aulas_unicas.sql`: retira una copia sin uso del aula 101 y evita
   repetir números de aula.
7. `supabase_edicion_recursos.sql`: permite a Administrador editar y eliminar
   aulas y horarios; mantiene las validaciones de aforo y cruces en Supabase.
8. `supabase_estados_horario.sql`: añade Borrador, Publicado y Cancelado. Los
   horarios existentes quedan Publicados; conserva las restricciones de roles y
   valida aforo y cruces al publicar un borrador.
9. `supabase_indice_sesiones.sql`: indexa la relación entre sesiones y usuarios.
10. `supabase_gestion_usuarios.sql`: permite al administrador cambiar roles desde
    BeeWeek, registra el cambio y cierra las sesiones anteriores de esa cuenta.
11. `supabase_inscripciones.sql`: registra inscripciones y retiros del estudiante,
    comprueba cupos y cruces de horario, y conserva el historial de retiros.
12. `supabase_clases_docente.sql`: vincula una cuenta a su ficha docente solo con
    autorización del administrador y muestra únicamente sus clases y alumnos.
13. `supabase_asistencia.sql`: permite al docente marcar asistencia por fecha;
    el estudiante ve su historial y el administrador un resumen por clase.
14. `supabase_plazo_retiro.sql`: permite al estudiante retirarse solo durante
    el primer mes calendario desde su inscripción. Una reinscripción después
    de un retiro inicia un plazo nuevo.

Las migraciones se aplican de forma transaccional con la herramienta de Supabase.
Si alguna falla, revisa el mensaje y corrige el problema antes de iniciar la
aplicación actualizada. No ejecutes de nuevo el
antiguo script de autenticación que permitía consultar la tabla de usuarios.

## Comprobaciones

- `py -m unittest discover -s tests -v` ejecuta las pruebas locales sin modificar
  la base (`python` en lugar de `py` fuera de Windows).
- `py test_conexion.py` comprueba la conexión sin crear registros.

En **Reportes**, genera primero la vista de horarios o aulas, elige **CSV** o
**PDF** y pulsa **Exportar reporte**. CSV se abre en Excel y mantiene la
protección frente a fórmulas; PDF permite compartir el reporte formateado.
El tipo **Resumen Institucional** agrega aulas, docentes, cursos y horas
semanales de horarios publicados.

## Uso ágil del horario

Inicio, Calendario, Registro de Horario, Reportes y acceso cargan datos de red
en segundo plano. La pantalla indica cuándo está cargando y bloquea los
botones de guardado mientras se envía una operación. En Registro de Horario,
el historial se puede buscar por materia, docente, curso o aula y filtrar por
día y estado sin hacer nuevas consultas.

Al elegir día, horas, aula, docente y curso aparece una **vista previa de
disponibilidad** con el aforo o el primer cruce detectado. Esta vista usa los
datos cargados; Supabase valida otra vez al guardar para contemplar cambios
hechos por otra persona.

## Demostración de los tres roles

La base BeeWeeb usada para la exposición tiene datos ficticios: cinco docentes,
cinco materias de Ingeniería de Software, dos paralelos, dos aulas y diez
horarios publicados. Cinco cuentas docentes están vinculadas a sus fichas y
cinco estudiantes tienen materias y asistencia de ejemplo. Las contraseñas de
estas cuentas se guardan **fuera del repositorio** en
`C:\Users\Javier\Documents\beeweek_credenciales_demo.txt`.

1. **Administrador:** entra con tu cuenta habitual. En Gestión de Usuarios
   puedes revisar las cuentas docentes y sus vínculos. En Asistencia se muestra
   un resumen. En Reportes puedes exportar CSV o PDF.
2. **Estudiante:** entra, por ejemplo, con `demo_camila`. En Mis materias verás
   sus inscripciones. Puedes retirarte durante el primer mes desde la fecha
   de inscripción y volver a inscribirte si hay cupo; Mi asistencia conserva
   los registros de clases anteriores.
3. **Docente:** entra, por ejemplo, con `demo_sofia`. Mis clases muestra sus
   horarios y alumnos. En Asistencia selecciona una clase y carga estudiantes;
   la fecha se propone según el día de esa clase. Puedes corregir el estado de
   asistencia y guardarlo.

No compartas el archivo de contraseñas al subir el proyecto. El registro
público solo ofrece Docente y Estudiante; los cambios de rol los autoriza un
Administrador desde Gestión de Usuarios.

En el plan gratuito de Supabase no hay copia automática diaria de la base.
Antes de la entrega final, exporta una copia con `supabase db dump` si tienes
configurada la CLI y la contraseña de la base. Consulta la guía oficial:
https://supabase.com/docs/guides/platform/backups

## Patrones creacionales

- **Singleton:** `SupabaseConnection.get_client()` comparte el cliente de Supabase.
- **Factory Method:** `CreadorDocente` y `CreadorEstudiante` crean los modelos
  concretos; las vistas de registro usan su método común `registrar()`.
- **Builder:** `HorarioBuilder` prepara un `HorarioPreparado` completo antes de
  que `HorarioController` consulte aforo y cruces y lo guarde.

La implementación está en `patrones_creacionales_beeweek.py`. Se puede ejecutar
`python patrones_creacionales_beeweek.py` para ver una demostración sin conexión
ni cambios en la base. Las pruebas de integración local están en
`tests/test_patrones_creacionales.py`.

## Arquitectura MVC

Las pantallas siguen el flujo **Vista → Controlador → Modelo/datos**. Por ejemplo,
`AulasView` recoge el formulario y muestra la respuesta; `AulasController`
valida los valores y coordina las operaciones; `Aula` representa el recurso y
se usa al guardarlo. `main.py` crea el controlador y se lo entrega a la vista.

Docentes, Estudiantes, el resumen de Inicio y Reportes también obtienen sus
datos mediante controladores. Estudiantes reutiliza la lista de cursos ya
cargada para mostrar el paralelo sin consultar dos veces al abrir la pantalla.

## Patrón de comportamiento: Observer

`HorarioController` avisa a sus observadores cuando Supabase confirma la
creación, edición o eliminación de un horario. `BeeWeekApp` suscribe tres
acciones: actualizar Inicio, sincronizar el Calendario si ya está abierto e
invalidar el reporte anterior para no exportar datos desactualizados. Una
operación rechazada no genera aviso. Los observadores se registran con
`suscribir()` y pueden retirarse con `desuscribir()`.

## Patrón de comportamiento: Strategy

`ExportadorReporte` recibe `ExportarCSV` o `ExportarPDF` y guarda las mismas
columnas y filas con el formato elegido. La implementación está en
`reportes/estrategias_exportacion.py`; la selección se hace en Reportes.

## Patrón de comportamiento: Visitor

`VisitanteResumenInstitucional` recorre los modelos `Aula`, `Docente`, `Curso`
y `HorarioPreparado` mediante `aceptar()`. Calcula capacidad, estudiantes
previstos y horas semanales sin mezclar esos cálculos con la persistencia de
cada modelo. El controlador prepara los modelos y Reportes muestra el
«Resumen Institucional», exportable a CSV o PDF.

## Patrón de comportamiento: State

En Registro de Horario puedes guardar un horario **Publicado** o **Borrador**.
Un borrador no ocupa el aula en el calendario; al publicarlo, Supabase revisa
cruces y aforo otra vez. Un horario publicado se puede **Cancelar** y deja de
aparecer en el calendario y los reportes. Un cancelado no se puede editar ni
reactivar. `modelos/estado_horario.py` define estas acciones y la base aplica
las mismas restricciones aunque alguien intente cambiar el estado fuera de la
interfaz.

El acceso a las tablas academicas requiere una sesion iniciada y permisos por
rol. Como el registro permite un correo institucional sin verificar su
existencia, usa datos ficticios para la demostracion. La aplicacion tampoco
ofrece recuperacion de contraseña.
