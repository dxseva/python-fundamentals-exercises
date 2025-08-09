# Python Fundamentals Collection

A comprehensive set of Python exercises covering essential programming concepts, data structures, file I/O, and practical applications. These scripts demonstrate progression from basic data types through advanced file processing and cryptographic implementations, showcasing production-ready patterns for data manipulation and CLI tool development.

## Key Techniques

The codebase showcases several important Python patterns and algorithms:

- **Manual CSV parsing with quote handling** - Custom finite state machine for parsing CSV with embedded commas and quotes, avoiding library dependencies in [ex01/read_and_write.py](ex01/read_and_write.py)
- **Command-line argument validation** using `sys.argv` with proper error handling and exit codes
- **Set theory operations** for efficient data filtering, intersection, and difference calculations in [ex07/marketing.py](ex07/marketing.py)
- **Multi-key sorting algorithms** with lambda functions and tuple-based sort keys for complex data ordering
- **Context manager file operations** ensuring proper resource cleanup with `with` statements
- **String tokenization and parsing** using `split()` and manual character iteration for structured data extraction
- **Modular cipher implementation** with custom alphabet support and bidirectional encoding/decoding
- **Dictionary reverse lookup patterns** for efficient key-value relationship mapping
- **Input sanitization and validation** with comprehensive error handling for user inputs

## Technologies

- **Python Standard Library** - Comprehensive use of built-in modules without external dependencies
- **sys module** - Advanced command-line argument processing and program flow control
- **File I/O operations** - Context managers, line-by-line processing, and structured data writing
- **Data structure optimization** - Efficient use of sets, dictionaries, and lists for performance-critical operations
- **String processing algorithms** - Custom parsers and formatters for structured text data

## Project Structure

```
├── ex00/
│   └── data_types.py          # Type introspection and dynamic detection
├── ex01/
│   ├── ds.csv                 # Sample data science job listings
│   ├── ds.tsv                 # Converted tab-separated format
│   └── read_and_write.py      # CSV to TSV converter with quote handling
├── ex02/
│   └── stock_prices.py        # Company name to stock price lookup
├── ex03/
│   └── ticker_symbols.py      # Reverse ticker to company mapping
├── ex04/
│   └── to_dictionary.py       # Tuple list to dictionary conversion
├── ex05/
│   └── all_stocks.py          # Multi-input stock analysis tool
├── ex06/
│   └── dict_sorter.py         # Advanced multi-criteria sorting
├── ex07/
│   └── marketing.py           # Customer segmentation with set operations
├── ex08/
│   ├── employee.tsv           # Generated employee data
│   ├── letter_starter.py      # Email template generator
│   └── names_extractor.py     # Email to TSV data processor
├── ex09/
│   └── caesar.py              # Caesar cipher with custom alphabet
├── ds.csv                     # Root dataset for data science positions
└── employees.tsv              # Root employee information dataset
```

**ex00/** - Demonstrates Python's built-in `type()` introspection and `__name__` attribute access for dynamic type detection across all primitive and collection types

**ex01/** - Contains sophisticated file processing with quote-aware CSV parsing using finite state machine approach in `read_and_write.py`, converting `ds.csv` to `ds.tsv` while handling embedded commas and nested quotes

**ex02/** - Implements command-line stock price lookup in `stock_prices.py` with nested dictionary access patterns and proper argument validation using `sys.argv` length checking

**ex03/** - Shows reverse dictionary lookup techniques in `ticker_symbols.py` using iterator patterns and `items()` method for efficient key-value pair traversal with early termination

**ex04/** - Demonstrates tuple unpacking in loops and dictionary transformation in `to_dictionary.py` using traditional iteration patterns for data structure conversion

**ex05/** - Features advanced string processing in `all_stocks.py` with `split()`, `strip()`, and `capitalize()` methods, plus comprehensive input validation for comma-separated value parsing

**ex06/** - Implements multi-criteria sorting in `dict_sorter.py` using custom key functions with tuple-based sorting priorities, demonstrating negative integer sorting for descending order

**ex07/** - Showcases practical set theory operations in `marketing.py` for customer segmentation analysis with modular function design and sorted output generation

**ex08/** - Contains dual-mode data processing: `letter_starter.py` for email template generation with string formatting, and `names_extractor.py` for TSV file creation with structured data writing

**ex09/** - Implements Caesar cipher in `caesar.py` with custom 38-character alphabet including special characters, featuring modular arithmetic for position wrapping and bidirectional encoding/decoding

The progression demonstrates increasingly sophisticated Python concepts, from basic type introspection through complex file parsing, data analysis, and cryptographic implementations suitable for production environments.
