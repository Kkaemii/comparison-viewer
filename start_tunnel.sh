#!/bin/bash
# Start Cloudflared Tunnel for Comparison Viewer

CONFIG_FILE="/home/minho/.cloudflared/config-comparison.yml"

echo "========================================="
echo "Starting Cloudflared Tunnel"
echo "========================================="
echo "Config: $CONFIG_FILE"
echo "Tunnel: minho-comparison.moondo.ai"
echo "Local: http://localhost:8899"
echo ""

if [ ! -f "$CONFIG_FILE" ]; then
    echo "❌ Error: Config file not found at $CONFIG_FILE"
    exit 1
fi

echo "Starting tunnel..."
cloudflared tunnel --config "$CONFIG_FILE" run &

TUNNEL_PID=$!
echo "✅ Tunnel started (PID: $TUNNEL_PID)"
echo ""
echo "Access at: https://minho-comparison.moondo.ai"
echo ""
echo "To stop: kill $TUNNEL_PID"
