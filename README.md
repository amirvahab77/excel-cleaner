# Excel Cleaner

A simple Python script that cleans messy Excel files automatically.

## What it does

- Removes completely empty rows
- Trims extra spaces from text cells
- Removes duplicate rows (including ones that differ only by spaces)
- Saves the result as a new, clean Excel file

## Requirements

- Python 3.8+
- pandas and openpyxl

```
pip install pandas openpyxl
```

## Usage

1. Put your Excel file next to `clean.py` and name it `input.xlsx`
2. Run:

```
python clean.py
```

3. Your cleaned data will be saved as `cleaned.xlsx`

To use other file names, edit the last line of `clean.py`:

```python
clean_excel("my_file.xlsx", "my_file_clean.xlsx")
```

## Example

| Before | After |
|---|---|
| 6 rows (1 empty, 2 duplicates, extra spaces) | 3 clean rows |

## Need a custom Excel/data automation script?

I build Python automation tools for data cleaning, reports and web scraping.
Contact: amirvahab77@yahoo.com
