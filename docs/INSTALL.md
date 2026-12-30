# Installing Guyanonymous' Drop and Create

This guide is for the standalone app. To get Drop and Create as a tab inside Forge Neo, Forge, reForge or AUTOMATIC1111, see the [extension's install guide](https://github.com/Guyanonymous-x/guyanonymous_drop_and_create_sdwebui_extension/blob/main/docs/INSTALL.md).

**You don't need anything installed beforehand.** You need an internet connection for the first start, and about 2.2 GB of free disk space.

## Step 1: Get Drop and Create

Choose one way.

### A. With git (easiest to update later)

1. If you don't have git, get it from https://git-scm.com/downloads. On macOS, typing `git` in Terminal offers to install it.
2. Open a terminal in the folder where you want Drop and Create:
   - **Windows:** open the folder in File Explorer, click the address bar, type `cmd` and press Enter.
   - **macOS:** open Terminal and type `cd ` (with a space), drag the folder onto the Terminal window, and press Enter.
   - **Linux:** open a terminal in that folder.
3. Run:
   ```
   git clone https://github.com/Guyanonymous-x/guyanonymous_drop_and_create.git
   ```
   This makes a folder called `guyanonymous_drop_and_create`.

### B. Without git

1. Go to https://github.com/Guyanonymous-x/guyanonymous_drop_and_create/releases/latest.
2. Under **Assets**, click **Drop_and_Create_v6.0.1.zip**.
3. Unzip it wherever you like, for example in your Documents folder. It makes a folder called `Drop_and_Create_v6.0.1`.
   - **Windows:** right-click the zip ▸ **Extract All…**. Don't run the app from inside the zip.

## Step 2: Start it

| System | What to do |
|---|---|
| **Windows** | Double-click `start_app.bat`. If Windows shows "Windows protected your PC", click **More info ▸ Run anyway**. |
| **macOS** | Double-click `start_app.command`. The first time, macOS may say it can't be opened: right-click it, choose **Open**, then **Open** again. |
| **Linux** | In a terminal in the folder, run `sh start_app.sh`. |

A window opens and shows what Drop and Create is doing. **Leave this window open while you use the app; closing it stops Drop and Create.**

### What happens the first time

1. **Python.** If Python 3.9 or newer isn't installed, a private copy of Python 3.14 is downloaded into the app's `runtime` folder: 12 MB on Windows (from python.org), 25–70 MB on macOS and Linux (from the python-build-standalone project). Nothing is installed on the computer, and you don't need administrator rights.
2. **The lists.** **Guyanonymous' Wildcards 2027 v6.0** (25 zip files, about 195 MB) is downloaded from [Guy's releases page](https://github.com/Guyanonymous-x/guyanonymous_wildcards_2027/releases/tag/v6.0) and unzipped into `wildcards` (about 1.7 GB).
3. **The index.** Drop and Create reads every list once, which takes two or three minutes.
4. Your browser opens at **http://127.0.0.1:7869/**.

Every download is checked against its known checksum before it's used. The first start takes a few minutes in all; later starts take a few seconds.

Only your own computer can reach the app. It doesn't send your prompts anywhere.

## Updating

- **With git:** in the folder, run `git pull`, then start the app as usual.
- **Without git:** download the new zip, unzip it, and copy your `saved_prompts` folder from the old folder into the new one. To skip downloading the lists again, also copy `wildcards` and `wildcards_index`, if the new version uses the same Wildcards release.

Drop and Create's version number matches the Wildcards 2027 release it is made for; a third number (as in v6.0.1) is a change to the app (a fix or a new feature) that uses the same lists.

### When it moves to a new Wildcards release

The first time you start the new version with older lists, a bar at the top says so. Click **Get the new lists**: they are downloaded, unzipped and read once, while a bar at the top shows how far it is. There are over 300,000 small files: a few minutes on a fast drive, but an hour or more on an external hard drive. You can go on using the app with the old lists meanwhile. Your old `wildcards` folder is moved aside to `wildcards_old_…`, not deleted; once you've checked that nothing of your own is in it, you can delete it. If your lists are in a folder of your own, the app won't touch them: unzip the new release there yourself, then click **Settings ▸ Rebuild the index**.

**From v3.1 to v6.0:** your saved prompts, presets and mixes still work. The same seed gives a different roll than it did in v3.1, because the lists have grown and each part can now be rolled again on its own. Save the prompt's text if you want to keep it exactly.

## Already have the lists?

If you've already downloaded Wildcards 2027 v6.0, unzip the 25 module zips (not ALLMODULES or CORE_Modules, which are bundles of the others) into a folder called `wildcards` inside Drop and Create. Put Guy's `README_Guyanonymous_Wildcards_2027.txt` beside them. Then nothing is downloaded.

## Removing it

Delete the folder. Drop and Create keeps everything, including the private Python and your saved prompts, inside its own folder.

## If something goes wrong

| What you see | What to do |
|---|---|
| "Could not download …" or "did not match its checksum" | Check your internet connection and start again. Finished downloads are kept, so it carries on where it stopped. |
| The window closes at once (Windows) | Open a terminal in the folder and run `start_app.bat`, so you can read the message. |
| "Address already in use" | Drop and Create is already running: look for its window. Or start it on another port: `start_app.bat --port 7870` (or `sh start_app.sh --port 7870`). |
| The browser doesn't open | Open http://127.0.0.1:7869/ yourself. |
| "Please install Python 3.9 or newer" (macOS or Linux) | Your computer type has no ready-made private Python. Install Python from https://www.python.org/downloads/ and start again. |
| The app says the index isn't ready | Wait a few minutes on the first start, or click **Settings ▸ Rebuild the index**. |

To start without opening the browser, add `--no-browser`.
