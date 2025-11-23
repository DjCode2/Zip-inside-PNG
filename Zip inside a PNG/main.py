import argparse
from ZipintoPNG import embed_zip_in_png
from extractzip import extract_zip_from_png

def main():
    parser = argparse.ArgumentParser(description="Cacher ou extraire un ZIP dans un PNG via zTXt")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # ----- Commande embed -----
    parser_embed = subparsers.add_parser("embed", help="Insérer un ZIP dans un PNG")
    parser_embed.add_argument("png_input", help="PNG original")
    parser_embed.add_argument("zip_input", help="Fichier ZIP à cacher")
    parser_embed.add_argument("png_output", help="PNG de sortie")
    parser_embed.add_argument("--keyword", default="hiddenzip", help="Mot-clé pour le chunk zTXt")

    # ----- Commande extract -----
    parser_extract = subparsers.add_parser("extract", help="Extraire un ZIP depuis un PNG")
    parser_extract.add_argument("png_input", help="PNG contenant le ZIP")
    parser_extract.add_argument("zip_output", help="Nom du ZIP à extraire")
    parser_extract.add_argument("--keyword", default="hiddenzip", help="Mot-clé du chunk zTXt")

    args = parser.parse_args()

    if args.command == "embed":
        embed_zip_in_png(args.png_input, args.zip_input, args.png_output, args.keyword)
    elif args.command == "extract":
        extract_zip_from_png(args.png_input, args.keyword, args.zip_output)

if __name__ == "__main__":
    main()
