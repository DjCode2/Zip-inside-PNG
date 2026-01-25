# **Zip Inside a PNG**

---

## **Description**

This project was made to help me understand how PNG files store their data (and also just to have some fun).  
It’s a small program that “hides” a `.zip` file inside a PNG image by placing it in a **zTXt chunk**.  
It’s not really hidden, but it shows the idea of how data can be embedded inside PNG metadata.

There is **no license**, so feel free to take anything you want.

---

## **Requirements**

You need Python and a few modules:

- `argparse`

Install with:

```
pip install argparse
```
--- 
## **PNG-ZIP Tool - Commandes**

ZIP dans un PNG :
```
python main.py embed <png_input> <zip_input> <png_output> [--keyword <keyword>]
```
Exemple :
```
python main.py embed test.png test.zip test_with_zip.png --keyword hiddenzip
```
Extraire un ZIP depuis un PNG :
```
python main.py extract <png_input> <zip_output> [--keyword <keyword>]
```

Exemple :
```
python main.py extract test_with_zip.png extracted.zip --keyword hiddenzip
```
