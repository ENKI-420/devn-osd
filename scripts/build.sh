#!/bin/bash
# DEVN-OSD Build Script

set -e

echo "🧬 Building DEVN-OSD v0.2..."

# Build all workspace members
echo "Building devn-core..."
cargo build --release -p devn-core

echo "Building devn-key..."
cargo build --release -p devn-key

echo "Building devn-relay..."
cargo build --release -p devn-relay

# Copy binaries
mkdir -p build/bin
cp target/release/devn-core build/bin/
cp target/release/devn-key build/bin/
cp target/release/devn-relay build/bin/

echo "✅ Build complete! Binaries in build/bin/"
