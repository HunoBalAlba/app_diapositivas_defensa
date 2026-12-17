from __future__ import annotations

from typing import Tuple

import reflex as rx

from ..estados.estado_presentacion import (
    EstadoPresentacion,
    IMAGEN_ARQUITECTURA_SOFTWARE,
    IMAGEN_CASO_USO,
    IMAGEN_DIAGRAMA_ER,
    IMAGEN_EVALUACION,
    IMAGEN_INTRODUCCION_CARRERAS,
    IMAGEN_POR_DEFECTO,
    IMAGEN_QR_DIAPOSITIVAS,
    IMAGEN_QR_MANUAL_TECNICO,
    IMAGEN_QR_SSAINSTEIN,
    LOGO_INFORMATICA,
    LOGO_UMSA,
    VIDEO_ASIGNACION_NOTAS,
    VIDEO_INCRIBIR_PARALELO,
    VIDEO_INICIO_SESION,
    VIDEO_PARALELO_HORARIO,
    VIDEO_RECORD_ACADEMICO,
    VIDEO_TODO_PROCESO,
    VIDEO_VERIFICACION,
)
from .controles_presentacion import (
    barra_numeros_diapositivas_inferior,
    barra_temporizador_hover,
    listener_teclado_global,
    pagina_configuracion,
    zonas_laterales_navegacion,
)
from .visor_imagen import _espacio_imagen
from .visor_video import _espacio_video

OBJETIVOS_ESPECIFICOS: Tuple[Tuple[str, str], ...] = (
    (
        "Primer objetivo",
        "Recopilar información de trabajo del personal académico y administrativo del INSTEIN para definir con claridad las necesidades y reglas de evaluación.",
    ),
    (
        "Segundo objetivo",
        "Diseñar una base de datos relacional ordenada que proteja la integridad de los registros, evite borrados definitivos y bloquee actas ya cerradas.",
    ),
    (
        "Tercer objetivo",
        "Desarrollar una aplicación web con vistas adaptadas a cada perfil institucional para registrar notas y descargar el historial académico en PDF.",
    ),
    (
        "Cuarto objetivo",
        "Automatizar la consolidación de notas bimestrales y anuales con nota mínima de 61 puntos, incorporando control de permisos, sesiones y auditoría.",
    ),
)

ROLES_INSTITUCIONALES: Tuple[Tuple[str, str, str], ...] = (
    ("Super Administrador", "Administración técnica", "Gestiona usuarios y auditoría del sistema."),
    ("Director General", "Nivel ejecutivo", "Supervisa indicadores globales de aprobación, reprobación y abandono."),
    ("Director Académico", "Supervisión académica", "Organiza carreras, paralelos y horarios, revisa actas"),
    ("Secretaría", "Gestión administrativa", "Registra estudiantes, los vincula a su carrera y realiza las inscripciones en paralelos."),
    ("Docente", "Gestión en aula", "Registra notas de los 5 criterios por bimestre y consolida el acta de su materia."),
    ("Estudiante", "Consulta personal", "Revisa sus horarios, calificaciones por bimestre, historial académico y récord en PDF."),
)

REQUERIMIENTOS_FUNCIONALES: Tuple[Tuple[str, str], ...] = (
    ("Organización académica", "Administración de periodos académicos, carreras técnicas, asignaturas, paralelos y horarios sin cruces."),
    ("Inscripción de estudiantes", "Vinculación del estudiante a su carrera e inscripción en paralelos verificando cupos y creando su acta de notas."),
    ("Registro de calificaciones", "Carga de notas bimestrales en cinco criterios evaluativos (de 0 a 100 puntos), de forma manual."),
    ("Consolidación y cierre de actas", "Cálculo automático del promedio anual con nota mínima de aprobación de 61 puntos y bloqueo tras el cierre oficial."),
    ("Historial académico y récord PDF", "Consulta completa de materias aprobadas, reprobadas o pendientes y descarga del récord académico en PDF."),
)

REQUERIMIENTOS_NO_FUNCIONALES: Tuple[Tuple[str, str], ...] = (
    ("Facilidad de uso", "Interfaz web clara, adaptable a distintos tamaños de pantalla y enfocada en las tareas diarias de cada perfil."),
    ("Rendimiento y disponibilidad", "Respuestas ágiles en consultas y generación de reportes PDF, disponible desde cualquier navegador web."),
    ("Seguridad y confidencialidad", "Control estricto por rol, contraseñas cifradas, manejo seguro de sesiones y protección frente a accesos indebidos."),
    ("Integridad y respaldo de datos", "Validación de rangos de notas, conservación lógica de registros eliminados."),
)

REGLAS_ACADEMICAS: Tuple[Tuple[str, str], ...] = (
    ("Escala y nota mínima", "Todas las calificaciones se expresan de 0 a 100 puntos; el estudiante aprueba con una nota mínima de 61 puntos."),
    ("Evaluación en cuatro bimestres", "Cada bimestre evalúa asistencia (10), práctica en aula (20), investigación (20), trabajo práctico (20) y evaluación (30)."),
    ("Cierre de actas de notas", "Una vez que el acta es revisada y cerrada, sus notas quedan bloqueadas para evitar modificaciones posteriores."),
    ("Conservación de información", "Los registros administrativos utilizan eliminación lógica para preservar el historial académico y de auditoría."),
)

CAPAS_ARQUITECTURA: Tuple[Tuple[str, str, str], ...] = (
    ("Capa de Presentación", "Pantallas y componentes web", "Muestra las vistas de cada rol, planillas de calificaciones y descarga de récords PDF."),
    ("Capa de Negocio", "Estados y servicios", "Aplica las reglas académicas, calcula promedios, controla permisos y cierra actas."),
    ("Acceso a Datos", "Repositorios y modelos", "Organiza las consultas y validaciones antes de guardar información en la base de datos."),
    ("Persistencia", "PostgreSQL", "Almacena de forma estructurada usuarios, carreras, horarios, inscripciones, notas y auditoría."),
)

PRUEBAS_REALIZADAS: Tuple[Tuple[str, str], ...] = (
    ("Acceso y control de permisos", "Se comprobó que cada usuario ingrese solo a los módulos de su rol y que los intentos no autorizados sean bloqueados."),
    ("Horarios e inscripciones", "Se verificó la creación de paralelos sin cruces de horario y la inscripción validando carrera y cupos disponibles."),
    ("Cálculo de notas y nota mínima", "Se validó la suma de los 5 criterios por bimestre y la aprobación automática a partir de 61 puntos."),
    ("Cierre de actas e historial académico", "Se confirmó que un acta cerrada no admite cambios y que el historial académico y récord PDF reflejan los datos reales."),
)

CONCLUSIONES_PUNTOS: Tuple[Tuple[str, str], ...] = (
    (
        "clipboard-check",
        "Centraliza las calificaciones bimestrales y actas finales bajo la escala de 0 a 100 con nota mínima de aprobación de 61 puntos.",
    ),
    (
        "shield-check",
        "Aplica control de acceso por perfil, bloqueo de actas cerradas y trazabilidad mediante historial académico y auditoría.",
    ),
    (
        "file-check-2",
        "Facilita la consulta del historial académico y la emisión inmediata del récord en PDF para apoyar la toma de decisiones.",
    ),
)

RECOMENDACIONES_PUNTOS: Tuple[Tuple[str, str], ...] = (
    (
        "smartphone",
        "Evaluar en futuras etapas aplicaciones móviles nativas para consultas ágiles de horarios y calificaciones.",
    ),
    (
        "trending-up",
        "Incorporar análisis de datos académicos para identificar oportunamente estudiantes con riesgo de reprobación.",
    ),
)


def _texto_tabla(texto: str, *, negrita: bool = False) -> rx.Component:
    return rx.text(
        texto,
        size=EstadoPresentacion.tam_cuerpo,
        weight="bold" if negrita else "regular",
    )


def _tarjeta_texto(encabezado: str, cuerpo: str) -> rx.Component:
    return rx.card(
        rx.vstack(
            rx.heading(encabezado, size=EstadoPresentacion.tam_subtitulo),
            rx.text(cuerpo, size=EstadoPresentacion.tam_cuerpo),
            spacing="2",
            align_items="start",
        ),
        size="3",
        width="100%",
    )


def _tam_icono_proporcional(tam: int | str, base: int = 20) -> int:
    """Calcula un tamaño en píxeles proporcional al tamaño de texto."""
    mapa_tamanos = {
        "1": 16,
        "2": 18,
        "3": 20,
        "4": 22,
        "5": 26,
        "6": 30,
        "7": 34,
        "8": 40,
        "9": 48,
    }
    if isinstance(tam, int):
        return max(16, tam)
    return mapa_tamanos.get(str(tam), base)


def _item_con_icono(
    icono: str,
    desc: str,
    color_tema: str,
    tam_icono: int = 18,
) -> rx.Component:
    """Renderiza un punto con icono proporcional al texto de la descripción."""
    return rx.hstack(
        rx.box(
            rx.icon(
                tag=icono,
                size=tam_icono,
                color=rx.color(color_tema, 10),
            ),
            padding_top="2px",
            flex_shrink="0",
        ),
        rx.text(
            desc,
            size=EstadoPresentacion.tam_cuerpo,
            line_height="1.5",
            width="100%",
        ),
        spacing="3",
        align="start",
        width="100%",
    )


def _tarjeta_resumen_cierre(
    titulo: str,
    icono_cabecera: str,
    color_tema: str,
    puntos: Tuple[Tuple[str, str], ...] | list[tuple[str, str]],
    tam_icono_cabecera: int = 20,
    tam_icono_item: int = 18,
) -> rx.Component:
    """Tarjeta reutilizable para bloques de conclusiones o recomendaciones."""
    return rx.card(
        rx.vstack(
            rx.hstack(
                rx.icon(
                    tag=icono_cabecera,
                    size=tam_icono_cabecera,
                    color=rx.color(color_tema, 10),
                ),
                rx.heading(
                    titulo,
                    size=EstadoPresentacion.tam_subtitulo,
                ),
                spacing="2",
                align="center",
            ),
            rx.divider(),
            *[
                _item_con_icono(
                    icono=icono,
                    desc=desc,
                    color_tema=color_tema,
                    tam_icono=tam_icono_item,
                )
                for icono, desc in puntos
            ],
            spacing="3",
            align_items="start",
            width="100%",
        ),
        size="3",
        width="100%",
    )


def _diapositiva_01_portada() -> rx.Component:
    return rx.card(
        rx.vstack(
            rx.hstack(
                rx.image(
                    src=LOGO_UMSA,
                    alt="Logo UMSA",
                    width="50px",
                    height="64px",
                ),
                rx.vstack(
                    rx.text("UNIVERSIDAD MAYOR DE SAN ANDRÉS", size=EstadoPresentacion.tam_cuerpo, weight="bold"),
                    rx.text(
                        "FACULTAD DE CIENCIAS PURAS Y NATURALES · CARRERA DE INFORMÁTICA",
                        size=EstadoPresentacion.tam_nota,
                    ),
                    spacing="1",
                    align="center",
                ),
                rx.image(
                    src=LOGO_INFORMATICA,
                    alt="Logo Carrera de Informática",
                    width="76px",
                    height="64px",
                    object_fit="cover",
                    border_radius="8px",
                ),
                justify="between",
                align="center",
                width="100%",
                wrap="wrap",
            ),
            rx.divider(),
            rx.badge("PROYECTO DE GRADO", size="3", radius="full", color_scheme=EstadoPresentacion.color_acento),
            rx.heading("SOFTWARE DE SEGUIMIENTO ACADÉMICO", size=EstadoPresentacion.tam_titulo, align="center"),
            rx.heading(
                "CASO: INSTITUTO TECNOLÓGICO INTEGRAL SAN ANTONIO DE PADUA (INSTEIN)",
                size=EstadoPresentacion.tam_subtitulo,
                align="center",
                color=rx.color("gray", 11),
            ),
            rx.text(
                "Proyecto de Grado para optar al Título de Licenciatura en Informática (Mención en Ingeniería de Sistemas Informáticos)",
                size=EstadoPresentacion.tam_cuerpo,
                align="center",
            ),
            rx.hstack(
                rx.text("Postulante: Hugo Balvoa Albarracin", size=EstadoPresentacion.tam_cuerpo, weight="bold"),
                rx.text("·", size=EstadoPresentacion.tam_cuerpo),
                rx.text("Tutora: M.Sc. Madelina Loza Soliz", size=EstadoPresentacion.tam_cuerpo, weight="bold"),
                spacing="3",
                wrap="wrap",
                justify="center",
            ),
            rx.text("Nuestra Señora de La Paz - Bolivia - 2026", size=EstadoPresentacion.tam_nota, color=rx.color("gray", 10)),
            spacing="4",
            align="center",
            width="100%",
            padding="1rem",
        ),
        size="3",
        width="100%",
    )


def _diapositiva_02_contexto_antecedentes() -> rx.Component:
    return rx.vstack(
        rx.heading("1. Contexto Institucional y Antecedentes", size=EstadoPresentacion.tam_titulo),
        rx.grid(
            rx.vstack(
                _tarjeta_texto(
                    "El Instituto INSTEIN (El Alto)",
                    "Cuenta con más de 15 años de trayectoria educativa en dos sedes, formando profesionales a nivel Técnico Superior (3 años) y Técnico Medio (2 años) bajo resoluciones ministeriales vigentes.",
                ),
                spacing="3",
                width="100%",
            ),
            _espacio_imagen(
                IMAGEN_INTRODUCCION_CARRERAS,
                "Carreras técnicas profesionales del INSTEIN",
                "Imagen tomada de la página de Facebook del INSTEIN: https://www.facebook.com/Instein.sap?locale=es_LA",
                altura="440px",
            ),
            columns="2",
            gap="1rem",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_03_problema() -> rx.Component:
    return rx.vstack(
        rx.heading("2. Problemática Identificada", size=EstadoPresentacion.tam_titulo),
        rx.card(
            rx.vstack(
                rx.badge("Pregunta central", size="2", color_scheme="red"),
                rx.text(
                    "¿Cómo articular el control de calificaciones, el cierre de actas de notas y la emisión de reportes para facilitar la toma de decisiones oportunas en el INSTEIN?",
                    size=EstadoPresentacion.tam_cuerpo,
                    weight="bold",
                ),
                spacing="2",
                align_items="start",
            ),
            size="3",
            width="100%",
        ),
        rx.grid(
            _tarjeta_texto(
                "Demoras y duplicidad de trabajo",
                "Las planillas en Excel y documentos impresos pasan manualmente por distintas oficinas, retrasando el cierre de actas y la entrega del historial académico.",
            ),
            _tarjeta_texto(
                "Consolidación y control de cambios",
                "La revisión manual de notas bimestrales frente a la nota mínima de 61 puntos dificulta detectar reprobaciones a tiempo y saber quién modificó cada registro.",
            ),
            columns="2",
            gap="1rem",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_04_objetivos() -> rx.Component:
    return rx.vstack(
        rx.heading("3. Objetivo General y Objetivos Específicos", size=EstadoPresentacion.tam_titulo),
        rx.card(
            rx.vstack(
                rx.badge("Objetivo General", size="2", color_scheme=EstadoPresentacion.color_acento),
                rx.text(
                    "Desarrollar un software de seguimiento académico para el INSTEIN, orientado al control de calificaciones y actas de notas, para apoyar la toma de decisiones de los directores académicos.",
                    size=EstadoPresentacion.tam_cuerpo,
                    weight="bold",
                ),
                spacing="2",
                align_items="start",
            ),
            size="3",
            width="100%",
        ),
        rx.grid(
            *[
                rx.card(
                    rx.vstack(
                        rx.badge(titulo, size="2", radius="full", color_scheme=EstadoPresentacion.color_acento),
                        rx.text(desc, size=EstadoPresentacion.tam_cuerpo),
                        spacing="2",
                        align_items="start",
                    ),
                    size="2",
                    width="100%",
                )
                for titulo, desc in OBJETIVOS_ESPECIFICOS
            ],
            columns="2",
            gap="1rem",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_05_alcance_limites() -> rx.Component:
    return rx.vstack(
        rx.heading("4. Alcance y Límites del Proyecto", size=EstadoPresentacion.tam_titulo),
        rx.grid(
            _tarjeta_texto(
                "Alcance",
                "El proyecto abarcó el desarrollo del software de seguimiento académico para el INSTEIN. El software incluye gestión de usuarios, carreras, horarios, inscripciones, registro de notas bimestrales, cierre de actas y descarga del historial académico en PDF.",
            ),
            _tarjeta_texto(
                "Límites",
                "El software se limitó exclusivamente a los procesos académicos mencionados. Quedaron fuera del alcance los módulos administrativos de cobros y contabilidad, control de asistencia diaria, y la migración de archivos históricos antiguos.",
            ),
            columns="2",
            gap="1rem",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_06_metodologia() -> rx.Component:
    return rx.vstack(
        rx.heading("5. Metodología de Trabajo", size=EstadoPresentacion.tam_titulo),
        rx.grid(
            rx.vstack(
                _tarjeta_texto(
                    "Desarrollo estructurado por etapas",
                    "Se aplicó el modelo en cascada con retroalimentación: levantamiento de requerimientos funcionales y no funcionales, diseño del sistema y base de datos, programación, pruebas de verificación y puesta en marcha.",
                ),
                _tarjeta_texto(
                    "Análisis y modelado de procesos",
                    "Mediante entrevistas y revisión de actas reales se modelaron los flujos actuales y se diseñaron los diagramas de casos de uso, secuencia, actividades y despliegue.",
                ),
                spacing="3",
                width="100%",
            ),
            rx.vstack(
                _espacio_imagen(
                    IMAGEN_CASO_USO,
                    "Diagrama de casos de uso del sistema",
                    "Interacción de perfiles administrativos, docentes y estudiantes con los módulos académicos.",
                    altura="140px",
                ),
                _espacio_imagen(
                    IMAGEN_EVALUACION,
                    "Diagram de autenticación de usuarios",
                    "Secuencia de registro de un nuevo usuario mediante verificación de cédula de identidad y persistencia en base de datos.",
                    altura="140px",
                ),
            ),
            columns="2",
            gap="1rem",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_07_roles_institucionales() -> rx.Component:
    return rx.vstack(
        rx.heading("6. Rol y Responsabilidades en el Sistema", size=EstadoPresentacion.tam_titulo),
        rx.table.root(
            rx.table.header(
                rx.table.row(
                    rx.table.column_header_cell(_texto_tabla("Perfil", negrita=True)),
                    rx.table.column_header_cell(_texto_tabla("Nivel", negrita=True)),
                    rx.table.column_header_cell(_texto_tabla("Funciones principales", negrita=True)),
                )
            ),
            rx.table.body(
                *[
                    rx.table.row(
                        rx.table.cell(_texto_tabla(rol, negrita=True)),
                        rx.table.cell(
                            rx.badge(
                                rx.text(nivel, size=EstadoPresentacion.tam_nota),
                                variant="soft",
                            )
                        ),
                        rx.table.cell(_texto_tabla(alcance)),
                    )
                    for rol, nivel, alcance in ROLES_INSTITUCIONALES
                ]
            ),
            width="100%",
            size="2",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_08_requerimientos_funcionales() -> rx.Component:
    return rx.vstack(
        rx.heading("7. Requerimientos Funcionales Principales", size=EstadoPresentacion.tam_titulo),
        rx.grid(
            *[
                rx.card(
                    rx.vstack(
                        rx.text(titulo, size=EstadoPresentacion.tam_cuerpo, weight="bold"),
                        rx.text(desc, size=EstadoPresentacion.tam_nota),
                        spacing="1",
                        align_items="start",
                    ),
                    size="2",
                    width="100%",
                )
                for titulo, desc in REQUERIMIENTOS_FUNCIONALES
            ],
            columns="2",
            gap="0.85rem",
            width="100%",
        ),
        spacing="3",
        width="100%",
    )


def _diapositiva_09_reglas_y_calidad_requerida() -> rx.Component:
    return rx.vstack(
        rx.heading("8. Reglas de negocio, requerimientos no funcionales", size=EstadoPresentacion.tam_titulo),
        rx.grid(
            rx.card(
                rx.vstack(
                    rx.badge("Reglas de evaluación", size="2", color_scheme=EstadoPresentacion.color_acento),
                    *[
                        rx.vstack(
                            rx.text(titulo, size=EstadoPresentacion.tam_cuerpo, weight="bold"),
                            rx.text(desc, size=EstadoPresentacion.tam_nota),
                            spacing="1",
                            align_items="start",
                        )
                        for titulo, desc in REGLAS_ACADEMICAS
                    ],
                    spacing="3",
                    align_items="start",
                    width="100%",
                ),
                size="3",
                width="100%",
            ),
            rx.card(
                rx.vstack(
                    rx.badge("Requerimientos no funcionales", size="2", color_scheme="grass"),
                    *[
                        rx.vstack(
                            rx.text(titulo, size=EstadoPresentacion.tam_cuerpo, weight="bold"),
                            rx.text(desc, size=EstadoPresentacion.tam_nota),
                            spacing="1",
                            align_items="start",
                        )
                        for titulo, desc in REQUERIMIENTOS_NO_FUNCIONALES
                    ],
                    spacing="3",
                    align_items="start",
                    width="100%",
                ),
                size="3",
                width="100%",
            ),
            columns="2",
            gap="1rem",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_10_flujos_clave() -> rx.Component:
    return rx.vstack(
        rx.heading("9. Procesos Principales del Sistema", size=EstadoPresentacion.tam_titulo),
        rx.grid(
            _tarjeta_texto(
                "Inscripción y apertura automática de acta",
                "Al inscribir a un estudiante en un paralelo, el sistema verifica su carrera, cupos disponibles y que no exista duplicidad, creando de inmediato su acta de notas.",
            ),
            _tarjeta_texto(
                "Asignación docente a paralelo y asignacion de horario",
                "Al programar materias de lunes a sábado, se valida automáticamente que ni el docente ni el paralelo tengan choques en la misma franja horaria.",
            ),
            _tarjeta_texto(
                "Evaluación bimestral y cierre oficial",
                "El docente registra las 5 notas por bimestre; el sistema calcula el promedio anual frente a la nota mínima de 61 puntos y bloquea el acta al cerrarla.",
            ),
            _tarjeta_texto(
                "Historial académico y récord en PDF",
                "El estudiante y las autoridades consultan el historial completo por carrera y generan el récord académico en formato PDF listo para impresión o descarga.",
            ),
            columns="2",
            gap="1rem",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_11_arquitectura() -> rx.Component:
    return rx.vstack(
        rx.heading("10. Arquitectura del Software", size=EstadoPresentacion.tam_titulo),
        rx.grid(
            rx.table.root(
                rx.table.header(
                    rx.table.row(
                        rx.table.column_header_cell(_texto_tabla("Capa", negrita=True)),
                        rx.table.column_header_cell(_texto_tabla("Función principal", negrita=True)),
                    )
                ),
                rx.table.body(
                    *[
                        rx.table.row(
                            rx.table.cell(_texto_tabla(f"{capa} ({modulos})", negrita=True)),
                            rx.table.cell(_texto_tabla(resp)),
                        )
                        for capa, modulos, resp in CAPAS_ARQUITECTURA
                    ]
                ),
                width="100%",
                size="2",
            ),
            _espacio_imagen(
                IMAGEN_ARQUITECTURA_SOFTWARE,
                "Diagrama de arquitectura en capas (Reflex + Python + PostgreSQL)",
                "Representación de la arquitectura en capas del software de seguimiento académico del INSTEIN",
                altura="350px",
            ),
            columns="2",
            gap="1rem",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_12_modelo_datos() -> rx.Component:
    return rx.vstack(
        rx.heading("11. Diseño de la Base de Datos Relacional", size=EstadoPresentacion.tam_titulo),
        rx.grid(
            rx.vstack(
                _tarjeta_texto(
                    "Usuarios y seguridad",
                    "Organiza los datos personales, cuentas de acceso, vinculación con Google, roles y sesiones activas",
                ),
                _tarjeta_texto(
                    "Académico y calificaciones",
                    "Relaciona periodos, carreras, asignaturas, paralelos, horarios, inscripciones, actas finales y las notas detalladas de los cuatro bimestres.",
                ),
                _tarjeta_texto(
                    "Controles de integridad",
                    "Aplica llaves únicas, validación de rangos de nota (0 a 100), eliminación lógica e impedimento de edición sobre actas cerradas.",
                ),
                spacing="3",
                width="100%",
            ),
            _espacio_imagen(
                IMAGEN_DIAGRAMA_ER,
                "Diagrama Entidad-Relación ",
                "Diagrama Entidad-Relación de la base de datos del software de seguimiento académico del INSTEIN",
                altura="450px",
            ),
            columns="2",
            gap="1rem",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_13_implementacion_gestion() -> rx.Component:
    return rx.vstack(
        rx.heading("12. Software implementado: Acceso y validacion de datos", size=EstadoPresentacion.tam_titulo),
        rx.grid(
            _espacio_video(
                VIDEO_INICIO_SESION,
                "Creación de cuenta de usuario, e Inicio de sesión",
                "Acceso con credenciales o Google, validación en dos pasos, administración de roles y control de sesiones.",
                altura="210px",
            ),
            _espacio_video(
                VIDEO_VERIFICACION,
                " verificación y gestión de usuarios",
                " administración de roles.",
                altura="210px",
            ),
            columns="2",
            gap="1rem",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_13_a_implementacion_gestion() -> rx.Component:
    return rx.vstack(
        rx.heading("13. Software implementado: Gestión Académica", size=EstadoPresentacion.tam_titulo),
        rx.grid(
            _espacio_video(
                VIDEO_PARALELO_HORARIO,
                "Paralelos, horarios",
                "Organización de paralelos por carrera, asignación de horarios sin cruces.",
                altura="210px",
            ),
            _espacio_video(
                VIDEO_INCRIBIR_PARALELO,
                "Inscripciones",
                "Inscripción de estudiantes con control de cupos.",
                altura="210px",
            ),
            columns="2",
            gap="1rem",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_14_implementacion_notas_pdf() -> rx.Component:
    return rx.vstack(
        rx.heading("14. Sistema Implementado: Notas, Actas y Récord PDF", size=EstadoPresentacion.tam_titulo),
        rx.grid(
            _espacio_video(
                VIDEO_ASIGNACION_NOTAS,
                "Planilla docente y cierre de actas",
                "Registro manual o por archivo Excel de los 5 criterios bimestrales, cálculo de nota final (>= 61 aprueba) y cierre oficial del acta.",
                altura="210px",
            ),
            _espacio_video(
                VIDEO_RECORD_ACADEMICO,
                "Historial académico y récord en PDF",
                "Consulta del avance curricular por carrera y descarga directa del récord académico oficial en formato PDF.",
                altura="210px",
            ),
            columns="2",
            gap="1rem",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_15_pruebas() -> rx.Component:
    return rx.vstack(
        rx.heading("15. Pruebas y Verificación Funcional", size=EstadoPresentacion.tam_titulo),
        rx.text(
            "Se realizaron pruebas unitarias sobre los cálculos de notas, pruebas de integración entre la interfaz y PostgreSQL, y pruebas funcionales con usuarios:",
            size=EstadoPresentacion.tam_cuerpo,
        ),
        rx.table.root(
            rx.table.header(
                rx.table.row(
                    rx.table.column_header_cell(_texto_tabla("Área evaluada", negrita=True)),
                    rx.table.column_header_cell(_texto_tabla("Resultado comprobado", negrita=True)),
                )
            ),
            rx.table.body(
                *[
                    rx.table.row(
                        rx.table.cell(_texto_tabla(area, negrita=True)),
                        rx.table.cell(_texto_tabla(resultado)),
                    )
                    for area, resultado in PRUEBAS_REALIZADAS
                ]
            ),
            width="100%",
            size="2",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_16_calidad_seguridad() -> rx.Component:
    return rx.vstack(
        rx.heading("16. Calidad del Software y Seguridad", size=EstadoPresentacion.tam_titulo),
        rx.grid(
            _tarjeta_texto(
                "Pruebas unitarias",
                "Se validaron por separado cálculos de notas, formato horario, rango de 0 a 100 puntos y reglas de inscripción.",
            ),
            _tarjeta_texto(
                "Pruebas de integración",
                "Se comprobó la conexión entre Reflex, servicios y PostgreSQL, incluyendo actas automáticas, bloqueos y auditoría.",
            ),
            _tarjeta_texto(
                "Pruebas funcionales y de aceptación",
                "Se probaron flujos por rol: permisos, horarios, inscripciones, notas (mínimo 61), actas cerradas, PDF y alertas.",
            ),
            _tarjeta_texto(
                "Calidad integral (Modelo de Barry Boehm)",
                "Se evaluaron la exactitud de calificaciones, integridad de datos, desempeño, usabilidad, auditoría, arquitectura y compatibilidad web o móvil.",
            ),
            _tarjeta_texto(
                "Manejo de excepciones",
                "Se verificaron respuestas claras ante errores de rango, cupo o actas cerradas mediante base de datos, SQLModel y servicios.",
            ),
            _tarjeta_texto(
                "Protección de la información (Buenas prácticas OWASP)",
                "Se aplicaron control de roles y sesión, contraseñas con hash, consultas seguras y registro continuo de eventos.",
            ),
            columns="2",
            gap="1rem",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_17_demostracion() -> rx.Component:
    return rx.vstack(
        rx.heading("17. Demostración del Sistema", size=EstadoPresentacion.tam_titulo),
        _espacio_video(
            VIDEO_TODO_PROCESO,
            "Registro de un nuevo usuario, inscripcion a una carrera, asignacion a un paralelo",
            "Recorrido completo: inicio de sesión, inscripción, registro de calificaciones bimestrales, cierre de acta y descarga del récord académico en PDF.",
            altura="290px",
            ajuste="cover",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_18_conclusiones_cierre() -> rx.Component:
    tam_icono_titulo = _tam_icono_proporcional(EstadoPresentacion.tam_titulo, base=32)
    tam_icono_subtitulo = _tam_icono_proporcional(EstadoPresentacion.tam_subtitulo, base=20)
    tam_icono_item = max(16, int(tam_icono_subtitulo * 0.9))

    return rx.vstack(
        rx.hstack(
            rx.icon(
                tag="graduation-cap",
                size=tam_icono_titulo,
                color=rx.color(EstadoPresentacion.color_acento, 10),
            ),
            rx.heading(
                "17. Conclusiones y Recomendaciones",
                size=EstadoPresentacion.tam_titulo,
            ),
            spacing="3",
            align="center",
            width="100%",
        ),
        rx.grid(
            _tarjeta_resumen_cierre(
                titulo="Conclusiones",
                icono_cabecera="check-circle-2",
                color_tema=EstadoPresentacion.color_acento,
                puntos=CONCLUSIONES_PUNTOS,
                tam_icono_cabecera=tam_icono_subtitulo,
                tam_icono_item=tam_icono_item,
            ),
            _tarjeta_resumen_cierre(
                titulo="Recomendaciones y Trabajo Futuro",
                icono_cabecera="lightbulb",
                color_tema="grass",
                puntos=RECOMENDACIONES_PUNTOS,
                tam_icono_cabecera=tam_icono_subtitulo,
                tam_icono_item=tam_icono_item,
            ),
            columns={"initial": "1", "md": "2"},
            gap="1rem",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def _diapositiva_18_a_conclusiones_cierre() -> rx.Component:
    return rx.vstack(
        rx.heading("19. Enlace y recursos", size=EstadoPresentacion.tam_titulo),
        rx.grid(
            _espacio_imagen(
                IMAGEN_QR_SSAINSTEIN,
                "Página del INSTEIN",
                "Escanea el código de la página y aplicacion web",
                altura="350px",
            ),
            _espacio_imagen(
                IMAGEN_QR_DIAPOSITIVAS,
                "Diapositivas de la defensa de proyecto de grado",
                "Enlace del recurso en github",
                altura="350px",
            ),
            columns="2",
            gap="1rem",
            width="100%",
        ),
        rx.card(
            rx.hstack(
                rx.badge("INSTEIN · UMSA", size="3", color_scheme=EstadoPresentacion.color_acento),
                rx.text(
                    "Muchas gracias por su atención - Quedo atento a las preguntas y observaciones del tribunal.",
                    size=EstadoPresentacion.tam_cuerpo,
                    weight="bold",
                ),
                spacing="3",
                align="center",
                wrap="wrap",
            ),
            size="2",
            width="100%",
        ),
        spacing="4",
        width="100%",
    )


def contenido_diapositiva_activa() -> rx.Component:
    return rx.match(
        EstadoPresentacion.pagina_actual,
        (0, pagina_configuracion()),
        (1, _diapositiva_01_portada()),
        (2, _diapositiva_02_contexto_antecedentes()),
        (3, _diapositiva_03_problema()),
        (4, _diapositiva_04_objetivos()),
        (5, _diapositiva_05_alcance_limites()),
        (6, _diapositiva_06_metodologia()),
        (7, _diapositiva_07_roles_institucionales()),
        (8, _diapositiva_08_requerimientos_funcionales()),
        (9, _diapositiva_09_reglas_y_calidad_requerida()),
        (10, _diapositiva_10_flujos_clave()),
        (11, _diapositiva_11_arquitectura()),
        (12, _diapositiva_12_modelo_datos()),
        (13, _diapositiva_13_implementacion_gestion()),
        (14, _diapositiva_13_a_implementacion_gestion()),
        (15, _diapositiva_14_implementacion_notas_pdf()),
        (16, _diapositiva_15_pruebas()),
        (17, _diapositiva_16_calidad_seguridad()),
        (18, _diapositiva_17_demostracion()),
        (19, _diapositiva_18_conclusiones_cierre()),
        (20, _diapositiva_18_a_conclusiones_cierre()),
        pagina_configuracion(),
    )


def vista_presentacion() -> rx.Component:
    return rx.box(
        listener_teclado_global(),
        rx.vstack(
            barra_temporizador_hover(),
            rx.box(
                contenido_diapositiva_activa(),
                width="100%",
                min_height="68vh",
            ),
            zonas_laterales_navegacion(),
            spacing="3",
            width="100%",
            padding_x="1rem",
            padding_top="0.5rem",
            padding_bottom="3.25rem",
        ),
        barra_numeros_diapositivas_inferior(),
        width="100%",
        min_height="100vh",
        position="relative",
    )


__all__ = [
    "barra_numeros_diapositivas_inferior",
    "barra_temporizador_hover",
    "contenido_diapositiva_activa",
    "pagina_configuracion",
    "vista_presentacion",
    "zonas_laterales_navegacion",
]