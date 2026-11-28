# Python environment

This project uses Python 3.12 in a local `.venv`.

From this project directory, activate the environment and check the Python version.

```sh
source .venv/bin/activate
python --version
```

Deactivate it when you finish or switch projects.

```sh
deactivate
```

## Installed packages

- `nltk==3.10.4`

The environment also includes the `punkt_tab` data resource.

To list every installed package, run `uv pip list --python .venv/bin/python`.

## Recreate the environment

If `.venv` is missing, run these commands from this project directory.

```sh
uv venv --python 3.12
uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python -m nltk.downloader -d .venv/nltk_data punkt_tab
```
