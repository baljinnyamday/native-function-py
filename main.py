import argparse
import sys
from pathlib import Path
from typing import List
from elftools.elf.elffile import ELFFile


def list_native_functions(so_file_path: str) -> List[str]:
    """
    Extract native function names from a shared object (.so) file.

    Args:
        so_file_path: Path to the .so file

    Returns:
        List of function names found in the shared object

    Raises:
        FileNotFoundError: If the file doesn't exist
        ValueError: If the file is not a valid ELF file
    """
    file_path = Path(so_file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {so_file_path}")

    if not file_path.is_file():
        raise ValueError(f"Not a file: {so_file_path}")

    functions = []

    try:
        with open(file_path, 'rb') as f:
            elffile = ELFFile(f)

            # Get the symbol tables (.symtab and .dynsym)
            for section in elffile.iter_sections():
                if section.name in ['.symtab', '.dynsym']:
                    for symbol in section.iter_symbols():
                        # Filter for function symbols (STT_FUNC)
                        if symbol['st_info']['type'] == 'STT_FUNC':
                            # Only include named symbols (not empty names)
                            if symbol.name:
                                functions.append(symbol.name)
    except Exception as e:
        raise ValueError(f"Failed to parse ELF file: {e}")

    # Remove duplicates and sort
    return sorted(set(functions))


def main():
    """Main entry point for the CLI tool."""
    parser = argparse.ArgumentParser(
        description='List native functions from Linux shared object (.so) files',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s /usr/lib/libc.so.6
  %(prog)s mylib.so
        """
    )

    parser.add_argument(
        'so_file',
        help='Path to the shared object (.so) file'
    )

    parser.add_argument(
        '-c', '--count',
        action='store_true',
        help='Show count of functions instead of listing them'
    )

    args = parser.parse_args()

    try:
        functions = list_native_functions(args.so_file)

        if args.count:
            print(f"Total functions: {len(functions)}")
        else:
            if functions:
                for func in functions:
                    print(func)
            else:
                print("No functions found in the shared object file.")

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
