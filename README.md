# SO Function Lister

A Python tool to list native functions available in shared object (.so) files on Linux.

## Features

- Lists all native functions from Linux shared object files
- Parses ELF format files using pyelftools
- Clean command-line interface
- Comprehensive error handling
- Full unit test coverage

## Quick Start (Linux)

```bash
# Run everything at once - installs dependencies, compiles example, runs tests
make

# Or run individual steps:
make install   # Install dependencies
make compile   # Compile example.so
make test      # Run tests
make demo      # Run demo with examples
make clean     # Clean up generated files
```

## Requirements

- Python >= 3.10
- Linux operating system (for .so files)
- GCC (for compiling example .so files)
- pip3 (Python package manager)

## Installation

```bash
# Using Make (recommended)
make install

# Or manually with pip
pip install -e .

# Install with development dependencies (includes pytest)
pip install -e ".[dev]"
```

## Usage

### Command Line

```bash
# List all functions in a shared object file
python main.py /path/to/library.so

# Or use the installed script
so-list /path/to/library.so

# Show only the count of functions
python main.py --count /path/to/library.so
```

### As a Python Module

```python
from main import list_native_functions

# Get list of functions
functions = list_native_functions("/path/to/library.so")
for func in functions:
    print(func)
```

## Examples

```bash
# List functions from libc
python main.py /usr/lib/libc.so.6

# List functions from a custom library
python main.py ./mylib.so

# Get function count
python main.py --count /usr/lib/libm.so.6
```

## Testing

Run the unit tests with pytest:

```bash
# Install dev dependencies first
pip install -e ".[dev]"

# Run tests
pytest

# Run tests with verbose output
pytest -v

# Run specific test file
pytest tests/test_main.py
```

The test suite includes:
- Tests for listing functions from compiled .so files
- Error handling tests (file not found, invalid ELF files, etc.)
- CLI interface tests
- Output format validation

**Note:** The tests require GCC to compile test .so files. If GCC is not available, some tests will be skipped.

## How It Works

The tool uses the `pyelftools` library to:
1. Parse the ELF (Executable and Linkable Format) structure of .so files
2. Extract symbol tables (.symtab and .dynsym sections)
3. Filter for function symbols (STT_FUNC type)
4. Return a sorted, deduplicated list of function names

## Error Handling

The tool provides clear error messages for:
- File not found errors
- Invalid ELF file format
- Directories provided instead of files
- Other parsing errors

## Development

```bash
# Clone the repository
git clone <repository-url>
cd jet-intern

# Install in development mode
pip install -e ".[dev]"

# Run tests
pytest

# Run specific tests
pytest tests/test_main.py::TestListNativeFunctions::test_list_functions_from_test_so
```