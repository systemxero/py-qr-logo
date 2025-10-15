from typing import Optional

# Placeholder for QR code generation logic

def generate_qr_with_logo(url: str, output: str, logo: Optional[str] = None):
    """
    Generate a QR code for the given URL and save it to the output file.
    If a logo file is provided, embed it in the center of the QR code.
    """
    import qrcode
    from PIL import Image

    # Generate QR code with high error correction
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert('RGB')

    # Embed logo if provided
    if logo:
        logo_img = Image.open(logo)
        # Calculate logo size (e.g., 20% of QR code size)
        qr_width, qr_height = img.size
        logo_size = int(qr_width * 0.2)
        logo_img = logo_img.resize((logo_size, logo_size), Image.LANCZOS)

        # Calculate position for the logo
        pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
        img.paste(logo_img, pos, mask=logo_img if logo_img.mode == 'RGBA' else None)

    img.save(output)
