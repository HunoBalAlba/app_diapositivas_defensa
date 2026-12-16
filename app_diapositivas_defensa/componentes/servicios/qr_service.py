from __future__ import annotations

import io
from enum import Enum
from pathlib import Path
from typing import Optional, Tuple, Union

import qrcode
from qrcode.image.svg import SvgPathImage
from PIL import Image, ImageDraw


class QRErrorCorrection(Enum):
    """Niveles de corrección de errores (Error Correction Code)."""
    LOW = qrcode.constants.ERROR_CORRECT_L       # ~7% de recuperación
    MEDIUM = qrcode.constants.ERROR_CORRECT_M    # ~15% de recuperación
    QUARTILE = qrcode.constants.ERROR_CORRECT_Q  # ~25% de recuperación
    HIGH = qrcode.constants.ERROR_CORRECT_H      # ~30% de recuperación (Recomendado para logos)


class QRGeneratorService:
    """
    Servicio profesional para la generación, personalización y almacenamiento
    de códigos QR en Python. Soporta superposición de logos, exportación a disco,
    memoria (bytes) y formato vectorial SVG.
    """

    def __init__(
        self,
        default_box_size: int = 10,
        default_border: int = 4,
        default_error_correction: QRErrorCorrection = QRErrorCorrection.HIGH,
    ):
        """
        Inicializa el servicio con configuraciones por defecto.
        
        :param default_box_size: Tamaño en píxeles de cada módulo/cuadrado del QR.
        :param default_border: Margen de bloques blancos alrededor del código (mínimo 4 recomendado).
        :param default_error_correction: Nivel por defecto de recuperación de errores.
        """
        self.default_box_size = default_box_size
        self.default_border = default_border
        self.default_error_correction = default_error_correction

    def _create_qr_instance(
        self,
        data: str,
        error_correction: QRErrorCorrection,
        box_size: int,
        border: int,
    ) -> qrcode.QRCode:
        """Helper interno para configurar e inicializar la instancia base de QRCode."""
        if not data:
            raise ValueError("El texto o URL para el código QR no puede estar vacío.")

        qr = qrcode.QRCode(
            version=None,  # Ajuste automático del tamaño de matriz según el volumen de datos
            error_correction=error_correction.value,
            box_size=box_size,
            border=border,
        )
        qr.add_data(data)
        qr.make(fit=True)
        return qr

    def generate_image(
        self,
        data: str,
        fill_color: str = "#000000",
        back_color: str = "#FFFFFF",
        logo_path: Optional[Union[str, Path]] = None,
        logo_max_ratio: float = 0.20,
        box_size: Optional[int] = None,
        border: Optional[int] = None,
        error_correction: Optional[QRErrorCorrection] = None,
    ) -> Image.Image:
        """
        Genera una imagen PIL.Image del código QR con opciones de personalización y logo.
        
        :param data: El texto o URL a codificar.
        :param fill_color: Color del patrón del código QR (hexadecimal o nombre de color).
        :param back_color: Color de fondo.
        :param logo_path: Ruta opcional a una imagen de logotipo para insertar en el centro.
        :param logo_max_ratio: Proporción máxima que ocupará el logo respecto al QR (máx 0.22 recomendado).
        :param box_size: Tamaño en píxeles de cada punto.
        :param border: Espesor del borde en módulos.
        :param error_correction: Nivel de corrección de errores.
        :return: Objeto PIL.Image generado.
        """
        b_size = box_size if box_size is not None else self.default_box_size
        b_border = border if border is not None else self.default_border
        err_corr = error_correction if error_correction is not None else self.default_error_correction

        # Si se usa logo, forzar corrección alta para asegurar legibilidad
        if logo_path is not None:
            err_corr = QRErrorCorrection.HIGH

        qr = self._create_qr_instance(data, err_corr, b_size, b_border)
        
        # Generar imagen base del QR
        qr_img = qr.make_image(
            fill_color=fill_color,
            back_color=back_color
        ).convert("RGBA")

        # Insertar logotipo central si es provisto
        if logo_path:
            qr_img = self._embed_logo(qr_img, logo_path, logo_max_ratio)

        return qr_img

    def _embed_logo(
        self,
        qr_img: Image.Image,
        logo_path: Union[str, Path],
        max_ratio: float
    ) -> Image.Image:
        """Incrusta un logo centrado en la imagen del código QR con margen de protección."""
        path_obj = Path(logo_path)
        if not path_obj.exists():
            raise FileNotFoundError(f"El logotipo en la ruta '{logo_path}' no existe.")

        logo = Image.open(path_obj).convert("RGBA")
        qr_w, qr_h = qr_img.size

        # Calcular tamaño óptimo del logo manteniendo proporción
        max_logo_w = int(qr_w * max_ratio)
        max_logo_h = int(qr_h * max_ratio)

        logo.thumbnail((max_logo_w, max_logo_h), Image.Resampling.LANCZOS)
        logo_w, logo_h = logo.size

        # Posición central
        pos_x = (qr_w - logo_w) // 2
        pos_y = (qr_h - logo_h) // 2

        # Crear un fondo blanco con borde alrededor del logo para separarlo de los módulos
        padding = 4
        logo_bg = Image.new(
            "RGBA",
            (logo_w + padding * 2, logo_h + padding * 2),
            "#FFFFFF"
        )
        
        # Pegar fondo y luego el logo sobre el QR
        qr_img.paste(logo_bg, (pos_x - padding, pos_y - padding), logo_bg)
        qr_img.paste(logo, (pos_x, pos_y), logo)

        return qr_img

    def generate_bytes(
        self,
        data: str,
        img_format: str = "PNG",
        **kwargs
    ) -> bytes:
        """
        Genera el código QR y lo retorna como un array de bytes en memoria.
        Ideal para endpoints HTTP, APIs REST o almacenamiento en la nube (S3).
        """
        img = self.generate_image(data, **kwargs)
        buffer = io.BytesIO()
        img.save(buffer, format=img_format.upper())
        return buffer.getvalue()

    def generate_svg(
        self,
        data: str,
        box_size: Optional[int] = None,
        border: Optional[int] = None,
        error_correction: Optional[QRErrorCorrection] = None,
    ) -> str:
        """
        Genera el código QR en formato vectorial SVG como cadena de texto.
        """
        b_size = box_size if box_size is not None else self.default_box_size
        b_border = border if border is not None else self.default_border
        err_corr = error_correction if error_correction is not None else self.default_error_correction

        qr = self._create_qr_instance(data, err_corr, b_size, b_border)
        svg_img = qr.make_image(image_factory=SvgPathImage)
        
        buffer = io.BytesIO()
        svg_img.save(buffer)
        return buffer.getvalue().decode("utf-8")

    def save_to_disk(
        self,
        data: str,
        filepath: Union[str, Path],
        **kwargs
    ) -> Path:
        """
        Genera y guarda el código QR directamente en el almacenamiento local.
        """
        path_obj = Path(filepath)
        path_obj.parent.mkdir(parents=True, exist_ok=True)

        if path_obj.suffix.lower() == ".svg":
            svg_content = self.generate_svg(data, **kwargs)
            path_obj.write_text(svg_content, encoding="utf-8")
        else:
            img = self.generate_image(data, **kwargs)
            img.save(path_obj)

        return path_obj


# ── Ejemplo de Uso y Pruebas Unitarias Rápidas ────────────────────────────
if __name__ == "__main__":
    # 1. Instanciar el servicio
    qr_service = QRGeneratorService(box_size=12, border=4)

    # 2. Generación básica y guardado a disco
    try:
        url_destino = "https://ssainstein.com/"
        ruta_salida = Path("qr_instein.png")
        
        qr_service.save_to_disk(
            data=url_destino,
            filepath=ruta_salida,
            fill_color="#1E3A8A",  # Azul oscuro institucional
            back_color="#FFFFFF"
        )
        print(f"✓ Código QR básico guardado exitosamente en: {ruta_salida.resolve()}")

        # 3. Generación en formato vectorial SVG
        ruta_svg = Path("qr_instein.svg")
        qr_service.save_to_disk(data=url_destino, filepath=ruta_svg)
        print(f"✓ Código QR vectorial SVG guardado en: {ruta_svg.resolve()}")

        # 4. Generación en bytes (memoria)
        bytes_qr = qr_service.generate_bytes(url_destino, img_format="PNG")
        print(f"✓ QR generado en memoria: {len(bytes_qr)} bytes.")

    except Exception as e:
        print(f"Error durante la ejecución del servicio: {e}")