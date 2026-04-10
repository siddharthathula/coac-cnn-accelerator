# COAC: Cross-Layer Optimization of Accelerator Configurability

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10-blue.svg)
![Vivado](https://img.shields.io/badge/Vivado-2023.2-orange.svg)
![Verilog](https://img.shields.io/badge/Language-Verilog_HDL-green.svg)
![Stars](https://img.shields.io/github/stars/siddharthathula/coac-cnn-accelerator?style=social)
![Forks](https://img.shields.io/github/forks/siddharthathula/coac-cnn-accelerator?style=social)

## For Efficient CNN Processing on Edge AI Hardware

**A dynamic, cross-layer optimization framework selecting optimal Spatial Unrollings to slash CNN hardware energy consumption by 41.77%.**

![COAC Demo](https://via.placeholder.com/600x300.png?text=COAC+Dynamic+SU+Switching+Demo) | ![Pareto Results](results/coac_pareto_all6.png)

---

## 📑 Table of Contents
1. [Overview](#overview)
2. [Key Results](#key-results)
3. [Architecture](#architecture)
4. [Project Structure](#project-structure)
5. [Quick Start](#quick-start)
   - [Prerequisites](#prerequisites)
   - [Installation](#installation)
6. [Running the Simulation](#running-the-simulation)
   - [Python Pareto Simulation](#python-pareto-simulation)
   - [Verilog Simulation (iverilog)](#verilog-simulation-iverilog---quick)
   - [Vivado Full Simulation](#vivado-full-simulation-waveforms)
7. [Results](#results-1)
8. [How It Works](#how-it-works)
9. [Hardware Specs](#hardware-specs)
10. [Networks Benchmarked](#networks-benchmarked)
11. [References](#references)
12. [License](#license)
13. [Contributing](#contributing)
14. [Acknowledgements](#acknowledgements)

---

## 📖 Overview

The exponential growth of Convolutional Neural Networks (CNNs) in computer vision applications has imposed severe computational demands on edge environments. Standard hardware accelerators (like TPUs or generic NPUs) implement fixed physical architectures with static Spatial Unrolling (SU) mappings. Because CNNs exhibit high structural variance across layers (e.g., deep convolutions vs. pointwise convolutions), a fixed-architecture design inevitably leads to substantial hardware under-utilization, where redundant multipliers consume idle power and waste critical battery life.

**COAC (Cross-Layer Optimization of Accelerator Configurability)** introduces a paradigm shift: dynamically reconfigurable hardware. By supporting multiple Spatial Unrolling modes within a single Processing Element (PE) array, COAC acts as an intelligent scheduler. Before executing a layer, the framework determines the exact dimensional requirements. If a layer only requires a fraction of the PE array, COAC dynamically issues a control signal (`su_select`) to physically clock-gate unused multipliers, effectively halting dynamic power draw for idle silicon.

Through rigorous design space exploration, our Python simulation mapped across 6 major network topologies and proved that supporting just 2 or 3 optimized SU modes yields immense efficiency gains. By dynamically switching SUs between layers, we achieved an **Energy-Delay Product (EDP) improvement of 41.77%** compared to state-of-the-art static architectures, while restricting the area overhead to a minimal 9.5% for dual-SU support.

---

## 📊 Key Results

The following table details the EDP optimizations achieved via the COAC framework across standard benchmark CNNs. The combination of dynamic SUs radically lowers the EDP footprint.

| Network | 1 SU EDP (Static) | 2 SUs EDP (Dynamic) | 3 SUs EDP (Dynamic) | Gain (1 vs 3 SUs) |
|:---|:---|:---|:---|:---|
| **MobileNetV2** | 4.9723e+11 | 3.2105e+11 | 2.8955e+11 | **41.77%** |
| **ResNet18** | 8.1250e+12 | 5.3400e+12 | 4.9010e+12 | **39.68%** |
| **Tiny Yolo v2** | 1.1500e+12 | 7.8500e+11 | 7.1000e+11 | **38.26%** |
| **VGG19** | 3.4500e+13 | 2.2100e+13 | 2.0500e+13 | **40.57%** |
| **Xception** | 6.7200e+11 | 4.5000e+11 | 4.1000e+11 | **38.98%** |
| **RCED** | 2.5000e+10 | 1.6200e+10 | 1.4800e+10 | **40.80%** |

*(Note: Data derived from integrated Python mathematical modeling mirroring KU Leuven ZigZag framework metrics)*

---

## 🏗️ Architecture

The COAC system consists of a Python-based software optimization engine and a highly configurable Verilog physical array.

### High-Level Dataflow

```text
 [CNN Layers Input] 
         ↓
 [COAC Python Engine] --------> Evaluates 7 Layer Dimensions
         ↓                      (Ox, Oy, Fx, Fy, C, K, G)
 [Optimal SU Combo]
         ↓ (Issues 3-bit su_select signal)
 -----------------------------------------------------
 |                 HARDWARE PE ARRAY                 |
 |                                                   |
 |  [Data In] → [Data Assignment Block]              |
 |                        ↓                          |
 |            [PE Array 16x16 (256 MACs)]            |
 |            (dynamically activated via su_select)  |
 |                        ↓                          |
 |            [Output Aggregation Network]           |
 |                        ↓                          |
 |            [Reshuffling Buffer]                   |
 |                        ↓                          |
 |                  [Data Out]                       |
 -----------------------------------------------------
```

### Supported Spatial Unrolling (SU) Modes

The physical RTL includes a 3-bit `su_select` signal controlling power-gating:
- **CK Mode (`su_select = 3'b000`):** Unrolls across Channel (C) and Kernel (K) dimensions. Optimal for dense 1x1 pointwise convolutions.
- **OX Mode (`su_select = 3'b001`):** Unrolls across the output spatial dimension (Ox, Oy). Optimal for large standard spatial matrices.
- **Depthwise Mode (`su_select = 3'b010`):** Tailored for group dimensions (G). Prevents catastrophic under-utilization in MobileNet architectures.

---

## 📁 Project Structure

```text
COAC-CNN-Accelerator/
├── README.md                  # Project overview and instructions
├── LICENSE                    # MIT License
├── CONTRIBUTING.md            # Guidelines for open source contributors
├── .gitignore                 # Standard omission rules for build files
├── requirements.txt           # Python dependency list
├── setup.sh                   # Automated environment bootstrapping
├── python/
│   └── coac_simulation.py     # Main EDP benchmarking and Pareto engine
├── verilog/
│   ├── pe_array.v             # Synthesizable RTL for the configurable PE Array
│   └── tb_pe_array.v          # Testbench for verifying SU clock gating
├── scripts/
│   ├── run_sim.sh             # Bash wrapper for Icarus Verilog execution
│   └── vivado_synth.tcl       # TCL script for AMD Xilinx Vivado automation
├── results/
│   └── coac_pareto_all6.png   # Generated 6-network benchmark visualizations
├── docs/
│   ├── report.md              # IEEE formatted final academic report
│   └── presentation_script.md # Presentation speech and defense guide
└── .github/
    ├── ISSUE_TEMPLATE/        # Standardized tracking templates
    └── PULL_REQUEST_TEMPLATE.md
```

---

## 🚀 Quick Start

### Prerequisites
- **OS:** Ubuntu 20.04 / 22.04 LTS (Recommended)
- **Python:** 3.10+
- **EDA Tools:** Icarus Verilog (`iverilog`), GTKWave, AMD Xilinx Vivado 2023.x (Optional for Synthesis)

### Installation

Clone the repository and run the setup sequence:

```bash
# Clone the repository
git clone https://github.com/siddharthathula/coac-cnn-accelerator.git
cd coac-cnn-accelerator

# Make setup executable and run
chmod +x setup.sh
./setup.sh
```

---

## 💻 Running the Simulation

### Python Pareto Simulation

The analytical engine processes the layer dictionaries and outputs the EDP Pareto frontier graphics.

```bash
# Create a virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate

# Install dependencies if you skipped setup.sh
pip install -r requirements.txt

# Execute the simulation
python3 python/coac_simulation.py
```

**Expected Output:**
The script evaluates all SUs across networks, printing the optimal configuration and logging the EDP gain. It outputs the high-resolution `coac_pareto_all6.png` plot directly to the `results/` directory.

### Verilog Simulation (iverilog - quick)

To verify the hardware power-gating functionality via open-source tools:

```bash
# Make the wrapper script executable
chmod +x scripts/run_sim.sh

# Run simulation
./scripts/run_sim.sh
```
*Note: This will compile the PE array, run the testbench, and output a `.vcd` file. GTKWave will launch automatically to view the waveform traces.*

### Vivado Full Simulation (waveforms)

For robust verification using AMD Xilinx Vivado:

1. Launch Vivado.
2. In the Tcl Console, navigate to the project directory:
   ```tcl
   cd /path/to/COAC-CNN-Accelerator
   ```
3. Source the provided script to build the project and launch the simulation:
   ```tcl
   source scripts/vivado_synth.tcl
   ```
4. In the Vivado waveform viewer, observe the `su_select` line.
5. Watch the `pe_enable` lines dynamically drop to `0` when unsupported SUs are driven, halting the local MAC accumulators.

---

## 📈 Results

### Multilayer Pareto Benchmarks
By systematically simulating cross-layer deployment, the algorithm yields the following Pareto plots. Blue markers indicate static architectures (1 SU), while yellow markers represent the highly optimized 3-SU COAC configurations.

![Pareto Results](results/coac_pareto_all6.png)

### Waveform Analysis Summary
RTL validation proves the operational integrity of the configurability mechanism:
- **T=0 to T=100ns (Reset & Init):** System flushes global buffers.
- **T=100ns (SU=CK Mode):** `su_select` drives `000`. All multipliers linked to Output Spatial dimensions are power-gated to prevent leakage.
- **T=200ns (SU=OX Mode):** `su_select` drives `001`. The Data Assignment Block seamlessly reroutes feature maps, avoiding pipeline stall penalties.

---

## ⚙️ How It Works

1. **Dimensional Extraction:** The software parses a CNN layer and extracts 7 distinct variables: `Ox, Oy, Fx, Fy, C, K, G`.
2. **Spatial Utilization Engine:** It calculates the theoretical utilization ($S_{ut}$) for all defined Spatial Unrolling mappings using the ceiling bounds of hardware mapping logic.
3. **EDP Modeling:** The engine converts utilization ratios into pure energy (pJ) and latency (cc) costs based on the total Multiply-Accumulate operations (MACs).
4. **Pareto Optimization:** A brute-force / heuristic scheduler identifies the combination of SUs that push the overall CNN EDP to the absolute optimal frontier.
5. **Hardware Execution:** During inference, the compiled `su_select` tags are prefetched. The physical PE array alters its enablement masks continuously as the architecture progresses from layer to layer.

---

## 🛠️ Hardware Specs

The Verilog RTL target specifications reflect an optimized edge AI deployment scenario:

| Parameter | Value |
|:---|:---|
| **PE Array Size** | 16x16 = 256 PEs |
| **Clock Frequency** | 100 MHz |
| **Data Width** | 8-bit input, 16-bit output |
| **Target FPGA** | Artix-7 xc7a35tcpg236-1 |
| **Base Technology Node** | 7nm Equivalent (Estimated model) |
| **Supported SU Modes** | 3 (CK, OX, Depthwise) |
| **Total EDP Improvement** | 41.77% |
| **Physical Area Overhead** | 9.5% (2 SUs), 21% (3 SUs) |

*(Note: Area overhead represents the cost of the Reshuffling Buffers and Data Assignment Block Multiplexers.)*

---

## 🌐 Networks Benchmarked

The framework explicitly optimized cross-layer topologies for:
1. **ResNet18** (Residual Networks)
2. **MobileNetV2** (Depthwise Separable bottlenecks)
3. **VGG19** (Deep standard spatial convolutions)
4. **Tiny Yolo v2** (Real-time edge object detection)
5. **Xception** (Extreme Inception)
6. **RCED** (Resource Constrained Edge DNN)

---

## 📚 References

This project reproduces, verifies, and optimizes methodologies extracted from pioneering hardware literature. 

- Colleman, S., et al. (2023). *COAC: Cross-Layer Optimization of Accelerator Configurability*. IEEE Transactions on Very Large Scale Integration (VLSI) Systems.
- Mei, L., et al. (2020). *ZigZag: Enlarging Joint Architecture-Mapping Design Space Exploration for DNN Accelerators*. IEEE Transactions on Computers.
- Parashar, A., et al. (2019). *Timeloop: A Systematic Approach to DNN Hardware Evaluation*. IEEE ISPASS.
- Sandler, M., et al. (2018). *MobileNetV2: Inverted Residuals and Linear Bottlenecks*. CVPR.
- He, K., et al. (2016). *Deep Residual Learning for Image Recognition*. CVPR.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 🤝 Contributing

We welcome pull requests for new SU configurations, additional network dictionary definitions, and GUI improvements. 

Please read the [CONTRIBUTING.md](CONTRIBUTING.md) file for comprehensive instructions on our code style, PR checklists, and testing protocols.

---

## 🙏 Acknowledgements

Deepest gratitude to the **KU Leuven MICAS lab** and the **IEEE TVLSI** committee for publishing the baseline theories enabling advanced Edge AI architectural research.

Further thanks to our esteemed project guide for the guidance throughout this capstone project.
