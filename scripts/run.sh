#!/bin/bash
# DEVN-OSD Launch Script (Android/Linux/macOS)

echo "🧬 Launching DEVN-OSD v0.2..."

# Start relay in background
echo "Starting Agent Relay..."
devn-relay &
RELAY_PID=$!

# Start core overlay
echo "Starting Core Overlay..."
devn-osd

# Cleanup on exit
trap "kill $RELAY_PID 2>/dev/null" EXIT
