#!/bin/bash
echo "=== COAC Project Setup ==="

echo "Updating system repositories..."
sudo apt update

echo "Installing required system packages (Python, Icarus Verilog, GTKWave)..."
sudo apt install -y python3-pip python3-venv iverilog gtkwave

echo "Installing Python dependencies..."
pip3 install -r requirements.txt

echo "Initializing results directory..."
mkdir -p results

echo "=== Setup Complete ==="
echo "Run: python3 python/coac_simulation.py"
