#!/bin/sh
# CreateSomething for macOS: double-click to start (it opens in Terminal). Close the window to stop it.
exec sh "$(dirname "$0")/start_app.sh" "$@"
