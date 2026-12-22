# Show available commands
default:
    @just --list

# Run the complete development check 
check:
    just lint
    just typecheck
    just test

# Fix formatting and auto-fix lint issues
fix:
    uv run ruff check . --fix
    just format

# Format source code
format:
    uv run ruff format .

# Check lint rules 
lint:
    uv run ruff check .

# Static type checking
typecheck:
    uv run pyright

# Run test suite
test:
    uv run pytest

# Run tests with verbose output
testv:
    uv run pytest -v

# Run tests and show missing coverage
coverage:
    uv run pytest --cov=urbanmobility --cov-report=term-missing

# Prepare branch before commit
ready:
    just fix
    just typecheck
    just test

# Update virtual environment
# uv marks .pth files hidden on macOS, which makes Python's site.py silently
# skip them (breaks the editable install of this package) - unhide before and
# after in case a re-sync happens mid-run too.
sync:
    -find -L .venv -name "*.pth" -exec chflags nohidden {} +
    uv sync
    -find -L .venv -name "*.pth" -exec chflags nohidden {} +

# Clean Python cache files
clean:
    find . -type d -name "__pycache__" -exec rm -rf {} +
    find . -name "*.pyc" -delete

