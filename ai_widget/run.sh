#!/bin/bash

# Move to the directory of the script
cd "$(dirname "$0")"

# Ensure tkinter is installed
if ! python3 -c "import tkinter" &> /dev/null; then
    echo "Tkinter is not installed. Please run: sudo apt install python3-tk"
    exit 1
fi

# Run the widget in the background
nohup python3 ai_widget.py > /dev/null 2>&1 &

echo "AI Widget started in the background. Look for the floating button!"
