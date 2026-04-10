## Description
Please include a summary of the change and which issue is fixed.

## Checklist
Before merging this pull request, please ensure the following conditions are met:
- [ ] Python simulation script runs without errors (`python3 python/coac_simulation.py`)
- [ ] Verilog modules compile cleanly with iverilog (`iverilog verilog/pe_array.v`)
- [ ] If a new network was added, it was properly placed into the `NETWORKS` dict.
- [ ] The `README.md` was updated if changes alter the core functionality.
- [ ] Results and images in the `results/` folder have been regenerated.
