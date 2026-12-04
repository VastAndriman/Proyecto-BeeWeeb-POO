# BeeWeek: sistema de gestión y validación educativa

**Universidad Laica Eloy Alfaro de Manabí**
**Facultad Ciencias de la Vida y Tecnología**
**Carrera:** Ingeniería de Software
**Asignatura:** Programación Orientada a Objetos
**Estudiante:** Yohan Barahona
**Periodo:** 2026-2
**Fecha:** 4 de diciembre de 2026

<!-- pagebreak -->

## Contenido

1. Resumen e introducción
2. Planteamiento del problema
3. Justificación
4. Objetivos
5. Alcance
6. Marco teórico y tecnologías
7. Análisis de requerimientos
8. Arquitectura
9. Modelado UML
10. Fundamentos de POO
11. Herencia, polimorfismo e inyección de dependencias
12. Principios SOLID
13. Patrones de diseño
14. Desarrollo e implementación
15. Funcionamiento por roles
16. Pruebas y evidencias visuales
17. Dificultades y soluciones
18. Conclusiones
19. Recomendaciones
20. Referencias y matriz de cumplimiento

<!-- pagebreak -->

## 1. Resumen e introducción

BeeWeek es una aplicación de escritorio para administrar recursos académicos y organizar horarios de una carrera de Ingeniería de Software. Un administrador registra aulas, docentes, materias, cursos y horarios; un docente consulta sus clases y registra asistencia; un estudiante consulta su calendario, se inscribe o retira de materias y revisa su asistencia. La aplicación usa Python y CustomTkinter para la interfaz, y Supabase PostgreSQL para conservar los datos. Su diseño utiliza programación orientada a objetos, MVC e inyección de dependencias, con patrones creacionales, estructurales y de comportamiento integrados en tareas concretas.

La versión de exposición tiene cinco docentes, cinco materias, dos cursos, dos aulas y diez horarios publicados. También se prepararon cuentas y registros ficticios para recorrer los tres roles sin usar datos académicos reales. El informe describe el problema, el diseño, el código, la validación y las limitaciones observadas.

## 2. Planteamiento del problema

La construcción manual de horarios obliga a revisar simultáneamente disponibilidad de docentes, aulas y paralelos. Si las listas están separadas, es fácil asignar dos clases en la misma aula a la misma hora, sobrepasar la capacidad o mostrar información desactualizada. Los estudiantes necesitan conocer sus materias y asistencia, mientras que cada docente debe acceder solo a sus propias clases. Se requiere una herramienta que concentre estas operaciones, registre los cambios y aplique reglas coherentes tanto en la interfaz como en la base de datos.

## 3. Justificación

BeeWeek reduce errores de planificación mediante una vista previa de disponibilidad y una validación final en Supabase. La segunda validación importa porque otra sesión puede modificar el horario después de que se cargó la pantalla. Los permisos por rol evitan que una cuenta estudiantil gestione recursos o consulte datos que no le corresponden. El proyecto permite aplicar conceptos de POO a un caso observable: entidades del dominio, responsabilidades separadas, polimorfismo, patrones y pruebas automatizadas.

## 4. Objetivos

**Objetivo general.** Desarrollar un sistema de escritorio para gestionar recursos y horarios académicos con validación de cruces, aforo, permisos y consulta diferenciada por rol.

**Objetivos específicos.**

1. Modelar personas, aulas, materias, cursos y horarios mediante clases y relaciones explícitas.
2. Registrar e iniciar sesión con cuentas de Administrador, Docente y Estudiante, aplicando permisos en la interfaz y el servidor.
3. Detectar intervalos incompatibles y capacidad insuficiente antes de publicar horarios.
4. Mostrar un calendario semanal y reportes exportables a CSV o PDF.
5. Vincular cuentas docentes a sus clases; permitir inscripciones, retiros y asistencia.
6. Aplicar patrones de diseño y comprobar reglas mediante pruebas automatizadas.

## 5. Alcance

El sistema gestiona una oferta académica de demostración con dos paralelos. Incluye recursos, horarios con estados Borrador, Publicado y Cancelado, inscripción de materias, asistencia y reportes. El administrador gestiona datos; el docente consulta sus clases y marca asistencia; el estudiante consulta y gestiona sus inscripciones conforme a las reglas de cupo y cruce.

BeeWeek no gestiona calificaciones, pagos, títulos ni correo institucional real. El formato del correo se comprueba, pero su existencia no se verifica. La aplicación depende de internet y de que el proyecto Supabase esté activo. La base de exposición reside en Supabase y no se recrea automáticamente al descargar el código desde GitHub.

## 6. Marco teórico y tecnologías

La POO organiza información y comportamiento en clases. La abstracción conserva los rasgos relevantes de cada entidad; el encapsulamiento restringe acceso al estado interno; la herencia reutiliza atributos y métodos; el polimorfismo permite que varias implementaciones respondan al mismo contrato. En BeeWeek, `Persona` es abstracta y `Usuario`, `Docente` y `Estudiante` la especializan. Los controladores reciben el cliente de datos por constructor, lo que permite probarlos con sustitutos.

| Tecnología | Uso en BeeWeek |
| --- | --- |
| Python 3.13 | Modelos, controladores y reglas de negocio. |
| CustomTkinter | Ventanas y controles visuales. |
| Supabase PostgreSQL | Persistencia, sesiones y funciones protegidas. |
| python-dotenv | Carga local de URL y clave pública desde `.env`. |
| ReportLab | Exportación de reportes PDF. |
| Pillow | Imágenes y recursos gráficos. |
| unittest | Pruebas automatizadas de reglas y componentes. |
| Git y GitHub | Versionado del código y documentación. |

## 7. Análisis de requerimientos

Los requisitos funcionales describen acciones observables del sistema. Los no funcionales describen condiciones de calidad y restricciones bajo las cuales se ejecutan esas acciones. Se enumeran por separado para que cada punto pueda comprobarse durante la sustentación.

**Requisitos funcionales implementados.**

| Código | Actor | Función y criterio de aceptación |
| --- | --- | --- |
| RF-01 | Todos | Iniciar sesión con usuario o correo y contraseña válidos; ante credenciales incorrectas, mostrar un error y no abrir el panel. |
| RF-02 | Todos | Registrar una cuenta pública como Docente o Estudiante; la pantalla de registro no permite asignarse el rol Administrador. |
| RF-03 | Todos | Cerrar sesión y regresar al acceso; una sesión cerrada no debe autorizar nuevas operaciones. |
| RF-04 | Todos | Mostrar opciones acordes al rol y rechazar en la base las operaciones que ese rol no tiene autorizadas. |
| RF-05 | Todos | Consultar el calendario semanal con los horarios publicados y sus datos académicos. |
| RF-06 | Administrador | Crear, consultar, editar y eliminar aulas; impedir números repetidos y capacidades inválidas. |
| RF-07 | Administrador | Gestionar docentes, estudiantes, materias y cursos que se utilizan al planificar clases. |
| RF-08 | Administrador | Crear un horario con día, hora inicial y final, aula, docente, materia y curso; informar si faltan datos o las horas son inválidas. |
| RF-09 | Administrador | Rechazar al guardar o publicar un horario si se cruza el aula, el docente o el curso, o si el aula no cubre el aforo requerido. |
| RF-10 | Administrador | Editar o eliminar horarios y gestionar sus estados Borrador, Publicado y Cancelado; solo Publicado aparece en el calendario. |
| RF-11 | Administrador | Buscar y filtrar el historial de horarios por día, estado, materia, docente, curso o aula. |
| RF-12 | Administrador | Consultar cuentas, cambiar roles y vincular una cuenta docente con su ficha; impedir que el registro público conceda permisos de administrador. |
| RF-13 | Administrador | Generar reportes de recursos y horarios, un resumen institucional y exportaciones en CSV o PDF. |
| RF-14 | Administrador | Consultar el resumen de asistencia por clase. |
| RF-15 | Docente | Ver únicamente sus clases asignadas y los estudiantes inscritos en ellas. |
| RF-16 | Docente | Registrar o corregir la asistencia de sus estudiantes por clase y fecha. |
| RF-17 | Estudiante | Ver materias disponibles e inscribirse; bloquear la inscripción cuando falte cupo o exista cruce de horario. |
| RF-18 | Estudiante | Retirarse de una materia inscrita y conservar el retiro en el historial. |
| RF-19 | Estudiante | Consultar su historial personal de asistencia. |

**Requisitos no funcionales y restricciones comprobables.**

| Código | Atributo | Criterio y evidencia |
| --- | --- | --- |
| RNF-01 | Seguridad | Los permisos se verifican en funciones SQL y políticas de la base, además del menú visual. Una llamada sin autorización debe ser rechazada. |
| RNF-02 | Integridad | Claves foráneas, restricciones y validaciones en Supabase impiden referencias inexistentes, cruces y aforo inválido incluso si se omite el formulario. |
| RNF-03 | Protección de credenciales | El archivo `.env` se excluye de Git; el cliente usa la clave pública y nunca contiene `service_role`. Las contraseñas no se guardan en el informe. |
| RNF-04 | Respuesta visual | Las consultas de red de las pantallas principales se ejecutan en segundo plano; la ventana muestra carga y bloquea el guardado mientras se procesa una operación. No se promete un tiempo fijo porque depende de la red. |
| RNF-05 | Usabilidad | Cada rol tiene su navegación; formularios y mensajes indican datos faltantes, conflictos y resultado de la operación. |
| RNF-06 | Mantenibilidad | El código separa vistas, controladores, modelos, conexión y reportes; `main.py` conecta las dependencias. Una regla de negocio puede cambiarse sin rehacer toda la pantalla. |
| RNF-07 | Verificabilidad | Las reglas se cubren con pruebas automatizadas locales y la conexión puede comprobarse con `test_conexion.py` sin escribir registros. |
| RNF-08 | Exportación segura | CSV neutraliza valores que podrían ejecutarse como fórmulas al abrir el archivo en una hoja de cálculo; PDF conserva una presentación legible. |
| RNF-09 | Plataforma y disponibilidad | La versión documentada se ejecuta con Python 3.13 y dependencias de `requirements.txt`; para autenticar y consultar datos necesita acceso a Supabase. No se ofrece modo sin conexión. |
| RNF-10 | Recuperación y respaldo | No hay recuperación de contraseña por correo ni respaldo automático garantizado en esta aplicación; el administrador debe conservar una copia externa de la base para la entrega. |

## 8. Arquitectura

BeeWeek sigue el flujo Vista → Controlador → Modelo y adaptador de datos → Supabase. `main.py` crea los controladores y los inyecta en las vistas. Una vista recibe la acción y presenta la respuesta; el controlador valida y coordina; los modelos representan conceptos del dominio; `BeeWeekClient` traduce las operaciones al SDK y adjunta la sesión.

![Esquema de arquitectura de BeeWeek](capturas/arquitectura_beeweek-1.png)

**Figura A.** Arquitectura de BeeWeek: tres roles, presentación, controladores, dominio y persistencia. Las flechas indican el flujo principal de una operación. El diagrama ampliado está en `docs/Diagrama_Arquitectura_BeeWeek.pdf`.

| Capa | Archivos | Responsabilidad |
| --- | --- | --- |
| Presentación | `main.py`, `vistas/`, `componentes/` | Formularios, navegación, calendario y mensajes. |
| Aplicación | `controladores/` | Reglas, coordinación y permisos de las operaciones. |
| Dominio | `modelos/`, `patrones_creacionales_beeweek.py` | Entidades, estado y construcción de horarios. |
| Adaptación y persistencia | `conexion/supabase_client.py`, `supabase_*.sql` | Sesiones, consultas y restricciones en PostgreSQL. |
| Reportes | `reportes/` | Resumen institucional y exportación. |
| Verificación | `tests/`, `test_conexion.py` | Pruebas locales y conexión de lectura. |

Las funciones SQL comprueban el rol además de ocultar opciones en la interfaz. Las migraciones que definen la base están enumeradas en el `README.md`. La configuración `.env` se entrega de forma separada para no publicar la clave. Solo se usa la clave pública, nunca `service_role`, en el cliente de escritorio.

## 9. Modelado UML

El primer diagrama representa `Persona` como clase abstracta y las tres clases hijas. Incluye atributos, operaciones, visibilidad (`+`, `#`, `-`), herencia y la referencia opcional del estudiante a un curso.

![Figura 1. UML de personas y roles](capturas/uml-1.png)

**Figura 1.** Diagrama de clases de personas y roles, elaborado a partir de `modelos/`.

El segundo diagrama relaciona `HorarioPreparado` con `Aula`, `Docente`, `Materia` y `Curso` por sus identificadores. `HorarioBuilder` crea el objeto preparado. En Supabase, los horarios tienen claves foráneas y validación de integridad. Las líneas discontinuas indican dependencias o referencias por identificador, no objetos anidados en memoria.

![Figura 2. UML de planificación de horarios](capturas/uml-2.png)

**Figura 2.** Diagrama de clases de planificación, elaborado a partir de `patrones_creacionales_beeweek.py` y `modelos/`. La versión ampliada se entrega también como `docs/Diagrama_UML_BeeWeek.pdf`.

## 10. Fundamentos de POO

`Persona` abstrae identificación, nombre, apellido y correo. Su método abstracto `obtener_tipo()` exige una implementación en las clases hijas. Los constructores `__init__` inicializan el estado de `Usuario`, `Docente`, `Estudiante` y `Aula`. Los atributos privados como `Aula.__capacidad` y `Usuario.__rol` se consultan mediante propiedades o métodos específicos.

La clase `Aula` contiene `validar_aforo(cantidad_estudiantes)`. También implementa `__ge__`: la expresión `aula >= cantidad` sobrecarga el operador `>=` para comparar el aforo. Python no implementa la sobrecarga de métodos por firmas distintas de la misma forma que Java; aquí se muestra una sobrecarga de operador real y comprobada por una prueba.

```python
class Aula:
    def __init__(self, numero, capacidad, tipo, db_client=None):
        self.__numero = numero
        self.__capacidad = capacidad  # Estado privado
        self.__tipo = tipo
        self.db = db_client

    def __ge__(self, cantidad_estudiantes):
        if not isinstance(cantidad_estudiantes, int):
            return NotImplemented
        return self.__capacidad >= cantidad_estudiantes

    def validar_aforo(self, cantidad_estudiantes):
        return self >= cantidad_estudiantes
```

El fragmento procede de `modelos/aula.py` y se presenta con comentarios explicativos. La prueba comprueba el límite de 40 plazas, un exceso de 41 y un tipo de dato inválido.

## 11. Herencia, polimorfismo e inyección de dependencias

`Usuario`, `Docente` y `Estudiante` heredan de `Persona`. Cada uno concreta `obtener_tipo()`, de modo que una llamada al método desde una referencia común produce un resultado propio. `EstrategiaExportacion` es una clase abstracta cuyo método `guardar()` es implementado por `ExportarCSV` y `ExportarPDF`; el exportador trabaja con cualquiera de ellas. Este es un contrato equivalente a una interfaz pequeña en Python.

`HorarioController(db_client=...)` acepta un cliente inyectado; si no se entrega uno, obtiene el cliente habitual. En pruebas se sustituye por un objeto simulado sin escribir en Supabase. `main.py` entrega las mismas instancias de controladores a las vistas y registra los observadores de cambios de horario.

```python
class HorarioController:
    def __init__(self, db_client=None):
        # Dependencia sustituible en pruebas.
        self.db = db_client if db_client is not None else SupabaseConnection.get_client()
        self._observadores = []
```

## 12. Principios SOLID

| Principio | Evidencia y límite |
| --- | --- |
| SRP: responsabilidad única | Las vistas presentan; los controladores coordinan; `ExportarPDF` y `ExportarCSV` escriben formatos específicos. `main.py` aún concentra parte de la composición y la pantalla inicial. |
| OCP: abierto/cerrado | Se puede crear otra `EstrategiaExportacion` sin cambiar el contrato de `ExportadorReporte`. |
| LSP: sustitución | `ExportarCSV` y `ExportarPDF` aceptan los mismos argumentos de `guardar()` y pueden intercambiarse. |
| ISP: interfaz segregada | `EstrategiaExportacion` exige una única operación, `guardar()`, sin métodos ajenos a ese propósito. |
| DIP: inversión de dependencias | Controladores reciben un cliente de datos inyectado y pueden probarse con dobles; no se define una interfaz formal para todos los controladores, por lo que la aplicación es parcial. |

## 13. Patrones de diseño

**Creacionales.** `SupabaseConnection` comparte el cliente con Singleton; `CreadorDocente` y `CreadorEstudiante` construyen el modelo concreto mediante Factory Method; `HorarioBuilder` reúne campos y valida antes de entregar un `HorarioPreparado`.

**Estructural.** `BeeWeekClient` y `BeeWeekQuery` funcionan como Adapter: envuelven el cliente genérico de Supabase y lo convierten en operaciones de BeeWeek que usan token de sesión, funciones protegidas y una lista controlada de tablas. La vista y los controladores no necesitan conocer los parámetros de cada RPC.

**De comportamiento.** `HorarioController` implementa Observer y notifica a Inicio, Calendario y Reportes cuando un cambio se confirma. `Borrador`, `Publicado` y `Cancelado` implementan State para permitir o impedir edición y visibilidad. `ExportadorReporte` aplica Strategy para CSV y PDF. `VisitanteResumenInstitucional` aplica Visitor al recorrer modelos académicos sin colocar el cálculo del reporte en cada modelo.

```python
class ExportadorReporte:
    def __init__(self, estrategia):
        self.estrategia = estrategia  # CSV o PDF

    def guardar(self, ruta, columnas, filas):
        self.estrategia.guardar(ruta, columnas, filas)
```

```python
def _notificar(self, cambio):
    # Solo se llama tras confirmar una creación, edición o eliminación.
    for observador in tuple(self._observadores):
        try:
            observador(cambio)
        except Exception:
            logging.getLogger(__name__).exception("Error al actualizar una vista")
```

Los fragmentos son explicativos y están basados en `reportes/estrategias_exportacion.py` y `controladores/horario_controller.py`. La implementación exacta se encuentra en GitHub.

## 14. Desarrollo e implementación

Primero se modelaron las entidades y sus relaciones; después se construyó la autenticación y se vinculó el cliente Supabase. La interfaz separó opciones por rol. La gestión de horarios incorporó validación de día, horas, aula, docente, materia y curso; la base añadió restricciones para aforo y cruces. Más adelante se añadieron estados, Observer, inscripciones, asistencia, reportes y consultas en segundo plano.

El flujo de creación de horario recoge el formulario, usa `HorarioBuilder` para comprobar que esté completo, consulta la disponibilidad y envía la operación a Supabase. Una vez guardada, `HorarioController` informa a los observadores. La agenda semanal muestra solo horarios publicados. Los borradores no ocupan el calendario hasta publicarse; un horario cancelado deja de aparecer.

Los reportes reutilizan datos de aulas y horarios. `VisitanteResumenInstitucional` calcula métricas. El resultado se entrega a una estrategia de exportación: CSV con separador `;` y protección contra fórmulas, o PDF con tabla formateada. Las operaciones de red se ejecutan sin bloquear la interfaz.

## 15. Funcionamiento por roles

**Administrador.** Accede a Inicio, Calendario, Registro de Horario, Gestión de Aulas, Docentes, Estudiantes, Materias y Cursos, Usuarios, Asistencia y Reportes. Puede revisar cuentas y vincular una cuenta docente con su ficha. Su cuenta personal `yohanbarahona` conserva el rol Administrador. No se incluye su contraseña en el informe.

**Docente.** Ve Inicio, Calendario, Mis clases y Asistencia. Una cuenta vinculada ve sus horarios y estudiantes inscritos; el profesor selecciona clase y fecha para cargar la lista y guardar estados de asistencia. Las cuentas de demostración están vinculadas a las fichas académicas correspondientes.

**Estudiante.** Ve Inicio, Calendario, Mis materias y Mi asistencia. Puede consultar cupos, inscribirse o retirarse según reglas; el historial de asistencia se muestra solo para su propia cuenta.

## 16. Pruebas y evidencias visuales

La suite local ejecutó **83 pruebas aprobadas**. Se verificaron reglas de horarios, permisos de interfaz, controladores, reportes, estados, inscripciones, asistencia y sobrecarga de aforo. `test_conexion.py` confirmó una consulta de solo lectura a Supabase. También se iniciaron sesiones reales de demostración con una cuenta docente y otra estudiantil y se abrieron sus pantallas. La cuenta personal de Administrador se abrió para documentar su panel. Las capturas siguientes son de la interfaz real; ilustran el resultado visible, pero una imagen por sí sola no prueba todas las operaciones de guardado.

![Figura 3. Pantalla de acceso de BeeWeek](capturas/01_login.png)

**Figura 3.** Inicio de sesión. Fuente: captura propia de BeeWeek.

**16.1 Administrador.** El menú incluye Inicio, Calendario, planificación de horarios, recursos, cuentas, asistencia y reportes. Las capturas de esta sección se tomaron en la sesión real de Administrador; se recortó la zona inferior donde aparece el correo personal. Muestran las pantallas y controles disponibles sin modificar registros de la base.

![Figura 4. Panel del Administrador](capturas/07_admin_dashboard.png)

**Figura 4.** Panel de Inicio de la cuenta Administrador con dos aulas y diez horarios activos. Fuente: captura real de BeeWeek.

![Figura 5. Registro de horarios del Administrador](capturas/admin_horarios.png)

**Figura 5.** Registro de Horario: selección de día, horas, docente, aula, materia, curso y estado. La vista valida disponibilidad y aforo antes de guardar.

![Figura 6. Gestión de aulas del Administrador](capturas/admin_aulas.png)

**Figura 6.** Gestión de Aulas: formulario, búsqueda, listado y botones para añadir, modificar o eliminar un aula.

![Figura 7. Gestión de docentes del Administrador](capturas/admin_docentes.png)

**Figura 7.** Gestión Docentes: registro y consulta de las cinco fichas docentes de demostración.

![Figura 8. Gestión de estudiantes del Administrador](capturas/admin_estudiantes.png)

**Figura 8.** Gestión Estudiantes: registro, búsqueda y listado de las cinco fichas estudiantiles de demostración.

![Figura 9. Materias y cursos del Administrador](capturas/admin_materias_cursos.png)

**Figura 9.** Materias y Cursos: formularios de alta y listados de asignaturas y paralelos.

![Figura 10. Gestión de usuarios del Administrador](capturas/admin_usuarios.png)

**Figura 10.** Gestión de Usuarios: cambio de rol y vinculación de una cuenta Docente con su ficha académica. La captura no muestra una operación de cambio ejecutada.

![Figura 11. Reportes del Administrador](capturas/admin_reportes.png)

**Figura 11.** Reportes: vista generada de los diez horarios de demostración y selección del formato de exportación.

![Figura 12. Resumen de asistencia del Administrador](capturas/admin_asistencia.png)

**Figura 12.** Asistencia: resumen por clase con conteos de presentes, ausentes, atrasados y justificados.

**16.2 Docente.** La cuenta vinculada consulta sus clases y abre el control de asistencia. Comparte la vista de Inicio y Calendario descrita en esta sección.

![Figura 13. Clases del docente de demostración](capturas/02_docente_clases.png)

**Figura 13.** La cuenta docente vinculada ve su clase y los alumnos inscritos. Fuente: captura propia de BeeWeek.

![Figura 14. Control de asistencia docente](capturas/03_docente_asistencia.png)

**Figura 14.** Selección de clase y fecha para cargar la lista de asistencia. Fuente: captura propia de BeeWeek. La imagen muestra la pantalla antes de pulsar «Cargar estudiantes».

**16.3 Estudiante.** La cuenta de prueba ve las materias inscritas, puede retirarse y consulta su propio historial de asistencia. La captura de Calendario se tomó con este rol.

![Figura 15. Inscripción de materias del estudiante](capturas/04_estudiante_materias.png)

**Figura 15.** Materias disponibles e inscripciones de la cuenta estudiante. Fuente: captura propia de BeeWeek.

![Figura 16. Historial de asistencia estudiantil](capturas/05_estudiante_asistencia.png)

**Figura 16.** Historial personal con cinco registros de ejemplo. Fuente: captura propia de BeeWeek.

![Figura 17. Calendario semanal](capturas/06_calendario.png)

**Figura 17.** Calendario con diez horarios publicados. Fuente: captura propia de BeeWeek.

Las imágenes cubren las pantallas principales de los tres roles. Las acciones de escritura se verifican mediante pruebas y restricciones de base; una captura de un formulario no demuestra por sí sola que se haya guardado un cambio.

## 17. Dificultades y soluciones

| Dificultad | Solución y estado |
| --- | --- |
| Evitar cruces con cambios de varias sesiones | Vista previa local y validación final en Supabase. Implementado. |
| Evitar que la ventana se congele | Consultas de red en segundo plano y carga de vistas cuando se abren. Implementado. |
| Separar permisos por rol | Menús diferenciados y funciones SQL con sesión y comprobación de rol. Implementado. |
| Relacionar cuenta y ficha docente | Vinculación autorizada por Administrador y consulta de clases propias. Implementado. |
| Demostrar sin correo universitario real | Cuentas ficticias; no se envía correo ni se verifica su existencia. Limitación conocida. |
| Mantener datos para exposición | Base con horarios, inscripciones y asistencias ficticias. Persisten en Supabase; respaldo completo pendiente. |

## 18. Conclusiones

BeeWeek cumple su objetivo académico de organizar recursos y horarios con restricciones de cruce y aforo, además de mostrar operaciones distintas para Administrador, Docente y Estudiante. La clase abstracta `Persona`, los modelos, los controladores y las estrategias de exportación permiten señalar en el código abstracción, encapsulamiento, herencia, polimorfismo e inyección de dependencias. Singleton, Factory Method, Builder, Adapter, Observer, State, Strategy y Visitor se vinculan con casos de uso observables.

Las 83 pruebas aprobadas y las consultas reales proporcionan evidencia de las reglas implementadas; las capturas muestran los tres roles. No se afirma una verificación manual exhaustiva de cada pantalla. La falta de verificación de correo, recuperación de contraseña y respaldo completo limita el uso institucional real, pero no impide la demostración académica prevista.

## 19. Recomendaciones

Antes de exponer, iniciar sesión con las tres cuentas elegidas, revisar que Supabase esté activo, abrir el calendario y generar un reporte. Si el proyecto se trasladará a otra computadora, configurar `.env` con la URL y la clave pública; no subir contraseñas ni `service_role`. Para un uso posterior fuera del aula, añadir recuperación de cuenta, verificación de correo y respaldos de base de datos.

<!-- pagebreak -->

## 20. Referencias y matriz de cumplimiento

**Fuentes del proyecto:** repositorio `https://github.com/VastAndriman/Proyecto-BeeWeeb-POO`; `README.md`; `docs/DOCUMENTACION_TECNICA.md`; archivos `modelos/`, `controladores/`, `vistas/`, `conexion/`, `reportes/` y `tests/`. La estructura del presente informe toma como orientación el documento de exposición compartido por un compañero, pero el contenido, funciones y capturas corresponden a BeeWeek.

| Criterio de la rúbrica | Evidencia en este informe |
| --- | --- |
| Enfoque y objetivo | Secciones 1 a 5. |
| Abstracción y modelado | Secciones 9 y 10; diagramas UML del PDF. |
| Clases, relaciones, encapsulamiento y sobrecarga | Secciones 9 y 10; modelos y prueba de aforo. |
| Herencia, polimorfismo e inyección | Sección 11. |
| SOLID | Sección 12, con alcance y límites. |
| Patrones creacional, estructural y de comportamiento | Sección 13, con clases concretas. |
| Funcionamiento | Secciones 14 a 16 y capturas. |
| Desarrollo y código comentado | Secciones 10 a 14. |
| Dificultades, análisis y conclusiones | Secciones 17 a 19. |
| Exposición oral y vestimenta | Deben cumplirse durante la sustentación; no se acreditan con el PDF. |
