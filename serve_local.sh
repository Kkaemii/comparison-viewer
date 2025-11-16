#!/bin/bash
# Local Server for Comparison Viewing
# Serves on port 8899 (configured in cloudflared)

PORT=8899
DIR="$(dirname "$0")"

echo "========================================="
echo "Starting Comparison Viewer Server"
echo "========================================="
echo "Directory: $DIR"
echo "Port: $PORT"
echo ""
echo "Access locally: http://localhost:$PORT"
echo "Access via tunnel: https://minho-comparison.moondo.ai"
echo ""
echo "Press Ctrl+C to stop"
echo "========================================="

cd "$DIR"
python3 -m http.server $PORT
