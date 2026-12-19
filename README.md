err-import-example
==================

*This is an example repository for [errbot](https://errbot.io/)
demonstrating multiple plugins (`A` and `B`) importing from a shared `common` module.*


Installation
------------

### Using Errbot's `!repos install`

Execute `!repos install errbotio/err-import-example`.

### Using `pip` (entry point package)

```bash
pip install git+https://github.com/errbotio/err-import-example.git
```

Errbot will automatically discover both plugins (`A` and `B`) via the `errbot.plugins` entry points.


Usage
-----

Execute `!help A` or `!help B` to get an overview of available commands.

### Examples

```text
!a
!b
```


Testing & Development
---------------------

Requires Python 3.12 or newer.

1. Create a virtual environment and install the plugin with development dependencies:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install ".[dev]"
   ```

2. Run the test suite:

   ```bash
   pytest -v
   ```

3. Run linting, import sorting, and formatting checks (or install the git pre-commit hook):

   ```bash
   ruff check .
   ruff format --check .
   ```

   To run checks automatically before every commit:

   ```bash
   pre-commit install
   pre-commit run --all-files
   ```
