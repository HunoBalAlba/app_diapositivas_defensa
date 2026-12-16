import reflex as rx

config = rx.Config(
    app_name="app_diapositivas_defensa",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
        rx.plugins.RadixThemesPlugin(),
    ]
)