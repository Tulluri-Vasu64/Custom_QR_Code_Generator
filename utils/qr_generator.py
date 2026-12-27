import qrcode
from qrcode.constants import (
    ERROR_CORRECT_L, ERROR_CORRECT_M, ERROR_CORRECT_Q, ERROR_CORRECT_H
)

ERROR_LEVELS = {
    "L": ERROR_CORRECT_L,
    "M": ERROR_CORRECT_M,
    "Q": ERROR_CORRECT_Q,
    "H": ERROR_CORRECT_H,
}

def create_qr_code(data, output_path, fill_color="#123fbd",
                   back_color="#ffffff", box_size=10,
                   error_level="M", border=4):
    if error_level not in ERROR_LEVELS:
        raise ValueError("Choose a valid error-correction level.")
    try:
        # Validate colors before generating the image.
        from PIL import ImageColor
        ImageColor.getrgb(fill_color)
        ImageColor.getrgb(back_color)
    except ValueError:
        raise ValueError("Please choose valid foreground and background colors.")

    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_LEVELS[error_level],
        box_size=box_size,
        border=border
    )
    qr.add_data(data)
    qr.make(fit=True)
    image = qr.make_image(fill_color=fill_color, back_color=back_color)
    image.save(output_path)
    return output_path
