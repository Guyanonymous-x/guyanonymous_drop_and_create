"""Copy the shared parts of Drop and Create into the Forge extension folder.

    python tools/sync_extension.py [extension folder]

Copies web/, server/, data/, tools/build_index.py, tools/get_lists.py, docs/USER_GUIDE.md and docs/WHATS_NEW_V6.md. Nothing else in the extension is touched
(its wildcards, index, saved prompts, scripts/ and javascript/ stay as they are).
"""
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# The extension folder sits beside the app folder: <app folder>_sd_webui_forge_neo_extension
# (Guyanonymous_DropAndCreate_sd_webui_forge_neo_extension; before 2026-12-16 Guyanonyous_CreateSomething_...).
_CANDIDATES = [APP + "_sd_webui_forge_neo_extension",
               os.path.join(os.path.dirname(APP), "Guyanonymous_DropAndCreate_sd_webui_forge_neo_extension")]
DEFAULT_EXT = next((c for c in _CANDIDATES if os.path.isdir(c)), _CANDIDATES[0])
SKIP = shutil.ignore_patterns("__pycache__", "*.pyc")


def main():
    ext = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_EXT
    if not os.path.isdir(os.path.join(ext, "scripts")):
        sys.exit(f"Not an extension folder (no scripts/): {ext}")
    for d in ("web", "server", "data"):
        dst = os.path.join(ext, d)
        if os.path.isdir(dst):
            shutil.rmtree(dst)
        shutil.copytree(os.path.join(APP, d), dst, ignore=SKIP)
        print("copied", d + "/")
    os.makedirs(os.path.join(ext, "tools"), exist_ok=True)
    for f in ("build_index.py", "get_lists.py"):
        shutil.copy2(os.path.join(APP, "tools", f), os.path.join(ext, "tools", f))
        print("copied tools/" + f)
    os.makedirs(os.path.join(ext, "docs"), exist_ok=True)
    for f in ("USER_GUIDE.md", "WHATS_NEW_V6.md"):
        shutil.copy2(os.path.join(APP, "docs", f), os.path.join(ext, "docs", f))
        print("copied docs/" + f)


if __name__ == "__main__":
    main()
