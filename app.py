import qrcode
import os
from datetime import datetime

# Pasta onde os QR Codes serão salvos
OUTPUT_DIR = "qrcodes"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def gerar_qrcode(texto: str):
    """Gera um QR Code a partir do texto informado."""
    img = qrcode.make(texto)

    # Nome do arquivo com timestamp
    nome_arquivo = f"qrcode_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    caminho = os.path.join(OUTPUT_DIR, nome_arquivo)

    # Salva a imagem
    img.save(caminho)
    print(f"✅ QR Code salvo em: {caminho}")


if __name__ == "__main__":
    print("=== Gerador de QR Code ===")
    texto = input("Digite o texto ou link para gerar o QR Code: ")
    gerar_qrcode(texto)
