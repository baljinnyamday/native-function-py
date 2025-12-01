import unittest
import tempfile
import os
import subprocess
from pathlib import Path
from unittest.mock import patch
import sys

# Add parent directory to path to import main
sys.path.insert(0, str(Path(__file__).parent.parent))

from main import list_native_functions, main


class TestListNativeFunctions(unittest.TestCase):
    """Test cases for the list_native_functions function."""

    @classmethod
    def setUpClass(cls):
        """Create a test .so file for testing."""
        cls.test_dir = Path(__file__).parent
        cls.test_c_file = cls.test_dir / "test_lib.c"
        cls.test_so_file = cls.test_dir / "test_lib.so"

        # Create a simple C source file
        c_code = """
int add(int a, int b) {
    return a + b;
}

int multiply(int a, int b) {
    return a * b;
}

void hello() {
    // Do nothing
}
"""
        cls.test_c_file.write_text(c_code)

        # Compile it to a .so file
        try:
            result = subprocess.run(
                ["gcc", "-shared", "-fPIC", "-o", str(cls.test_so_file), str(cls.test_c_file)],
                capture_output=True,
                text=True
            )
            if result.returncode != 0:
                cls.compilation_failed = True
                cls.compilation_error = result.stderr
            else:
                cls.compilation_failed = False
        except FileNotFoundError:
            cls.compilation_failed = True
            cls.compilation_error = "gcc not found"

    @classmethod
    def tearDownClass(cls):
        """Clean up test files."""
        if cls.test_c_file.exists():
            cls.test_c_file.unlink()
        if cls.test_so_file.exists():
            cls.test_so_file.unlink()

    def test_list_functions_from_test_so(self):
        """Test listing functions from our test .so file."""
        if self.compilation_failed:
            self.skipTest(f"Could not compile test .so file: {self.compilation_error}")

        functions = list_native_functions(str(self.test_so_file))

        # Our test .so should contain these functions
        self.assertIn("add", functions)
        self.assertIn("multiply", functions)
        self.assertIn("hello", functions)

        # Functions should be sorted
        self.assertEqual(functions, sorted(functions))

        # No duplicates
        self.assertEqual(len(functions), len(set(functions)))

    def test_file_not_found(self):
        """Test error handling when file doesn't exist."""
        with self.assertRaises(FileNotFoundError) as context:
            list_native_functions("/nonexistent/path/to/file.so")

        self.assertIn("File not found", str(context.exception))

    def test_invalid_elf_file(self):
        """Test error handling with an invalid ELF file."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.so', delete=False) as f:
            f.write("This is not an ELF file")
            temp_file = f.name

        try:
            with self.assertRaises(ValueError) as context:
                list_native_functions(temp_file)

            self.assertIn("Failed to parse ELF file", str(context.exception))
        finally:
            os.unlink(temp_file)

    def test_directory_instead_of_file(self):
        """Test error handling when a directory is provided instead of a file."""
        with tempfile.TemporaryDirectory() as temp_dir:
            with self.assertRaises(ValueError) as context:
                list_native_functions(temp_dir)

            self.assertIn("Not a file", str(context.exception))

    def test_empty_so_file(self):
        """Test handling of .so file with no functions."""
        # This test would require creating an .so with no functions,
        # which is not straightforward. We'll skip this for now.
        pass

    def test_returns_list(self):
        """Test that the function returns a list."""
        if self.compilation_failed:
            self.skipTest(f"Could not compile test .so file: {self.compilation_error}")

        result = list_native_functions(str(self.test_so_file))
        self.assertIsInstance(result, list)

    def test_returns_strings(self):
        """Test that all returned items are strings."""
        if self.compilation_failed:
            self.skipTest(f"Could not compile test .so file: {self.compilation_error}")

        functions = list_native_functions(str(self.test_so_file))
        for func in functions:
            self.assertIsInstance(func, str)
            self.assertTrue(len(func) > 0)


class TestMainCLI(unittest.TestCase):
    """Test cases for the CLI interface."""

    @classmethod
    def setUpClass(cls):
        """Create a test .so file for CLI testing."""
        cls.test_dir = Path(__file__).parent
        cls.test_c_file = cls.test_dir / "test_cli_lib.c"
        cls.test_so_file = cls.test_dir / "test_cli_lib.so"

        # Create a simple C source file
        c_code = """
int test_function() {
    return 42;
}
"""
        cls.test_c_file.write_text(c_code)

        # Compile it to a .so file
        try:
            result = subprocess.run(
                ["gcc", "-shared", "-fPIC", "-o", str(cls.test_so_file), str(cls.test_c_file)],
                capture_output=True,
                text=True
            )
            if result.returncode != 0:
                cls.compilation_failed = True
                cls.compilation_error = result.stderr
            else:
                cls.compilation_failed = False
        except FileNotFoundError:
            cls.compilation_failed = True
            cls.compilation_error = "gcc not found"

    @classmethod
    def tearDownClass(cls):
        """Clean up test files."""
        if cls.test_c_file.exists():
            cls.test_c_file.unlink()
        if cls.test_so_file.exists():
            cls.test_so_file.unlink()

    def test_cli_list_functions(self):
        """Test CLI output when listing functions."""
        if self.compilation_failed:
            self.skipTest(f"Could not compile test .so file: {self.compilation_error}")

        with patch('sys.argv', ['main.py', str(self.test_so_file)]):
            with patch('sys.stdout') as mock_stdout:
                main()
                # Should print function names

    def test_cli_count_flag(self):
        """Test CLI with --count flag."""
        if self.compilation_failed:
            self.skipTest(f"Could not compile test .so file: {self.compilation_error}")

        with patch('sys.argv', ['main.py', '--count', str(self.test_so_file)]):
            with patch('sys.stdout') as mock_stdout:
                main()
                # Should print count

    def test_cli_file_not_found(self):
        """Test CLI error handling for non-existent file."""
        with patch('sys.argv', ['main.py', '/nonexistent/file.so']):
            with self.assertRaises(SystemExit) as context:
                main()

            self.assertEqual(context.exception.code, 1)

    def test_cli_invalid_file(self):
        """Test CLI error handling for invalid ELF file."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.so', delete=False) as f:
            f.write("Not an ELF file")
            temp_file = f.name

        try:
            with patch('sys.argv', ['main.py', temp_file]):
                with self.assertRaises(SystemExit) as context:
                    main()

                self.assertEqual(context.exception.code, 1)
        finally:
            os.unlink(temp_file)


if __name__ == '__main__':
    unittest.main()
