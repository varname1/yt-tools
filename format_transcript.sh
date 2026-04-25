#!/bin/bash

# Check if a filename was provided
if [ $# -eq 0 ]; then
    echo "Usage: $0 <filename>"
    exit 1
fi

INPUT_FILE="$1"

# Check if the file exists
if [ ! -f "$INPUT_FILE" ]; then
    echo "Error: File '$INPUT_FILE' not found."
    exit 1
fi

# Add a line break after every period followed by optional whitespace
# This uses sed to replace ". " or "." with ".\n"
# -i for in-place editing
sed -i 's/\. */.\n/g' "$INPUT_FILE"

echo "Successfully formatted '$INPUT_FILE'."
