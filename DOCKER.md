# Docker Setup for Testing on Linux

This allows you to test the tool in a real Linux environment, even if you're on macOS.

## Quick Start

### Option 1: Using docker-compose (Recommended)

```bash
# Build and start the container
docker-compose up -d

# Access the container
docker exec -it jet-intern-linux bash

# Inside the container, test the tool:
python3 main.py example_linux.so
python3 main.py --count /lib/x86_64-linux-gnu/libc.so.6  # or /lib/aarch64-linux-gnu/libc.so.6

# Run tests
pytest -v

# Exit the container
exit

# Stop the container when done
docker-compose down
```

### Option 2: Using docker directly

```bash
# Build the image
docker build -t jet-intern .

# Run the container
docker run -d --name jet-intern-linux -v $(pwd):/workspace jet-intern

# Access the container
docker exec -it jet-intern-linux bash

# Inside the container, same commands as above...

# Stop and remove when done
docker stop jet-intern-linux
docker rm jet-intern-linux
```

## What's Inside

- **Ubuntu 22.04** - Real Linux environment
- **Python 3.12** - Latest Python
- **GCC** - For compiling test .so files
- **pyelftools** - For parsing ELF files
- **pytest** - For running tests
- **Your project** - Mounted at `/workspace`

## Example Session

```bash
$ docker-compose up -d
$ docker exec -it jet-intern-linux bash

root@abc123:/workspace# python3 main.py example_linux.so
add
calculate_average
divide
get_magic_number
multiply
...

root@abc123:/workspace# python3 main.py --count /lib/aarch64-linux-gnu/libc.so.6
Total functions: 2697

root@abc123:/workspace# pytest -v
======================== 11 passed in 0.42s =========================

root@abc123:/workspace# exit
$ docker-compose down
```

## Tips

- All changes to files are reflected immediately (volume mounted)
- You can compile your own .so files with gcc inside the container
- System libraries are available at `/lib/` and `/usr/lib/`
