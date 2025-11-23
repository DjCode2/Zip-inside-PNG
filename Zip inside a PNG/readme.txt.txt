PNG-ZIP Tool - Commandes

ZIP dans un PNG :
python main.py embed <png_input> <zip_input> <png_output> [--keyword <keyword>]

Exemple :
python main.py embed test.png test.zip test_with_zip.png --keyword hiddenzip

Extraire un ZIP depuis un PNG :
python main.py extract <png_input> <zip_output> [--keyword <keyword>]

Exemple :
python main.py extract test_with_zip.png extracted.zip --keyword hiddenzip
