# Packaging for Linux with PyInstaller

From the project directory, run:

```bash
cd /home/susana/Pac-Man

uv run --with pyinstaller pyinstaller \
  --onedir \
  --name pac-man \
  --add-data "assets:assets" \
  pac-man.py

cp config.json dist/pac-man/config.json
```

`--onedir` creates a folder containing the executable and its dependencies.
`--add-data` includes the sprites.

## Test the build

```bash
cd dist/pac-man
./pac-man config.json
```

The config argument is necessary because [pac-man.py](../pac-man.py) currently
requires it. Players do not need Python installed.

## Create a ZIP to share

From inside the `dist/pac-man` folder:

```bash
cd ..
zip -r pac-man-linux.zip pac-man
```

Recipients can extract it, open a terminal in the extracted folder, and run
`./pac-man config.json`.

Build and test on Linux; compatibility can vary by distribution and CPU
architecture. This particular build command has not yet been tested. Score
saving is not implemented yet.

See the [PyInstaller documentation](https://pyinstaller.org/en/stable/usage.html).