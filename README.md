# Regex Tester

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Test regular expressions against sample text with findall, match, search, sub and split modes.

## Features

- Five modes: findall, match, search, sub and split
- Case-insensitive matching with --ignore-case
- Clear error messages for invalid patterns

## How to Run

```bash
python3 regex_tester.py
```

Or with arguments:

```bash
python3 regex_tester.py --pattern "\d+" --text "Order 123 has 45 items"
```

No extra packages needed - Python standard library only.

## Example Output

```
Matches (2): ['123', '45']
```

## Author

**Shabd Vyas** - Junior AI Engineer
