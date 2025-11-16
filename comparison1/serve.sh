#!/bin/bash
cd /home/minho/comfy/ComfyUI/output/ltx/a100_comparison
echo "Starting HTTP server at http://localhost:8899"
echo "Open: http://localhost:8899/comparison.html"
python3 -m http.server 8899
