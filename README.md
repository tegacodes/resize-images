# Setup notes for `resize_images.py`

Resizes every image in a folder to a square and saves the copies in a new folder. Your originals are never changed.

## Is a virtual environment (venv) necessary?

No. A venv keeps this project's libraries separate from the rest of your computer, which is good practice, but the script runs fine without one. 

## Steps

### 1. Check Python is installed

```sh
python3 --version
```

If you get an error, install Python from [python.org](https://www.python.org/downloads/) first. On Windows, use `py --version`.

### 2. (Optional) Make and activate a venv

```sh
python3 -m venv myenv
source myenv/bin/activate        # Mac / Linux
myenv\Scripts\activate.bat       # Windows
```

Your prompt shows `(myenv)` when it is active. Run the activate line again in each new terminal window.

### 3. Install Pillow

```sh
python -m pip install Pillow
```

Without a venv, this installs Pillow for your whole Python. If you get a permissions error, add `--user` or use a venv.

### 4. Put your images in a folder

For example `photos`, in the same folder as the script.

### 5. Run it

```sh
python resize_images.py photos resized --size 64 --mode crop
```

Use `python3` instead of `python` if your system needs it. Look in the `resized` folder for the results.

## Options

| Option | Meaning |
| --- | --- |
| `--size` | Width and height in pixels (default 32) |
| `--mode crop` | Keep proportions, trim the edges (default) |
| `--mode pad` | Keep the whole picture, add black borders |
| `--mode stretch` | Fill the square by distorting the picture |

Results are saved as PNG files with the same base name (`cat.jpg` becomes `cat.png`).

## If something goes wrong

- **`No module named PIL`**: Pillow is not installed in the Python you are running, or your venv is not activated.
- **`Input folder not found`**: check the folder name, and that you are running the command from the folder that contains it.
