import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from main import BeeWeekApp


class PermisosUiTests(unittest.TestCase):
    def test_cambio_de_horario_actualiza_vistas_abiertas(self):
        calendario = Mock()
        reportes = Mock()
        app = SimpleNamespace(
            rol_actual="Administrador",
            vistas={"dashboard": Mock(), "calendario": calendario, "reportes": reportes},
            actualizar_metricas=Mock(),
        )

        BeeWeekApp._actualizar_inicio_tras_horario(app, "creado")
        BeeWeekApp._actualizar_calendario_tras_horario(app, "creado")
        BeeWeekApp._invalidar_reporte_tras_horario(app, "creado")

        app.actualizar_metricas.assert_called_once_with()
        calendario.cargar_horarios.assert_called_once_with()
        reportes._invalidar_reporte.assert_called_once_with()

    def test_modulo_se_crea_al_abrirlo_y_no_se_recarga_dos_veces(self):
        dashboard = SimpleNamespace(pack=Mock(), pack_forget=Mock())
        calendario = SimpleNamespace(pack=Mock(), pack_forget=Mock(), cargar_horarios=Mock())
        app = SimpleNamespace(
            rol_actual="Administrador", vistas={"dashboard": dashboard},
            _crear_vista=Mock(return_value=calendario),
        )

        BeeWeekApp.cambiar_vista(app, "calendario")

        app._crear_vista.assert_called_once_with("calendario")
        calendario.cargar_horarios.assert_not_called()
        BeeWeekApp.cambiar_vista(app, "calendario")
        calendario.cargar_horarios.assert_called_once_with()

    def test_estudiante_no_crea_modulos_de_gestion(self):
        dashboard = SimpleNamespace(pack=Mock(), pack_forget=Mock())
        calendario = SimpleNamespace(pack=Mock(), pack_forget=Mock(), cargar_horarios=Mock())
        app = SimpleNamespace(
            rol_actual="Estudiante", vistas={"dashboard": dashboard},
            _crear_vista=Mock(return_value=calendario),
        )

        BeeWeekApp.cambiar_vista(app, "horarios")

        app._crear_vista.assert_called_once_with("calendario")
        self.assertNotIn("horarios", app.vistas)

    def test_estudiante_puede_abrir_mis_materias(self):
        dashboard = SimpleNamespace(pack=Mock(), pack_forget=Mock())
        materias = SimpleNamespace(pack=Mock(), pack_forget=Mock())
        app = SimpleNamespace(
            rol_actual="Estudiante", vistas={"dashboard": dashboard},
            _crear_vista=Mock(return_value=materias),
        )
        BeeWeekApp.cambiar_vista(app, "mis_materias")
        app._crear_vista.assert_called_once_with("mis_materias")

    def test_docente_solo_puede_abrir_mis_clases(self):
        dashboard = SimpleNamespace(pack=Mock(), pack_forget=Mock())
        clases = SimpleNamespace(pack=Mock(), pack_forget=Mock())
        app = SimpleNamespace(
            rol_actual="Docente", vistas={"dashboard": dashboard},
            _crear_vista=Mock(return_value=clases),
        )
        BeeWeekApp.cambiar_vista(app, "mis_clases")
        app._crear_vista.assert_called_once_with("mis_clases")

    def test_gestion_se_oculta_para_estudiante_y_se_recupera_para_admin(self):
        botones = {name: Mock() for name in (
            "btn_horarios", "btn_aulas", "btn_docentes",
            "btn_estudiantes", "btn_academico", "btn_reportes", "btn_usuarios",
        )}
        app = SimpleNamespace(rol_actual="Estudiante", **botones)
        app.btn_mis_materias = Mock()
        app.btn_mis_clases = Mock()
        app.btn_asistencia = Mock()
        BeeWeekApp._aplicar_permisos_visuales(app)
        for boton in botones.values():
            boton.grid_remove.assert_called_once_with()
        app.btn_mis_materias.grid.assert_called_once_with()
        app.btn_mis_clases.grid_remove.assert_called_once_with()
        app.btn_asistencia.grid.assert_called_once_with(row=5)

        app.rol_actual = "Administrador"
        BeeWeekApp._aplicar_permisos_visuales(app)
        for boton in botones.values():
            boton.grid.assert_called_once_with()
        app.btn_mis_materias.grid_remove.assert_called_once_with()
        app.btn_mis_clases.grid_remove.assert_called_with()
        app.btn_asistencia.grid.assert_called_with(row=11)

    def test_accesos_rapidos_solo_se_muestran_al_administrador(self):
        botones = {name: Mock() for name in (
            "btn_horarios", "btn_aulas", "btn_docentes", "btn_estudiantes",
            "btn_academico", "btn_reportes", "btn_usuarios",
        )}
        acciones = Mock()
        info = Mock()
        app = SimpleNamespace(
            rol_actual="Estudiante", admin_actions_frame=acciones,
            dashboard_info_frame=info, **botones,
        )
        app.btn_mis_materias = Mock()
        app.btn_mis_clases = Mock()
        app.btn_asistencia = Mock()

        BeeWeekApp._aplicar_permisos_visuales(app)
        acciones.pack_forget.assert_called_once()
        app.rol_actual = "Administrador"
        BeeWeekApp._aplicar_permisos_visuales(app)
        acciones.pack.assert_called_once_with(
            fill="x", padx=30, pady=(10, 0), before=info,
        )

    def test_cerrar_sesion_descarta_vistas_del_rol_anterior(self):
        dashboard = Mock()
        asistencia = Mock()
        app = SimpleNamespace(
            auth_controller=Mock(), vistas={"dashboard": dashboard, "asistencia": asistencia},
            rol_actual="Administrador", mostrar_login=Mock(),
        )
        BeeWeekApp.cerrar_sesion(app)
        self.assertEqual(list(app.vistas), ["dashboard"])
        asistencia.pack_forget.assert_called_once_with()
        asistencia.destroy.assert_called_once_with()
        asistencia._parent_frame.destroy.assert_called_once_with()
        app.auth_controller.cerrar_sesion.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
