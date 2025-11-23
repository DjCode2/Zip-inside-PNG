import struct
import zlib

def embed_zip_in_png(png_path: str, zip_path: str, output_png_path: str, keyword: str = "hiddenzip"):
    """
    Cache un fichier ZIP dans un PNG via un chunk zTXt avec mot-clé.

    :param png_path: Chemin vers le PNG original
    :param zip_path: Chemin vers le ZIP à cacher
    :param output_png_path: Chemin du PNG final à générer
    :param keyword: Mot-clé pour le chunk zTXt
    """
    # Lire PNG et ZIP
    with open(png_path, "rb") as f:
        png_bytes = f.read()

    with open(zip_path, "rb") as f:
        zip_bytes = f.read()

    # Compresser le ZIP pour zTXt
    compressed_zip = zlib.compress(zip_bytes)

    # Construire le chunk zTXt avec mot-clé
    # zTXt data = keyword + \x00 + compression_method (0) + compressed_payload
    chunk_data = keyword.encode("latin-1") + b'\x00' + b'\x00' + compressed_zip
    chunk_type = b'zTXt'
    length_bytes = struct.pack(">I", len(chunk_data))
    crc_bytes = struct.pack(">I", zlib.crc32(chunk_type + chunk_data) & 0xffffffff)
    chunk_bytes = length_bytes + chunk_type + chunk_data + crc_bytes

    # Fonction insertion avant IEND
    def insert_chunk_before_iend(png_bytes: bytes, chunk_bytes: bytes) -> bytes:
        pos = 8  # ignorer signature PNG
        while pos < len(png_bytes):
            length = struct.unpack(">I", png_bytes[pos:pos+4])[0]
            ctype = png_bytes[pos+4:pos+8]
            chunk_end = pos + 8 + length + 4
            if ctype == b'IEND':
                return png_bytes[:pos] + chunk_bytes + png_bytes[pos:]
            pos = chunk_end
        raise ValueError("IEND non trouvé dans le PNG")

    # Insérer le chunk et écrire le PNG final
    new_png_bytes = insert_chunk_before_iend(png_bytes, chunk_bytes)
    with open(output_png_path, "wb") as f:
        f.write(new_png_bytes)

    print(f"PNG final généré : {output_png_path}, taille : {len(new_png_bytes)} octets")

