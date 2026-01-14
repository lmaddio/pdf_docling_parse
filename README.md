# PDF Finder

A simple Python script to recursively find all PDF files in a directory.

## Description

This script takes a directory path as input and searches through all nested folders to find PDF files. It returns a list of absolute paths to all discovered PDFs.

## Usage

```bash
python find_pdfs.py <directory_path>
```

### Example

```bash
python find_pdfs.py ~/Documents
```

## How It Works

1. **Input**: Receives a directory path as a command-line argument
2. **Validation**: Checks if the path exists and is a valid directory
3. **Search**: Uses `pathlib.Path.rglob("*.pdf")` to recursively find all `.pdf` files
4. **Output**: Prints the total count and list of absolute paths to all found PDFs

## Function API

You can also import and use the `find_pdf_files()` function in your own code:

```python
from find_pdfs import find_pdf_files

pdf_list = find_pdf_files("/path/to/directory")
```

### Parameters
- `directory_path` (str): Path to the directory to search

### Returns
- `list[str]`: List of absolute paths to PDF files

### Exceptions
- `FileNotFoundError`: If the directory does not exist
- `NotADirectoryError`: If the path is not a directory
