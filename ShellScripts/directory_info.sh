#!/bin/bash

echo "===== DIRECTORY INFORMATION ====="
echo "Current Location:"
pwd

echo "Files and Folders:"
ls -lah

echo "Total Files:"
find . -maxdepth 1 -type f | wc -l
