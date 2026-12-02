#!/bin/sh
set -eu

# Render mounts persistent disks at runtime; make the mount writable before
# dropping privileges to the unprivileged application account.
mkdir -p /data
chown appuser:appuser /data
exec gosu appuser python server.py

