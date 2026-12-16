from __future__ import annotations

from typing import Tuple

import reflex as rx
from reflex_image_zoom import image_zoom

from ..estados.estado_presentacion import EstadoPresentacion

OPCIONES_ZOOM: Tuple[str, ...] = ("100%", "125%", "150%", "200%", "250%", "300%")


def _boton_direccion_continua(icono: str, direccion: str) -> rx.Component:
    return rx.button(
        rx.icon(tag=icono, size=14),
        size="1",
        variant="soft",
        cursor="pointer",
        on_mouse_down=EstadoPresentacion.iniciar_pan_continuo(direccion),
        on_mouse_up=EstadoPresentacion.detener_pan_continuo,
        on_mouse_leave=EstadoPresentacion.detener_pan_continuo,
    )


def _controles_zoom_y_movimiento() -> rx.Component:
    """Controles de zoom (+ / - / selector / restablecer) y recorrido direccional."""
    return rx.vstack(
        rx.hstack(
            rx.button(
                rx.icon(tag="zoom-out", size=16),
                "Reducir",
                size="2",
                variant="outline",
                cursor="pointer",
                on_click=EstadoPresentacion.reducir_zoom_imagen,
            ),
            rx.select(
                list(OPCIONES_ZOOM),
                value=EstadoPresentacion.zoom_porcentaje_texto,
                on_change=EstadoPresentacion.establecer_zoom_imagen,
                size="2",
            ),
            rx.button(
                rx.icon(tag="zoom-in", size=16),
                "Ampliar",
                size="2",
                variant="solid",
                cursor="pointer",
                color_scheme=EstadoPresentacion.color_acento,
                on_click=EstadoPresentacion.aumentar_zoom_imagen,
            ),
            rx.button(
                rx.icon(tag="rotate-ccw", size=16),
                "Restablecer",
                size="2",
                variant="ghost",
                cursor="pointer",
                on_click=EstadoPresentacion.restablecer_vista_imagen,
            ),
            spacing="2",
            wrap="wrap",
            align="center",
        ),
        rx.cond(
            EstadoPresentacion.puede_mover_imagen,
            rx.hstack(
                _boton_direccion_continua("arrow-left", "left"),
                _boton_direccion_continua("arrow-up", "up"),
                _boton_direccion_continua("arrow-down", "down"),
                _boton_direccion_continua("arrow-right", "right"),
                rx.text(
                    "Usa el scroll o mantén presionada una flecha para recorrer (teclado: + / - / 0)",
                    size=EstadoPresentacion.tam_nota,
                    color=rx.color("gray", 11),
                ),
                spacing="2",
                align="center",
                wrap="wrap",
            ),
            rx.text(
                "Amplía la imagen para activar las barras de scroll y el recorrido con flechas.",
                size=EstadoPresentacion.tam_nota,
                color=rx.color("gray", 11),
            ),
        ),
        spacing="2",
        align_items="start",
        width="100%",
    )


def _boton_ampliar_imagen(
    src: str,
    titulo: str,
    pie: str = "",
) -> rx.Component:
    """Diálogo con trigger, zoom, scroll cuando la imagen supera el contenedor y recorrido."""
    estilo_desplazamiento = (
        f"translate({EstadoPresentacion.desplazamiento_x}px, {EstadoPresentacion.desplazamiento_y}px)"
    )

    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.icon(tag="maximize-2", size=14),
                "Ampliar",
                size="1",
                variant="soft",
                cursor="pointer",
                color_scheme=EstadoPresentacion.color_acento,
            )
        ),
        rx.dialog.content(
            rx.vstack(
                rx.hstack(
                    rx.dialog.title(
                        titulo,
                        size=EstadoPresentacion.tam_subtitulo,
                    ),
                    rx.spacer(),
                    rx.dialog.close(
                        rx.button(
                            rx.icon(tag="x", size=16),
                            "Cerrar",
                            size="2",
                            variant="soft",
                            cursor="pointer",
                        )
                    ),
                    width="100%",
                    align="center",
                ),
                _controles_zoom_y_movimiento(),
                rx.box(
                    rx.box(
                        rx.image(
                            src=src,
                            alt=titulo,
                            width=EstadoPresentacion.zoom_porcentaje_texto,
                            max_width="none",
                            height="auto",
                            display="block",
                            transform=estilo_desplazamiento,
                            transform_origin="top left",
                            transition=rx.cond(
                                EstadoPresentacion.direccion_pan_activa != "",
                                "none",
                                "transform 0.1s ease-out",
                            ),
                            user_select="none",
                            draggable=False,
                        ),
                        display="inline-block",
                        min_width="100%",
                        padding="0.5rem",
                    ),
                    width="100%",
                    height="62vh",
                    overflow="auto",
                    border_radius="10px",
                    border=f"1px solid {rx.color('gray', 5)}",
                    bg=rx.color("gray", 2),
                    on_scroll=EstadoPresentacion.registrar_scroll_imagen,
                    on_unmount=EstadoPresentacion.detener_pan_continuo,
                ),
                rx.cond(
                    pie != "",
                    rx.dialog.description(
                        pie,
                        size=EstadoPresentacion.tam_cuerpo,
                    ),
                    rx.fragment(),
                ),
                spacing="3",
                width="100%",
            ),
            max_width="86vw",
        ),
        on_open_change=EstadoPresentacion.al_cambiar_dialogo_imagen,
    )

def _contenedor_opciones_imagen(
    src: str,
    titulo: str,
    pie: str = "",
) -> rx.Component:
    """Barra de opciones anclada sobre la imagen para evitar que se escape al acercar el cursor."""
    return rx.hstack(
        _boton_ampliar_imagen(src, titulo, pie),
        rx.button(
            rx.icon(tag="crop", size=14),
            rx.cond(
                EstadoPresentacion.ajuste_imagen_actual == "contain",
                "Encajar",
                "Llenar",
            ),
            size="1",
            variant="solid",
            cursor="pointer",
            on_click=EstadoPresentacion.alternar_ajuste_imagen,
        ),
        rx.cond(
            pie != "",
            rx.button(
                rx.icon(tag="info", size=14),
                "Nota",
                size="1",
                variant="solid",
                cursor="pointer",
                on_click=EstadoPresentacion.toggle_pie_imagen,
            ),
            rx.fragment(),
        ),
        spacing="1",
        wrap="wrap",
        position="absolute",
        top="0.65rem",
        right="0.65rem",
        z_index="10",
        padding="0.25rem",
        border_radius="8px",
        bg=rx.color("gray", 1),
        box_shadow="md",
        border=f"1px solid {rx.color('gray', 6)}",
        opacity=rx.cond(EstadoPresentacion.hover_imagen, "1", "0"),
        pointer_events=rx.cond(EstadoPresentacion.hover_imagen, "auto", "none"),
        transition="opacity 0.12s ease",
    )


def _espacio_imagen(
    src: str,
    titulo: str,
    pie: str = "",
    *,
    altura: str = "210px",
    ajuste: str = "contain",
) -> rx.Component:
    """Componente de imagen con zoom al clic y opciones fijas sobre la esquina de la imagen."""
    ajuste_activo = rx.cond(
        EstadoPresentacion.ajuste_imagen_actual != "",
        EstadoPresentacion.ajuste_imagen_actual,
        ajuste,
    )

    return rx.card(
        rx.vstack(
            rx.text(titulo, size=EstadoPresentacion.tam_cuerpo, weight="bold"),
            rx.box(
                _contenedor_opciones_imagen(src, titulo, pie),
                image_zoom(
                    rx.image(
                        src=src,
                        alt=titulo,
                        width="100%",
                        height=altura,
                        object_fit=ajuste_activo,
                        border_radius="8px",
                        cursor="zoom-in",
                    ),
                    width="100%",
                ),
                position="relative",
                width="100%",
                padding="0.35rem",
                border_radius="10px",
                border=f"1px dashed {rx.color('gray', 6)}",
                bg=rx.color("gray", 2),
                on_mouse_enter=EstadoPresentacion.set_hover_imagen(True),
                on_mouse_leave=EstadoPresentacion.set_hover_imagen(False),
            ),
            rx.cond(
                (pie != "") & EstadoPresentacion.mostrar_pie_imagen,
                rx.text(
                    pie,
                    size=EstadoPresentacion.tam_nota,
                    color=rx.color("gray", 11),
                ),
                rx.fragment(),
            ),
            spacing="2",
            align_items="start",
            width="100%",
        ),
        size="2",
        width="100%",
    )

__all__ = [
    "OPCIONES_ZOOM",
    "_boton_ampliar_imagen",
    "_boton_direccion_continua",
    "_contenedor_opciones_imagen",
    "_controles_zoom_y_movimiento",
    "_espacio_imagen",
]