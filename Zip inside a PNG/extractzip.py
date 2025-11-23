import struct
import zlib

def extract_zip_from_png(png_path: str, keyword_to_find: str, output_zip_path: str):
    """
    Extrait un fichier ZIP caché dans un PNG via un chunk zTXt avec mot-clé.

    :param png_path: Chemin vers le PNG contenant le ZIP
    :param keyword_to_find: Mot-clé du chunk zTXt
    :param output_zip_path: Chemin pour écrire le ZIP extrait
    """
    with open(png_path, "rb") as f:
        png_bytes = f.read()

    pos = 8  # ignorer signature PNG
    found = False

    while pos < len(png_bytes):
        length = struct.unpack(">I", png_bytes[pos:pos+4])[0]
        ctype = png_bytes[pos+4:pos+8]
        data_start = pos + 8
        data_end = data_start + length

        if ctype == b'zTXt':
            chunk_data = png_bytes[data_start:data_end]
            try:
                nul_index = chunk_data.index(b'\x00')
                keyword = chunk_data[:nul_index].decode('latin-1')
                comp_method = chunk_data[nul_index + 1]
                if keyword == keyword_to_find:
                    if comp_method != 0:
                        raise ValueError("Compression method non supportée")
                    compressed_payload = chunk_data[nul_index + 2:]
                    zip_bytes = zlib.decompress(compressed_payload)
                    found = True
                    break
            except ValueError:
                pass  # pas le bon chunk ou format incorrect

        pos = data_end + 4

    if not found:
        raise FileNotFoundError(f"Chunk zTXt avec le mot-clé '{keyword_to_find}' non trouvé")

    with open(output_zip_path, "wb") as f:
        f.write(zip_bytes)

    print(f"ZIP extrait : {output_zip_path}, taille : {len(zip_bytes)} octets")


# -----------------------------
# Exemple d'utilisation
# -----------------------------
if __name__ == "__main__":
    extract_zip_from_png(
        png_path="test_with_zip.png",
        keyword_to_find="hiddenzip",
        output_zip_path="extracted.zip"
    )
