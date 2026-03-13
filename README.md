# PDF to Base64 Encoder

A lightweight, standalone Python utility for converting PDF documents into Base64 encoded strings. Useful for embedding payloads into HTML smuggling templates, transmission over text-based protocols, or simple document obfuscation.

## Features
- **Binary-Safe**: Handles raw PDF data via buffered reading.
- **Flexible Output**: Print encoded strings directly to the terminal or save them to a file.
- **Lightweight**: Zero external dependencies (uses Python standard library only).

## Installation

1. Clone or download the repository.
2. Ensure you have Python 3.x installed.

## Usage

### Basic Conversion (Print to Terminal)
```powershell
python pdf_to_b64.py invoice.pdf
```

### Save Output to File
```powershell
python pdf_to_b64.py invoice.pdf output.txt
```

## How it Works
The script reads the input file in binary mode (`rb`), applies Base64 encoding using the `base64` module, and decodes the result into a UTF-8 string. This ensures the output is safe for inclusion in HTML, JSON, or other text-based formats.

---
*Disclaimer: This tool is intended for educational and authorized penetration testing purposes only.*
