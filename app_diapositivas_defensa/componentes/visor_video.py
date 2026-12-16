from __future__ import annotations

from typing import Tuple

import reflex as rx
from reflex_image_zoom import image_zoom

from ..estados.estado_presentacion import    (
    EstadoPresentacion,
    IMAGEN_CASO_USO,
    IMAGEN_INTRODUCCION_CARRERAS,
    IMAGEN_POR_DEFECTO,
    LOGO_INFORMATICA,
    LOGO_UMSA,
    IMAGEN_ARQUITECTURA_SOFTWARE,
    IMAGEN_DIAGRAMA_ER,
    VIDEO_INICIO_SESION,
)


def _espacio_video(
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
                image_zoom(
                            rx.video(
                                url=src,
                                playing=True,
                                loop=True,
                                muted=True,
                                controls=True,
                                # controls=False,
                                width="100%",
                                # max_width="580px",
                                height="auto",
                                border_radius="xl",
                                object_fit="contain",
                            ),
                            padding="0.5rem",
                            border_radius="xl",
                            background_color=rx.color_mode_cond(
                                light="#eff6ff", dark="#0f172a"
                            ),
                            border="1px solid",
                            border_color=rx.color_mode_cond(
                                light="#dbeafe", dark="#1e293b"
                            ),
                            width="100%",
                            max_width="596px",
                        ),
                        width="100%",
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
