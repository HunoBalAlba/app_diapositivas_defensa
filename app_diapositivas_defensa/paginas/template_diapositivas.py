from __future__ import annotations

from typing import Callable

import reflex as rx

from ..estados.estado_presentacion import EstadoPresentacion
from .. import styles

default_meta = [
    {
        "name": "viewport",
        "content": "width=device-width, shrink-to-fit=no, initial-scale=1",
    },
]


def template_diapositivas(
    route: str | None = None,
    title: str | None = None,
    description: str | None = None,
    meta: list[dict[str, str]] | None = None,
    script_tags: list[rx.Component] | None = None,
    on_load: rx.event.EventType[()] | None = None,
) -> Callable[[Callable[[], rx.Component]], rx.Component]:
    """Plantilla base con rx.theme sincronizado con EstadoPresentacion."""

    def decorator(page_content: Callable[[], rx.Component]) -> rx.Component:
        all_meta = [*default_meta, *(meta or [])]

        def templated_page() -> rx.Component:
            return rx.box(
                page_content(),
                width="100%",
                min_height="100vh",
                **getattr(styles, "template_page_style", {}),
            )

        @rx.page(
            route=route,
            title=title,
            description=description,
            meta=all_meta,
            script_tags=script_tags,
            on_load=on_load,
        )
        def theme_wrap() -> rx.Component:
            return rx.theme(
                templated_page(),
                has_background=True,
                accent_color=EstadoPresentacion.color_acento,
                gray_color="gray",
                radius="large",
                scaling="100%",
            )

        return theme_wrap

    return decorator