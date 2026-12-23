#!/bin/bash
cd "$(dirname "$0")/agent"
COPYFILE_DISABLE=1 tar --exclude='__pycache__' -czvf ../submission.tar.gz *
