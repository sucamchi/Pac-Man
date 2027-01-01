# Preparing and uploading the game to itch.io

These steps create a Linux build and upload it to itch.io. Build on a Linux
computer.

## 1. Create the PyInstaller build

Run:

```bash
uv run --with pyinstaller pyinstaller \
  --onedir \
  --name pac-man \
  --add-data "assets:assets" \
  pac-man.py
```

This creates `dist/pac-man/`.

Copy the configuration file into that folder:

```bash
cp config.json dist/pac-man/config.json
```

## 2. Test the build

Open a terminal inside `dist/pac-man` and run:

```bash
./pac-man config.json
```

Check that the window opens, the sprites appear, the menu works, and Pac-Man
can move. Players do not need Python or PyInstaller installed.

## 3. Create the ZIP file

From the project directory, run:

```bash
cd dist
zip -r pac-man-linux.zip pac-man
```

The uploaded file will be `dist/pac-man-linux.zip`.

## 4. Upload to itch.io

1. Sign in to [itch.io](https://itch.io/) and open your dashboard.
2. Choose **Create new project**.
3. Enter a title and description for Pac-Man.
4. Set **Kind of project** to **Downloadable**.
5. Add an icon and screenshots if available.
6. Under **Uploads**, choose **Upload files**.
7. Upload `dist/pac-man-linux.zip`.
8. Select **Linux** as the file type.
9. Do not tick **This file will be played in the browser**.
10. Save and publish the page.

## 5. Download and test it

1. Download the ZIP from the itch.io page.
2. Extract it.
3. Open a terminal in the extracted `pac-man` folder.
4. Run:

```bash
./pac-man config.json
```