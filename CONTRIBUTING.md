# Contributing to COAC CNN Accelerator

Thank you for your interest in improving the COAC framework! Whether you are an EDA enthusiast, VLSI researcher, or Python developer, your contributions are welcome.

## How to Contribute

### 1. Fork and Clone
1. Fork the repository via the GitHub interface.
2. Clone your fork locally:
   ```bash
   git clone https://github.com/siddharthathula/coac-cnn-accelerator.git
   cd coac-cnn-accelerator
   ```

### 2. Adding New Networks
To benchmark a new CNN topology, edit the `python/coac_simulation.py` file:
1. Define a list of dictionaries capturing the 7 dimensions (`Ox, Oy, Fx, Fy, C, K, G`) for the network's layers.
2. Add your new list to the master `NETWORKS` dictionary.
3. Ensure the names are descriptive (e.g., `EfficientNet_B0`).

### 3. Adding New Spatial Unrolling (SU) Candidates
To test novel hardware mapping limits:
1. Find the `CANDIDATE_SUS` list in `python/coac_simulation.py`.
2. Append a new dictionary defining the physical tile limits (`Oxu, Oyu, Fxu, Fyu, Cu, Ku, Gu`).
3. Note: The product of these values should not exceed the `PE_COUNT` budget (default: 256).

### 4. Code Style & Testing
- **Python:** Use `black` and `flake8`. All code blocks should remain procedural or cleanly encapsulated.
- **Verilog:** Follow standard RTL linting rules. Ensure synchronous active-low resets (`rst_n`).
- **Tests:** Before submitting a PR, run the simulation scripts to verify no regressions in the Pareto generation or Verilog simulation:
  ```bash
  python3 python/coac_simulation.py
  iverilog -o sim verilog/tb_pe_array.v verilog/pe_array.v
  ```

### 5. Issue & PR Templates
Please utilize the provided templates in the `.github/` folder.
- **Bugs:** Provide OS, Vivado version, and reproducible steps via `bug_report.md`.
- **Features:** Explain the architectural rationale for new networks or SUs via `feature_request.md`.
- **Pull Requests:** Ensure you check off all boxes in the `PULL_REQUEST_TEMPLATE.md`.
