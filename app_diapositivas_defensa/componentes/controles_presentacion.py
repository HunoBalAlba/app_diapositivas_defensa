from __future__ import annotations

import reflex as rx
from reflex.style import color_mode, set_color_mode

from ..estados.estado_presentacion import EstadoPresentacion, PRESETS_MINUTOS


def _chip_preset(minutos: int) -> rx.Component:
    es_activo = EstadoPresentacion.minutos_preset == minutos
    return rx.badge(
        rx.icon("clock", size=18),
        f"{minutos} min",
        size="3",
        radius="full",
        cursor="pointer",
        variant=rx.cond(es_activo, "solid", "soft"),
        color_scheme=rx.cond(es_activo, EstadoPresentacion.color_acento, "gray"),
        on_click=EstadoPresentacion.seleccionar_preset_minutos(minutos),
    )


def _boton_numero_diapositiva(idx: rx.Var[int]) -> rx.Component:
    es_actual = EstadoPresentacion.pagina_actual == idx
    ya_recorrida = EstadoPresentacion.pagina_actual > idx
    return rx.button(
        # idx.to(str),
        "",
        size="1",
        flex="1",
        min_width="0",
        padding_x="0.2rem",
        cursor="pointer",
        variant=rx.cond(es_actual, "solid", rx.cond(ya_recorrida, "soft", "outline")),
        color_scheme=rx.cond(
            es_actual,
            EstadoPresentacion.color_acento,
            rx.cond(ya_recorrida, "grass", "gray"),
        ),
        on_click=EstadoPresentacion.ir_a_pagina(idx),
    )


def _selector_tema_rapido() -> rx.Component:
    return rx.segmented_control.root(
        rx.segmented_control.item(rx.icon(tag="monitor", size=20), value="system"),
        rx.segmented_control.item(rx.icon(tag="sun", size=20), value="light"),
        rx.segmented_control.item(rx.icon(tag="moon", size=20), value="dark"),
        on_change=set_color_mode,
        variant="classic",
        radius="large",
        value=color_mode,
    )


def barra_temporizador_hover() -> rx.Component:
    """Muestra solo la barra de progreso; al pasar el cursor revela controles."""
    color_estado = rx.cond(
        EstadoPresentacion.tiempo_agotado,
        "red",
        rx.cond(EstadoPresentacion.tiempo_por_agotarse, "amber", "indigo"),
    )
    return rx.cond(
        EstadoPresentacion.mostrar_banner_tiempo & EstadoPresentacion.temporizador_activo,
        rx.box(
            rx.vstack(
                rx.cond(
                    EstadoPresentacion.hover_barra_superior,
                    rx.hstack(
                        rx.hstack(
                            rx.icon(
                                tag=rx.cond(
                                    EstadoPresentacion.tiempo_agotado
                                    | EstadoPresentacion.tiempo_por_agotarse,
                                    "triangle-alert",
                                    "timer",
                                ),
                                size=18,
                                color=rx.color(color_estado, 10),
                            ),
                            rx.text(
                                rx.cond(
                                    EstadoPresentacion.tiempo_agotado,
                                    "Tiempo agotado",
                                    rx.cond(
                                        EstadoPresentacion.tiempo_por_agotarse,
                                        "Tiempo por agotarse",
                                        "Temporizador activo",
                                    ),
                                ),
                                size="2",
                                weight="bold",
                            ),
                            rx.badge(
                                EstadoPresentacion.tiempo_restante_formateado,
                                size="2",
                                radius="full",
                                color_scheme=color_estado,
                            ),
                            spacing="2",
                            align="center",
                        ),
                        rx.spacer(),
                        rx.hstack(
                            rx.button(
                                rx.icon(
                                    tag=rx.cond(
                                        EstadoPresentacion.temporizador_pausado,
                                        "play",
                                        "pause",
                                    ),
                                    size=14,
                                ),
                                rx.cond(
                                    EstadoPresentacion.temporizador_pausado,
                                    "Reanudar",
                                    "Pausar",
                                ),
                                size="1",
                                variant="soft",
                                cursor="pointer",
                                on_click=EstadoPresentacion.toggle_pausar_temporizador,
                            ),
                            rx.button(
                                rx.icon(tag="rotate-ccw", size=14),
                                "Reiniciar",
                                size="1",
                                variant="ghost",
                                cursor="pointer",
                                on_click=EstadoPresentacion.reiniciar_temporizador,
                            ),
                            rx.button(
                                rx.icon(tag="settings", size=14),
                                "Config",
                                size="1",
                                variant="outline",
                                cursor="pointer",
                                on_click=EstadoPresentacion.ir_a_configuracion,
                            ),
                            spacing="2",
                            align="center",
                        ),
                        width="100%",
                        align="center",
                        wrap="wrap",
                    ),
                    rx.fragment(),
                ),
                rx.progress(
                    value=EstadoPresentacion.porcentaje_tiempo_restante,
                    size="1",
                    width="100%",
                    color_scheme=color_estado,
                ),
                spacing="2",
                width="100%",
            ),
            width="100%",
            padding_y="0.35rem",
            on_mouse_enter=EstadoPresentacion.set_hover_barra_superior(True),
            on_mouse_leave=EstadoPresentacion.set_hover_barra_superior(False),
        ),
        rx.fragment(),
    )


def barra_numeros_diapositivas_inferior() -> rx.Component:
    """Barra anclada en la parte inferior con todos los números de diapositiva."""
    return rx.box(
        rx.hstack(
            rx.foreach(
                EstadoPresentacion.indices_diapositivas,
                _boton_numero_diapositiva,
            ),
            spacing="1",
            width="100%",
            align="center",
        ),
        position="sticky",
        bottom="0",
        left="0",
        right="0",
        z_index="20",
        width="100%",
        padding_x="0.75rem",
        padding_y="0.45rem",
        bg=rx.color("gray", 1),
        border_top=f"1px solid {rx.color('gray', 4)}",
    )


def zonas_laterales_navegacion() -> rx.Component:
    """Botones inferiores que aparecen según la zona lateral del cursor."""
    return rx.hstack(
        rx.box(
            rx.cond(
                EstadoPresentacion.hover_zona_izquierda,
                rx.hstack(
                    rx.button(
                        rx.icon(tag="arrow-left", size=20),
                        "Atrás",
                        size="3",
                        variant="solid",
                        cursor="pointer",
                        disabled=~EstadoPresentacion.puede_retroceder,
                        on_click=EstadoPresentacion.bajar_pagina,
                    ),
                    rx.button(
                        rx.icon(tag="sliders-horizontal", size=18),
                        "Config",
                        size="2",
                        variant="outline",
                        cursor="pointer",
                        on_click=EstadoPresentacion.ir_a_configuracion,
                    ),
                    spacing="2",
                    align="center",
                ),
                rx.box(height="40px", width="100%"),
            ),
            width="35%",
            min_height="44px",
            display="flex",
            align_items="center",
            justify_content="flex-start",
            on_mouse_enter=EstadoPresentacion.set_hover_zona_izquierda(True),
            on_mouse_leave=EstadoPresentacion.set_hover_zona_izquierda(False),
        ),
        rx.spacer(),
        rx.box(
            rx.cond(
                EstadoPresentacion.hover_zona_derecha,
                rx.button(
                    "Siguiente",
                    rx.icon(tag="arrow-right", size=20),
                    size="3",
                    variant="solid",
                    cursor="pointer",
                    color_scheme=EstadoPresentacion.color_acento,
                    disabled=~EstadoPresentacion.puede_avanzar,
                    on_click=EstadoPresentacion.subir_pagina,
                ),
                rx.box(height="40px", width="100%"),
            ),
            width="35%",
            min_height="44px",
            display="flex",
            align_items="center",
            justify_content="flex-end",
            on_mouse_enter=EstadoPresentacion.set_hover_zona_derecha(True),
            on_mouse_leave=EstadoPresentacion.set_hover_zona_derecha(False),
        ),
        width="100%",
        align="center",
    )


def listener_teclado_global() -> rx.Component:
    """Escucha flechas y teclas de presentador en toda la ventana."""
    return rx.window_event_listener(
        on_key_down=EstadoPresentacion.manejar_tecla_presentador
    )


def pagina_configuracion() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.badge(
                rx.icon(tag="sliders-horizontal", size=24),
                color_scheme=EstadoPresentacion.color_acento,
                variant="soft",
                radius="full",
                padding="0.6rem",
            ),
            rx.vstack(
                rx.heading("Configuración de la Presentación", size=EstadoPresentacion.tam_titulo),
                rx.text(
                    "Ajusta el tamaño de letra, el tema y el temporizador antes de iniciar en la diapositiva 1.",
                    size=EstadoPresentacion.tam_cuerpo,
                    color=rx.color("gray", 11),
                ),
                spacing="1",
                align_items="start",
            ),
            spacing="4",
            align="center",
            width="100%",
        ),
        rx.grid(
            rx.card(
                rx.vstack(
                    rx.hstack(
                        rx.icon(tag="type", size=22),
                        rx.heading("Tamaño de letra y apariencia", size=EstadoPresentacion.tam_subtitulo),
                        spacing="2",
                        align="center",
                    ),
                    rx.text("Escala tipográfica:", size=EstadoPresentacion.tam_cuerpo, weight="medium"),
                    rx.select(
                        ["pequena", "normal", "grande", "proyector"],
                        value=EstadoPresentacion.escala_letra,
                        on_change=EstadoPresentacion.set_escala_letra,
                        size="3",
                        width="100%",
                    ),
                    rx.hstack(
                        rx.text("Modo de color:", size=EstadoPresentacion.tam_cuerpo, weight="medium"),
                        rx.spacer(),
                        _selector_tema_rapido(),
                        width="100%",
                        align="center",
                    ),
                    spacing="4",
                    align_items="start",
                    width="100%",
                ),
                size="3",
                width="100%",
            ),
            rx.card(
                rx.vstack(
                    rx.hstack(
                        rx.icon(tag="timer", size=22),
                        rx.heading("Control del temporizador", size=EstadoPresentacion.tam_subtitulo),
                        spacing="2",
                        align="center",
                    ),
                    rx.hstack(
                        rx.text("Activar temporizador", size=EstadoPresentacion.tam_cuerpo, weight="medium"),
                        rx.spacer(),
                        rx.switch(
                            checked=EstadoPresentacion.temporizador_activo,
                            on_change=EstadoPresentacion.set_temporizador_activo,
                            size="3",
                        ),
                        width="100%",
                        align="center",
                    ),
                    rx.text("Tiempos predeterminados:", size=EstadoPresentacion.tam_cuerpo, weight="medium"),
                    rx.hstack(
                        *[_chip_preset(m) for m in PRESETS_MINUTOS],
                        spacing="2",
                        wrap="wrap",
                    ),
                    rx.vstack(
                        rx.text(
                            "Tiempo de inicio personalizado (minutos):",
                            size=EstadoPresentacion.tam_cuerpo,
                            weight="medium",
                        ),
                        rx.input(
                            type="number",
                            min=1,
                            max=180,
                            value=EstadoPresentacion.minutos_personalizados.to(str),
                            on_change=EstadoPresentacion.set_minutos_personalizados,
                            size="3",
                            width="100%",
                        ),
                        spacing="2",
                        width="100%",
                        align_items="start",
                    ),
                    rx.badge(
                        rx.text("Tiempo configurado: ", EstadoPresentacion.tiempo_restante_formateado),
                        size="3",
                        radius="full",
                        variant="surface",
                        color_scheme=EstadoPresentacion.color_acento,
                    ),
                    spacing="4",
                    align_items="start",
                    width="100%",
                ),
                size="3",
                width="100%",
            ),
            columns="2",
            gap="1.25rem",
            width="100%",
        ),
        rx.hstack(
            rx.spacer(),
            rx.button(
                rx.icon(tag="play", size=20),
                "Iniciar presentación (Diapositiva 1)",
                size="4",
                cursor="pointer",
                color_scheme=EstadoPresentacion.color_acento,
                on_click=EstadoPresentacion.iniciar_presentacion,
            ),
            width="100%",
        ),
        spacing="5",
        width="100%",
    )


__all__ = [
    "barra_numeros_diapositivas_inferior",
    "barra_temporizador_hover",
    "listener_teclado_global",
    "pagina_configuracion",
    "zonas_laterales_navegacion",
]