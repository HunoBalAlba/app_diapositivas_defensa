from __future__ import annotations

import asyncio
from typing import Dict, Final, List, Set

import reflex as rx
from reflex.components.radix.themes.base import LiteralAccentColor

IMAGEN_POR_DEFECTO: Final[str] = "https://web.reflex-assets.dev/other/reflex_banner.png"
PRESETS_MINUTOS: Final[List[int]] = [5, 10, 15, 20]
TOTAL_DIAPOSITIVAS: Final[int] = 20  # 0 = Configuración | 1..18 = Diapositivas

LOGO_UMSA: Final[str] = "umsa_logo.png"
LOGO_INFORMATICA: Final[str] = "logo_info.png"

# Imágenes de presentación
IMAGEN_INTRODUCCION_CARRERAS: Final[str] = "san_carre.jpg"
IMAGEN_CASO_USO: Final[str] = "caso_uso.svg"

IMAGEN_EVALUACION: Final[str] = "secuencia_autentica.svg"


IMAGEN_ARQUITECTURA_SOFTWARE: Final[str]="arquite.jpeg"
IMAGEN_DIAGRAMA_ER: Final[str]="actualizado_ER.svg"



####### videos  ini_sesion
VIDEO_INICIO_SESION: Final[str]="inicio_sesion.mp4"
VIDEO_VERIFICACION: Final[str]="verificacion.mp4"

VIDEO_PARALELO_HORARIO: Final[str]="paralelos.mp4" #incribir_paralelo
VIDEO_INCRIBIR_PARALELO: Final[str]="incribir_paralelo.mp4"

VIDEO_ASIGNACION_NOTAS: Final[str]="asignacion_notas.mp4" #incribir_paralelo
VIDEO_RECORD_ACADEMICO: Final[str]="record_academico.mp4"

VIDEO_TODO_PROCESO: Final[str]="demostracion_acta.mp4"

IMAGEN_QR_SSAINSTEIN: Final[str]="qr_ssainstein.png"
IMAGEN_QR_MANUAL_TECNICO: Final[str]="qr_manual_tecnico.png"
IMAGEN_QR_DIAPOSITIVAS: Final[str]="qr_repo_defensa.png"


MIN_MINUTOS: Final[int] = 1
MAX_MINUTOS: Final[int] = 180

ZOOM_MINIMO: Final[float] = 1.0
ZOOM_MAXIMO: Final[float] = 3.0
PASO_ZOOM: Final[float] = 0.25
PASO_TECLADO_PAN: Final[float] = 36.0
LIMITE_PAN_MAXIMO: Final[float] = 450.0

TECLAS_SIGUIENTE: Final[Set[str]] = {"ArrowRight", "PageDown", "ArrowDown"}
TECLAS_ANTERIOR: Final[Set[str]] = {"ArrowLeft", "PageUp", "ArrowUp"}

ESCALA_TIPOGRAFICA: Final[Dict[str, Dict[str, str]]] = {
    "pequena": {
        "titulo": "7",
        "subtitulo": "5",
        "cuerpo": "3",
        "nota": "2",
    },
    "normal": {
        "titulo": "8",
        "subtitulo": "6",
        "cuerpo": "4",
        "nota": "3",
    },
    "grande": {
        "titulo": "9",
        "subtitulo": "7",
        "cuerpo": "5",
        "nota": "3",
    },
    "proyector": {
        "titulo": "9",
        "subtitulo": "8",
        "cuerpo": "6",
        "nota": "4",
    },
}

_loops_temporizador: Dict[str, asyncio.Task] = {}


def _parsear_entero(valor: object) -> int | None:
    if isinstance(valor, bool):
        return None
    try:
        return int(valor)  # type: ignore[arg-type]
    except (ValueError, TypeError):
        return None


def _parsear_flotante(valor: object) -> float | None:
    if isinstance(valor, bool):
        return None
    try:
        numero = float(valor)  # type: ignore[arg-type]
    except (ValueError, TypeError):
        return None
    if numero != numero or numero in (float("inf"), float("-inf")):
        return None
    return numero


def _limitar_pan(valor: float) -> float:
    return max(-LIMITE_PAN_MAXIMO, min(LIMITE_PAN_MAXIMO, round(valor, 1)))


class EstadoPresentacion(rx.State):
    """Estado centralizado de configuración, navegación, teclado y temporizador."""

    # ── Navegación de páginas (0 = Configuración, 1..18 = Diapositivas) ──────
    pagina_actual: int = 0
    total_diapositivas: int = TOTAL_DIAPOSITIVAS

    # ── Configuración visual y tipográfica ──────────────────────────────────
    escala_letra: str = "normal"
    color_acento: LiteralAccentColor = "indigo"

    # ── Control del temporizador ────────────────────────────────────────────
    temporizador_activo: bool = True
    temporizador_pausado: bool = False
    minutos_preset: int = 15
    minutos_personalizados: int = 12
    segundos_totales: int = 15 * 60
    segundos_restantes: int = 15 * 60
    umbral_alerta_segundos: int = 120
    mostrar_banner_tiempo: bool = True

    # ── Visibilidad condicional por posición del cursor ────────────────────
    hover_barra_superior: bool = False
    hover_zona_izquierda: bool = False
    hover_zona_derecha: bool = False

    # ── Control de diálogo, zoom y movimiento de imagen ─────────────────────
    dialogo_imagen_abierto: bool = False
    num_aperturas_imagen: int = 0
    ajuste_imagen_actual: str = "contain"  # "contain" | "cover"
    mostrar_pie_imagen: bool = True

    zoom_imagen: float = 1.0
    desplazamiento_x: float = 0.0
    desplazamiento_y: float = 0.0
    arrastrando_imagen: bool = False
    ultimo_cursor_x: float = 0.0
    ultimo_cursor_y: float = 0.0



    # ── Scroll y recorrido continuo con botones direccionales ───────────────
    desplazado_con_scroll: bool = False
    direccion_pan_activa: str = ""  # "" | "left" | "right" | "up" | "down"
    _tarea_pan_continua: asyncio.Task | None = None


    hover_imagen: bool = False

    @rx.event
    def set_hover_imagen(self, visible: bool):
        self.hover_imagen = bool(visible)

    def _paso_por_direccion(self, direccion: str) -> tuple[float, float]:
        paso = 18.0
        if direccion == "left":
            return (paso, 0.0)
        if direccion == "right":
            return (-paso, 0.0)
        if direccion == "up":
            return (0.0, paso)
        if direccion == "down":
            return (0.0, -paso)
        return (0.0, 0.0)

    @rx.event
    def registrar_scroll_imagen(self):
        if self.zoom_imagen > ZOOM_MINIMO:
            self.desplazado_con_scroll = True

    @rx.event
    def detener_pan_continuo(self):
        self.direccion_pan_activa = ""
        self.arrastrando_imagen = False
        if self._tarea_pan_continua and not self._tarea_pan_continua.done():
            self._tarea_pan_continua.cancel()
        self._tarea_pan_continua = None

    @rx.event(background=True)
    async def loop_pan_continuo(self):
        try:
            while True:
                await asyncio.sleep(0.06)
                async with self:
                    if (
                        not self.dialogo_imagen_abierto
                        or self.zoom_imagen <= ZOOM_MINIMO
                        or not self.direccion_pan_activa
                    ):
                        self.direccion_pan_activa = ""
                        break
                    dx, dy = self._paso_por_direccion(self.direccion_pan_activa)
                    self.desplazamiento_x = _limitar_pan(self.desplazamiento_x + dx)
                    self.desplazamiento_y = _limitar_pan(self.desplazamiento_y + dy)
        except asyncio.CancelledError:
            raise

    @rx.event
    def iniciar_pan_continuo(self, direccion: str):
        if direccion not in ("left", "right", "up", "down"):
            return
        if self.zoom_imagen <= ZOOM_MINIMO:
            return
        self.direccion_pan_activa = direccion
        dx, dy = self._paso_por_direccion(direccion)
        self.desplazamiento_x = _limitar_pan(self.desplazamiento_x + dx)
        self.desplazamiento_y = _limitar_pan(self.desplazamiento_y + dy)
        if self._tarea_pan_continua is None or self._tarea_pan_continua.done():
            self._tarea_pan_continua = asyncio.create_task(self._loop_pan_continuo())



    # ── Helpers internos ────────────────────────────────────────────────────
    def _duracion_base_segundos(self) -> int:
        if self.segundos_totales > 0:
            return int(self.segundos_totales)
        minutos = self.minutos_personalizados or self.minutos_preset or 15
        return max(MIN_MINUTOS * 60, int(minutos) * 60)

    def _configurar_duracion_minutos(self, minutos: int, *, es_preset: bool) -> None:
        minutos_validos = max(MIN_MINUTOS, min(MAX_MINUTOS, int(minutos)))
        duracion_seg = minutos_validos * 60
        self.minutos_personalizados = minutos_validos
        self.minutos_preset = minutos_validos if es_preset else 0
        self.segundos_totales = duracion_seg
        self.segundos_restantes = duracion_seg
        self.temporizador_pausado = False

    def _restablecer_contador(self, *, activar: bool = True) -> None:
        self.segundos_restantes = self._duracion_base_segundos()
        self.temporizador_pausado = False
        if activar:
            self.temporizador_activo = True

    def _clave_sesion(self) -> str:
        try:
            token = self.router.session.client_token
            if token:
                return str(token)
        except Exception:
            pass
        return "global"

    def _aplicar_zoom(self, nuevo_zoom: float) -> None:
        zoom_ajustado = round(max(ZOOM_MINIMO, min(ZOOM_MAXIMO, nuevo_zoom)), 2)
        self.zoom_imagen = zoom_ajustado
        if zoom_ajustado <= ZOOM_MINIMO:
            self.desplazamiento_x = 0.0
            self.desplazamiento_y = 0.0
            self.arrastrando_imagen = False

    def _restablecer_vista_imagen_interna(self) -> None:
        self.zoom_imagen = ZOOM_MINIMO
        self.desplazamiento_x = 0.0
        self.desplazamiento_y = 0.0
        self.arrastrando_imagen = False
        self.ultimo_cursor_x = 0.0
        self.ultimo_cursor_y = 0.0

    # ── Eventos de imagen, diálogo, zoom y arrastre ─────────────────────────
    @rx.event
    def al_cambiar_dialogo_imagen(self, abierto: bool):
        estado_abierto = bool(abierto)
        self.dialogo_imagen_abierto = estado_abierto
        self.num_aperturas_imagen += 1
        self._restablecer_vista_imagen_interna()

    @rx.event
    def alternar_ajuste_imagen(self):
        self.ajuste_imagen_actual = (
            "cover" if self.ajuste_imagen_actual == "contain" else "contain"
        )

    @rx.event
    def toggle_pie_imagen(self):
        self.mostrar_pie_imagen = not self.mostrar_pie_imagen

    @rx.event
    def aumentar_zoom_imagen(self):
        self._aplicar_zoom(self.zoom_imagen + PASO_ZOOM)

    @rx.event
    def reducir_zoom_imagen(self):
        self._aplicar_zoom(self.zoom_imagen - PASO_ZOOM)

    @rx.event
    def establecer_zoom_imagen(self, valor: float | int | str):
        parsed = _parsear_flotante(valor)
        if parsed is not None:
            # Acepta tanto factor (1.5) como porcentaje (150)
            factor = parsed / 100.0 if parsed > 10.0 else parsed
            self._aplicar_zoom(factor)

    @rx.event
    def restablecer_vista_imagen(self):
        self._restablecer_vista_imagen_interna()

    @rx.event
    def iniciar_arrastre_imagen(self, client_x: float, client_y: float):
        x = _parsear_flotante(client_x)
        y = _parsear_flotante(client_y)
        if x is None or y is None or self.zoom_imagen <= ZOOM_MINIMO:
            return
        self.arrastrando_imagen = True
        self.ultimo_cursor_x = x
        self.ultimo_cursor_y = y

    @rx.event
    def mover_arrastre_imagen(self, client_x: float, client_y: float):
        if not self.arrastrando_imagen or self.zoom_imagen <= ZOOM_MINIMO:
            return
        x = _parsear_flotante(client_x)
        y = _parsear_flotante(client_y)
        if x is None or y is None:
            return
        dx = x - self.ultimo_cursor_x
        dy = y - self.ultimo_cursor_y
        self.desplazamiento_x = _limitar_pan(self.desplazamiento_x + dx)
        self.desplazamiento_y = _limitar_pan(self.desplazamiento_y + dy)
        self.ultimo_cursor_x = x
        self.ultimo_cursor_y = y

    @rx.event
    def finalizar_arrastre_imagen(self):
        self.arrastrando_imagen = False

    @rx.event
    def desplazar_imagen_teclado(self, delta_x: float, delta_y: float):
        if self.zoom_imagen <= ZOOM_MINIMO:
            return
        dx = _parsear_flotante(delta_x)
        dy = _parsear_flotante(delta_y)
        if dx is None or dy is None:
            return
        self.desplazamiento_x = _limitar_pan(self.desplazamiento_x + dx)
        self.desplazamiento_y = _limitar_pan(self.desplazamiento_y + dy)

    @rx.event
    def manejar_rueda_imagen(self, delta_y: float):
        dy = _parsear_flotante(delta_y)
        if dy is None or dy == 0:
            return
        if dy < 0:
            self.aumentar_zoom_imagen()
        else:
            self.reducir_zoom_imagen()

    @rx.event
    def manejar_tecla_visor_imagen(self, key: str):
        if not self.dialogo_imagen_abierto:
            return
        if key in ("+", "="):
            self.aumentar_zoom_imagen()
        elif key in ("-", "_"):
            self.reducir_zoom_imagen()
        elif key == "0":
            self.restablecer_vista_imagen()
        elif self.zoom_imagen > ZOOM_MINIMO:
            if key == "ArrowLeft":
                self.desplazar_imagen_teclado(PASO_TECLADO_PAN, 0.0)
            elif key == "ArrowRight":
                self.desplazar_imagen_teclado(-PASO_TECLADO_PAN, 0.0)
            elif key == "ArrowUp":
                self.desplazar_imagen_teclado(0.0, PASO_TECLADO_PAN)
            elif key == "ArrowDown":
                self.desplazar_imagen_teclado(0.0, -PASO_TECLADO_PAN)

    # ── Eventos de configuración visual y temporizador ──────────────────────
    @rx.event
    def set_escala_letra(self, valor: str):
        if valor in ESCALA_TIPOGRAFICA:
            self.escala_letra = valor

    @rx.event
    def set_color_acento(self, color: LiteralAccentColor):
        self.color_acento = color

    @rx.event
    def set_temporizador_activo(self, activo: bool):
        self.temporizador_activo = bool(activo)
        if not self.temporizador_activo:
            self.temporizador_pausado = False

    @rx.event
    def toggle_pausar_temporizador(self):
        if not self.temporizador_activo:
            return

        if self.temporizador_pausado and self.segundos_restantes <= 0:
            self._restablecer_contador(activar=True)
            return

        self.temporizador_pausado = not self.temporizador_pausado

    @rx.event
    def set_mostrar_banner_tiempo(self, visible: bool):
        self.mostrar_banner_tiempo = bool(visible)

    @rx.event
    def seleccionar_preset_minutos(self, minutos: int):
        parsed = _parsear_entero(minutos)
        if parsed is not None:
            self._configurar_duracion_minutos(parsed, es_preset=True)

    @rx.event
    def set_minutos_personalizados(self, valor: str):
        parsed = _parsear_entero(valor)
        if parsed is not None:
            self._configurar_duracion_minutos(parsed, es_preset=False)

    @rx.event
    def reiniciar_temporizador(self):
        self._restablecer_contador(activar=True)

    # ── Eventos de visibilidad por hover ────────────────────────────────────
    @rx.event
    def set_hover_barra_superior(self, visible: bool):
        self.hover_barra_superior = bool(visible)

    @rx.event
    def set_hover_zona_izquierda(self, visible: bool):
        self.hover_zona_izquierda = bool(visible)

    @rx.event
    def set_hover_zona_derecha(self, visible: bool):
        self.hover_zona_derecha = bool(visible)

    # ── Eventos de navegación ───────────────────────────────────────────────
    @rx.event
    def ir_a_pagina(self, indice: int):
        destino = _parsear_entero(indice)
        if destino is not None and 0 <= destino <= self.total_diapositivas:
            self.pagina_actual = destino

    @rx.event
    def ir_a_configuracion(self):
        self.pagina_actual = 0

    @rx.event
    def iniciar_presentacion(self):
        if self.segundos_restantes <= 0:
            self._restablecer_contador(activar=self.temporizador_activo)
        else:
            self.temporizador_pausado = False
        self.pagina_actual = 1

    @rx.event
    def subir_pagina(self):
        if self.dialogo_imagen_abierto:
            return
        if self.pagina_actual == 0:
            self.iniciar_presentacion()
        elif self.pagina_actual < self.total_diapositivas:
            self.pagina_actual += 1

    @rx.event
    def bajar_pagina(self):
        if self.dialogo_imagen_abierto:
            return
        if self.pagina_actual > 0:
            self.pagina_actual -= 1

    @rx.event
    def siguiente_pagina(self):
        self.subir_pagina()

    @rx.event
    def anterior_pagina(self):
        self.bajar_pagina()

    @rx.event
    def flecha_izquierda(self):
        self.bajar_pagina()

    @rx.event
    def flecha_derecha(self):
        self.subir_pagina()

    @rx.event
    def manejar_tecla_presentador(self, key: str):
        if self.dialogo_imagen_abierto:
            self.manejar_tecla_visor_imagen(key)
            return
        if key in TECLAS_SIGUIENTE:
            self.subir_pagina()
        elif key in TECLAS_ANTERIOR:
            self.bajar_pagina()

    @rx.event
    def on_key(self, key: str):
        self.manejar_tecla_presentador(key)

    @rx.event
    def sincronizar_total_diapositivas(self):
        self.total_diapositivas = TOTAL_DIAPOSITIVAS

    # ── Loop asíncrono del temporizador ────────────────────────────────────
    @rx.event(background=True)
    async def iniciar_loop_temporizador(self):
        clave = self._clave_sesion()
        previa = _loops_temporizador.get(clave)
        if previa and not previa.done():
            return

        tarea_actual = asyncio.current_task()
        if tarea_actual is not None:
            _loops_temporizador[clave] = tarea_actual

        try:
            while True:
                await asyncio.sleep(1)
                async with self:
                    if not self.temporizador_activo or self.temporizador_pausado:
                        continue
                    if self.pagina_actual == 0:
                        continue
                    if self.segundos_restantes > 0:
                        self.segundos_restantes -= 1
        except asyncio.CancelledError:
            raise
        finally:
            if _loops_temporizador.get(clave) is tarea_actual:
                _loops_temporizador.pop(clave, None)

    # ── Propiedades computadas ───────────────────────────────────────────────
    @rx.var
    def _escala_actual(self) -> Dict[str, str]:
        return ESCALA_TIPOGRAFICA.get(self.escala_letra, ESCALA_TIPOGRAFICA["normal"])

    @rx.var
    def tam_titulo(self) -> str:
        return self._escala_actual["titulo"]

    @rx.var
    def tam_subtitulo(self) -> str:
        return self._escala_actual["subtitulo"]

    @rx.var
    def tam_cuerpo(self) -> str:
        return self._escala_actual["cuerpo"]

    @rx.var
    def tam_nota(self) -> str:
        return self._escala_actual["nota"]

    @rx.var
    def tiempo_restante_formateado(self) -> str:
        mins, segs = divmod(max(0, self.segundos_restantes), 60)
        return f"{mins:02d}:{segs:02d}"

    @rx.var
    def porcentaje_tiempo_restante(self) -> int:
        if self.segundos_totales <= 0:
            return 0
        return max(
            0,
            min(100, int((self.segundos_restantes / self.segundos_totales) * 100)),
        )

    @rx.var
    def tiempo_por_agotarse(self) -> bool:
        return bool(
            self.temporizador_activo
            and 0 < self.segundos_restantes <= self.umbral_alerta_segundos
        )

    @rx.var
    def tiempo_agotado(self) -> bool:
        return bool(self.temporizador_activo and self.segundos_restantes <= 0)

    @rx.var
    def indices_diapositivas(self) -> List[int]:
        return list(range(1, self.total_diapositivas + 1))

    @rx.var
    def puede_retroceder(self) -> bool:
        return self.pagina_actual > 0

    @rx.var
    def puede_avanzar(self) -> bool:
        return self.pagina_actual < self.total_diapositivas

    @rx.var
    def zoom_porcentaje_texto(self) -> str:
        return f"{int(round(self.zoom_imagen * 100))}%"

    @rx.var
    def puede_mover_imagen(self) -> bool:
        return self.zoom_imagen > ZOOM_MINIMO


__all__ = [
    "ESCALA_TIPOGRAFICA",
    "EstadoPresentacion",
    "IMAGEN_CASO_USO",
    "IMAGEN_INTRODUCCION_CARRERAS",
    "IMAGEN_POR_DEFECTO",
    "LIMITE_PAN_MAXIMO",
    "LOGO_INFORMATICA",
    "LOGO_UMSA",
    "MAX_MINUTOS",
    "MIN_MINUTOS",
    "PASO_TECLADO_PAN",
    "PASO_ZOOM",
    "PRESETS_MINUTOS",
    "TECLAS_ANTERIOR",
    "TECLAS_SIGUIENTE",
    "TOTAL_DIAPOSITIVAS",
    "ZOOM_MAXIMO",
    "ZOOM_MINIMO",
]