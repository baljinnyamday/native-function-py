.PHONY: all install compile test demo clean help

# Default target - run everything
all: install compile test demo

# Install Python dependencies
install:
	@echo "Installing dependencies..."
	pip3 install pyelftools pytest

# Compile the example C code to .so file
compile:
	@echo "Compiling example.c to example.so..."
	gcc -shared -fPIC -o example.so example.c
	@echo "Verifying ELF format..."
	file example.so

# Run all tests
test:
	@echo "Running unit tests..."
	pytest -v

# Run demo with the compiled example
demo:
	@echo "\n=== Demo: Listing functions from example.so ==="
	python3 main.py example.so
	@echo "\n=== Demo: Count functions in example.so ==="
	python3 main.py --count example.so
	@echo "\n=== Demo: Count functions in libc ==="
	python3 main.py --count /lib/x86_64-linux-gnu/libc.so.6 || python3 main.py --count /lib/aarch64-linux-gnu/libc.so.6 || echo "libc not found at expected location"

# Clean generated files
clean:
	@echo "Cleaning generated files..."
	rm -f example.so example_linux.so
	rm -rf __pycache__ tests/__pycache__ .pytest_cache
	rm -rf *.egg-info build dist
	rm -f tests/test_lib.c tests/test_lib.so tests/test_cli_lib.c tests/test_cli_lib.so
	@echo "Clean complete!"

# Show help
help:
	@echo "Available targets:"
	@echo "  make all       - Install dependencies, compile, run tests, and demo (default)"
	@echo "  make install   - Install Python dependencies"
	@echo "  make compile   - Compile example.c to example.so"
	@echo "  make test      - Run unit tests"
	@echo "  make demo      - Run demonstration with examples"
	@echo "  make clean     - Remove generated files"
	@echo "  make help      - Show this help message"
