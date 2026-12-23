#!/bin/bash
cd "$(dirname "$0")/agent"
# --format ustar, --no-xattrs, --no-mac-metadata: write a plain portable tar.
# Without them, macOS bsdtar adds extended-attribute headers
# (com.apple.provenance) that non-macOS readers can reject.
COPYFILE_DISABLE=1 tar --format ustar --no-xattrs --no-mac-metadata \
    --exclude='__pycache__' -czvf ../submission.tar.gz *
