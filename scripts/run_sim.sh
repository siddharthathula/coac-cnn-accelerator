#!/bin/bash
# Wrapper script for Icarus Verilog simulation
mkdir -p sim_build
echo "Compiling Verilog..."
iverilog -o sim_build/coac_sim verilog/pe_array.v verilog/tb_pe_array.v
if [ $? -eq 0 ]; then
    echo "Running Simulation..."
    vvp sim_build/coac_sim
else
    echo "Compilation Failed!"
fi
