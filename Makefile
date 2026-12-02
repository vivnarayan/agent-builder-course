.PHONY: docs docs-build

# Serve the course site at http://127.0.0.1:8000 with live reload.
docs:
	uv run --group docs mkdocs serve

# Build the static site into site/. Open site/index.html directly in a browser.
docs-build:
	uv run --group docs mkdocs build --strict
