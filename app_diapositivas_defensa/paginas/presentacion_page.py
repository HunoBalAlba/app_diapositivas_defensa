from __future__ import annotations

import reflex as rx

from ..componentes.presentacion import vista_presentacion
from ..estados.estado_presentacion import EstadoPresentacion
from .. import styles


def presentacion_page() -> rx.Component:
    return rx.theme(
        rx.box(
            vista_presentacion(),
            width="100%",
            min_height="100vh",
            max_width=styles.max_width,
            margin="0 auto",
            **styles.template_page_style,
        ),
        has_background=True,
        accent_color=EstadoPresentacion.color_acento,
        gray_color="gray",
        radius="large",
        scaling="100%",
    )