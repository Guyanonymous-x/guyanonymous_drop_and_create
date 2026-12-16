#!/bin/sh
# CreateSomething for Linux and macOS:  sh start_app.sh   (on a Mac you can double-click start_app.command)
# First start only: if Python 3.9+ isn't installed, a private copy of Python is downloaded into
# runtime/ (nothing is installed on the computer), and Guy's lists are downloaded into wildcards/.
# Press Ctrl+C or close the window to stop it.
cd "$(dirname "$0")" || exit 1
PYV=3.14.11
TAG=20261215

works() { "$1" -c 'import sys; sys.exit(sys.version_info < (3, 9))' >/dev/null 2>&1; }

PY=
if [ -x runtime/python/bin/python3 ]; then
  PY=runtime/python/bin/python3
else
  for c in python3 python; do
    p=$(command -v "$c" 2>/dev/null) || continue
    # On a Mac without the developer tools, /usr/bin/python3 only offers to install them: skip it.
    if [ "$(uname -s)" = Darwin ] && [ "$p" = /usr/bin/python3 ] && ! xcode-select -p >/dev/null 2>&1; then
      continue
    fi
    if works "$p"; then PY=$p; break; fi
  done
fi

if [ -z "$PY" ]; then
  case "$(uname -s)-$(uname -m)" in
    Darwin-arm64)  T=aarch64-apple-darwin;      S=1484d8e95022ead98930a7adb668a33f318c23e99ac148b416d8b9c31f37fcd9 ;;
    Darwin-x86_64) T=x86_64-apple-darwin;       S=addf05290dabf0e21a07d7e623529e5beda6df65d1e7b8d3118a04e5862be4c4 ;;
    Linux-x86_64)  T=x86_64-unknown-linux-gnu;  S=a4077fcbc4043af06bde0e6739bacc660dcbacb52d39d0f69287031f6113d018 ;;
    Linux-aarch64|Linux-arm64) T=aarch64-unknown-linux-gnu; S=5426f31ae33f3ace9fed4fea4a381ba8d2592792778933de9e44ca20e2a1805c ;;
    *) echo "Please install Python 3.9 or newer (https://www.python.org/downloads/) and start again."; exit 1 ;;
  esac
  F="cpython-$PYV+$TAG-$T-install_only.tar.gz"
  URL="https://github.com/astral-sh/python-build-standalone/releases/download/$TAG/cpython-$PYV%2B$TAG-$T-install_only.tar.gz"
  echo "Python was not found. Downloading a private copy of Python $PYV (about 25-70 MB)..."
  mkdir -p runtime || exit 1
  if command -v curl >/dev/null 2>&1; then
    curl -fL --retry 3 -o "runtime/$F" "$URL" || exit 1
  elif command -v wget >/dev/null 2>&1; then
    wget -O "runtime/$F" "$URL" || exit 1
  else
    echo "Neither curl nor wget was found. Please install Python 3.9 or newer and start again."; exit 1
  fi
  if command -v sha256sum >/dev/null 2>&1; then GOT=$(sha256sum "runtime/$F" | cut -d' ' -f1)
  else GOT=$(shasum -a 256 "runtime/$F" | cut -d' ' -f1); fi
  if [ "$GOT" != "$S" ]; then
    rm -f "runtime/$F"; echo "The Python download did not match its checksum. Try again later."; exit 1
  fi
  tar -xzf "runtime/$F" -C runtime || exit 1
  rm -f "runtime/$F"
  PY=runtime/python/bin/python3
fi

exec "$PY" serve.py "$@"
