#!/bin/bash
# Simple script to start a local server for testing the blog
echo "Starting local server at http://localhost:8000"
echo "Press Ctrl+C to stop"
python3 -m http.server 8000
