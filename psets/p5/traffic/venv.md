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

- `opencv-python==5.1.0.95`
- `scikit-learn==1.9.1`
- `tensorflow==2.21.0`

To list every installed package, run `uv pip list --python .venv/bin/python`.

## Recreate the environment

If `.venv` is missing, run these commands from this project directory.

```sh
uv venv --python 3.12
uv pip install --python .venv/bin/python -r requirements.txt
```
