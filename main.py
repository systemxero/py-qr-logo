def main():
    import argparse
    parser = argparse.ArgumentParser(description="Generate a QR code for a URL.")
    parser.add_argument("--url", required=True, help="The URL to encode in the QR code.")
    parser.add_argument("--output", default="qrcode.png", help="Output file name for the QR code image.")
    parser.add_argument("--logo", help="Logo file to embed in the center of the QR code.")
    args = parser.parse_args()

    from qr_generator import generate_qr_with_logo
    generate_qr_with_logo(args.url, args.output, args.logo)


if __name__ == "__main__":
    main()
