from __future__ import annotations

import reflex as rx

from rxconfig import config  # noqa: F401
from . import styles
from .paginas.presentacion_page import presentacion_page

from .estados.estado_presentacion import EstadoPresentacion

app = rx.App(
    style=styles.base_style,
    stylesheets=styles.base_stylesheets,
)
app.add_page(
    presentacion_page, 
    route="/", 
    title="Presentación — INSTEIN",
    on_load=[
    EstadoPresentacion.sincronizar_total_diapositivas,
    EstadoPresentacion.iniciar_loop_temporizador,
]
    )
app.add_page(presentacion_page, route="/presentacion", title="Presentación — INSTEIN")


