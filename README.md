# Guyanonymous' Drop and Create

Build image prompts from **Guyanonymous' Wildcards 2027** lists: people, animals, creatures, vehicles, objects, furniture, rooms, places, events, styles and more. Pick a subject, choose as much or as little as you like, and get a finished prompt.

The app only reads the lists. It never changes them, and the subjects are the lists' own text; only the builders put a few joining words between the parts ("She wears").

**Version:** Drop and Create's version is the Wildcards 2027 release it is made for. This is **v6.0**, for Wildcards 2027 v6.0; a third number, when there is one, marks a change to the app itself (a fix or a new feature) that uses the same lists. When a new release comes out, the app moves to that number (`APP_VERSION` in `server\cs_core.py`, and `wildcardsRelease` in `drop_and_create.config.json`).

**Guides:** [Install, step by step](docs/INSTALL.md) · [Using Drop and Create](docs/USER_GUIDE.md) · [What changed in the lists since v3.1](docs/WHATS_NEW_V6.md)

## Install

You need nothing installed beforehand. The start file gets whatever is missing the first time you run it.

**1. Get Drop and Create**, either way:

- **With git:**
  ```
  git clone https://github.com/Guyanonymous-x/guyanonymous_drop_and_create.git
  ```
- **Without git:** download `Drop_and_Create_v6.0.zip` from https://github.com/Guyanonymous-x/guyanonymous_drop_and_create/releases/latest, then unzip it anywhere you like.

**2. Start it:**

| System | How |
|---|---|
| Windows | Double-click `start_app.bat` |
| macOS | Double-click `start_app.command`. If macOS says it can't be opened, right-click it, choose **Open**, then **Open** again (needed once, for files downloaded from the internet). |
| Linux | In a terminal, in the folder: `sh start_app.sh` |

Drop and Create opens in your browser at http://127.0.0.1:7869/. Only this computer can reach it. Close the window that opened to stop it.

**What the first start does** (later starts take a few seconds):

1. If Python 3.9 or newer isn't installed, it downloads a private copy of Python 3.14 into `runtime\` (12 MB on Windows, from python.org; 25–70 MB on macOS and Linux, from the python-build-standalone project). It installs nothing on the computer, and needs no administrator rights. Delete the folder to remove it.
2. It downloads **Guyanonymous' Wildcards 2027 v6.0** (the 25 module zips, about 195 MB) from Guy's releases page, https://github.com/Guyanonymous-x/guyanonymous_wildcards_2027/releases, and unzips them into `wildcards\` (about 1.7 GB).
3. It reads every list once to build its index (two or three minutes).

Every download is checked against its known checksum. If the internet drops part way, start it again: it carries on where it stopped.

**Already have the lists?** Unzip the v6.0 module zips (not the ALLMODULES or CORE_Modules bundles) into `wildcards\` yourself, with Guy's `README_Guyanonymous_Wildcards_2027.txt` beside them, and nothing is downloaded.

**Update:** with git, run `git pull` in the folder. Without git, download the ZIP again and copy your `saved_prompts\` folder across. When Drop and Create moves to a new Wildcards release, it says so when it starts: click **Get the new lists**. Your old lists are moved aside, not deleted, so files of your own in there are safe.

## What's where

| Folder | What it holds |
|---|---|
| `wildcards\` | The unzipped Wildcards 2027 release (v6.0), downloaded on first start. This is where the lists are read from. |
| `runtime\` | The private copy of Python, only if one was needed. |
| `wildcards_index\` | Built from `wildcards\` on first start. Settings ▸ *Rebuild the index* after unzipping a new release. |
| `saved_prompts\` | Your saved prompt files (one prompt per line), presets, mixes, characters, banned lines and UberPrompt layouts. |
| `web\` | The app itself (HTML, CSS, JavaScript). |
| `server\cs_core.py` | Reads the lists and saves files; shared with the Forge extension. |
| `tools\build_index.py` | Builds the index. |
| `tools\get_lists.py` | Downloads and unzips the lists. |
| `tools\sync_extension.py` | Copies `web\`, `server\`, `data\` and the builder into the Forge extension folder. |
| `data\taxonomy.json` | Which folders go under which menu. |
| `data\new_lists.json` | Which lists are new since v3.1, for the *new* badges. |
| `docs\TAXONOMY_DRAFT.md` | The design notes. |

## Using it

- **Create:** choose a menu on the left, then a subject. *Quick* mode rolls everything at random, weighted the way the lists are. *Detailed* shows every choice inside; click one to pick from its options (each shown once), 🔓 to keep what was rolled. Click any coloured part of the prompt to jump to its choice.
- **Short / Medium / Long**, **Look only**, **Named** and **Full scene** appear when a subject has those versions.
- **Builders:** a person, a group of 2 to 4, a whole scene (camera, people, poses, setting, light), a place and time, a mascot or costume, or an injury.
- **Add to the prompt:** art style (it wraps your subject when the style is written to), camera, weather and setting, action and pose, clothes, injury.
- **Wildcard form** keeps the parts you left on Random as `__list__` names, for Dynamic Prompts to vary per image.
- **Save…** a prompt as its own file or add it to a list (one prompt per line). **Make variations…** makes many at once, at random or one of each line of a part you choose. **Compare** shows several rolls side by side.
- **My library** holds your mixes, characters, banned lines and presets.
- **UberPrompt:** prompts you send there, or load from `.txt` files, sit in boxes you can drag into order. Boxes are joined with one space. Save the result as its own file or add it to a list, one UberPrompt per line.
- **I'm 19+** (top right, every page): shows adult, nudity, graphic medical and 18+ faith content while it's on. It is always off when the app starts.

Shortcuts: Ctrl+Enter roll again · Ctrl+Shift+C copy · Ctrl+Z / Ctrl+Y undo / redo · / search.

## License

Free for non-commercial use, under the [PolyForm Noncommercial License 1.0.0](LICENSE.md). The prompts and images you create with it are yours, including for commercial use such as selling your images. For any other commercial use of the software, open an issue to ask for permission.

Guyanonymous' Wildcards 2027 is Guy's work and isn't covered by this license; it is downloaded from his own releases page.