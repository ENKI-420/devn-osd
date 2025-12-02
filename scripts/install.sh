#!/bin/bash
# DEVN-OSD Installation Script

set -e

echo "🧬 Installing DEVN-OSD v0.2..."

# Check if running as root
if [[ $EUID -ne 0 ]]; then
   echo "This script must be run as root (use sudo)"
   exit 1
fi

# Copy binaries
echo "Installing binaries..."
cp build/bin/devn-core /usr/local/bin/devn-osd
cp build/bin/devn-key /usr/local/bin/devn-key
cp build/bin/devn-relay /usr/local/bin/devn-relay
chmod +x /usr/local/bin/devn-*

# Install systemd service (Linux only)
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "Installing systemd service..."
    cp config/devn-osd.service /etc/systemd/system/
    systemctl daemon-reload
    echo "Run 'sudo systemctl enable devn-osd' to start on boot"
fi

# Create config directory
mkdir -p ~/.config/devn-osd
cp config/devn.toml ~/.config/devn-osd/ 2>/dev/null || true

echo "✅ Installation complete!"
echo "Run 'devn-osd start' to launch the overlay"
