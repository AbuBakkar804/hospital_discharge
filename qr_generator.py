import qrcode
import os

def generate_qr(data: str, output_path="assets/qr_code.png"):
    os.makedirs("assets", exist_ok=True)
    qr = qrcode.make(data)
    qr.save(output_path)
    return output_path
