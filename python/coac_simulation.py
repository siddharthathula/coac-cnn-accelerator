#!/usr/bin/env python3
import math
import itertools
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# --------------------------------------------------------------------------- #
#                        1. CNN LAYER DEFINITIONS                             #
# --------------------------------------------------------------------------- #

RCED_LAYERS = [
    {"name": "Conv1", "Ox": 32, "Oy": 32, "Fx": 5, "Fy": 5, "C": 1, "K": 16, "G": 1},
    {"name": "Conv2", "Ox": 16, "Oy": 16, "Fx": 5, "Fy": 5, "C": 16, "K": 32, "G": 1},
    {"name": "Conv3", "Ox": 8,  "Oy": 8,  "Fx": 3, "Fy": 3, "C": 32, "K": 64, "G": 1},
]

TINY_YOLO_V2_LAYERS = [
    {"name": "Conv1", "Ox": 416, "Oy": 416, "Fx": 3, "Fy": 3, "C": 3, "K": 16, "G": 1},
    {"name": "Conv2", "Ox": 208, "Oy": 208, "Fx": 3, "Fy": 3, "C": 16, "K": 32, "G": 1},
    {"name": "Conv3", "Ox": 104, "Oy": 104, "Fx": 3, "Fy": 3, "C": 32, "K": 64, "G": 1},
    {"name": "Conv4", "Ox": 52,  "Oy": 52,  "Fx": 3, "Fy": 3, "C": 64, "K": 128, "G": 1},
    {"name": "Conv5", "Ox": 26,  "Oy": 26,  "Fx": 3, "Fy": 3, "C": 128, "K": 256, "G": 1},
    {"name": "Conv6", "Ox": 13,  "Oy": 13,  "Fx": 3, "Fy": 3, "C": 256, "K": 512, "G": 1},
    {"name": "Conv7", "Ox": 13,  "Oy": 13,  "Fx": 3, "Fy": 3, "C": 512, "K": 1024, "G": 1},
]

RESNET18_LAYERS = [
    {"name": "RN_Conv7x7",   "Ox": 112, "Oy": 112, "Fx": 7, "Fy": 7, "C": 3,   "K": 64,  "G": 1},
    {"name": "RN_Conv3x3_1", "Ox": 56,  "Oy": 56,  "Fx": 3, "Fy": 3, "C": 64,  "K": 64,  "G": 1},
    {"name": "RN_Conv3x3_2", "Ox": 28,  "Oy": 28,  "Fx": 3, "Fy": 3, "C": 64,  "K": 128, "G": 1},
    {"name": "RN_Conv3x3_3", "Ox": 14,  "Oy": 14,  "Fx": 3, "Fy": 3, "C": 128, "K": 256, "G": 1},
    {"name": "RN_Conv3x3_4", "Ox": 7,   "Oy": 7,   "Fx": 3, "Fy": 3, "C": 256, "K": 512, "G": 1},
]

VGG19_LAYERS = [
    {"name": "Conv1_1", "Ox": 224, "Oy": 224, "Fx": 3, "Fy": 3, "C": 3,   "K": 64,  "G": 1},
    {"name": "Conv2_1", "Ox": 112, "Oy": 112, "Fx": 3, "Fy": 3, "C": 64,  "K": 128, "G": 1},
    {"name": "Conv3_1", "Ox": 56,  "Oy": 56,  "Fx": 3, "Fy": 3, "C": 128, "K": 256, "G": 1},
    {"name": "Conv4_1", "Ox": 28,  "Oy": 28,  "Fx": 3, "Fy": 3, "C": 256, "K": 512, "G": 1},
    {"name": "Conv5_1", "Ox": 14,  "Oy": 14,  "Fx": 3, "Fy": 3, "C": 512, "K": 512, "G": 1},
]

MOBILENET_LAYERS = [
    {"name": "Conv3x3_S2",  "Ox": 112, "Oy": 112, "Fx": 3, "Fy": 3, "C": 3,   "K": 32,  "G": 1},
    {"name": "DW3x3_1",     "Ox": 112, "Oy": 112, "Fx": 3, "Fy": 3, "C": 32,  "K": 32,  "G": 32},
    {"name": "PW1x1_1",     "Ox": 112, "Oy": 112, "Fx": 1, "Fy": 1, "C": 32,  "K": 16,  "G": 1},
    {"name": "Expand1x1_2", "Ox": 56,  "Oy": 56,  "Fx": 1, "Fy": 1, "C": 16,  "K": 96,  "G": 1},
    {"name": "DW3x3_2",     "Ox": 28,  "Oy": 28,  "Fx": 3, "Fy": 3, "C": 96,  "K": 96,  "G": 96},
    {"name": "Proj1x1_2",   "Ox": 28,  "Oy": 28,  "Fx": 1, "Fy": 1, "C": 96,  "K": 24,  "G": 1},
    {"name": "DW3x3_3",     "Ox": 14,  "Oy": 14,  "Fx": 3, "Fy": 3, "C": 144, "K": 144, "G": 144},
    {"name": "PW1x1_3",     "Ox": 14,  "Oy": 14,  "Fx": 1, "Fy": 1, "C": 144, "K": 32,  "G": 1},
]

XCEPTION_LAYERS = [
    {"name": "Entry1", "Ox": 149, "Oy": 149, "Fx": 3, "Fy": 3, "C": 3, "K": 32, "G": 1},
    {"name": "Mid1_DW", "Ox": 75, "Oy": 75, "Fx": 3, "Fy": 3, "C": 128, "K": 128, "G": 128},
    {"name": "Mid1_PW", "Ox": 75, "Oy": 75, "Fx": 1, "Fy": 1, "C": 128, "K": 128, "G": 1},
    {"name": "Mid2_DW", "Ox": 38, "Oy": 38, "Fx": 3, "Fy": 3, "C": 256, "K": 256, "G": 256},
    {"name": "Mid2_PW", "Ox": 38, "Oy": 38, "Fx": 1, "Fy": 1, "C": 256, "K": 256, "G": 1},
    {"name": "Mid3_DW", "Ox": 19, "Oy": 19, "Fx": 3, "Fy": 3, "C": 728, "K": 728, "G": 728},
    {"name": "Mid3_PW", "Ox": 19, "Oy": 19, "Fx": 1, "Fy": 1, "C": 728, "K": 728, "G": 1},
    {"name": "Exit_DW", "Ox": 10, "Oy": 10, "Fx": 3, "Fy": 3, "C": 1536, "K": 1536, "G": 1536},
    {"name": "Exit_PW", "Ox": 10, "Oy": 10, "Fx": 1, "Fy": 1, "C": 1536, "K": 2048, "G": 1},
]

NETWORKS = {
    "RCED": RCED_LAYERS,
    "Tiny Yolo v2": TINY_YOLO_V2_LAYERS,
    "ResNet18": RESNET18_LAYERS,
    "VGG19": VGG19_LAYERS,
    "MobileNetV2": MOBILENET_LAYERS,
    "Xception": XCEPTION_LAYERS
}

# --------------------------------------------------------------------------- #
#                   2. CANDIDATE SPATIAL UNROLLINGS                           #
# --------------------------------------------------------------------------- #
CANDIDATE_SUS = [
    {"id": "SU0", "Oxu": 9,  "Oyu": 5,  "Fxu": 1, "Fyu": 1, "Cu": 1,  "Ku": 6,  "Gu": 1},
    {"id": "SU1", "Oxu": 1,  "Oyu": 1,  "Fxu": 3, "Fyu": 3, "Cu": 3,  "Ku": 9,  "Gu": 1},
    {"id": "SU2", "Oxu": 13, "Oyu": 1,  "Fxu": 1, "Fyu": 3, "Cu": 1,  "Ku": 5,  "Gu": 1},
    {"id": "SU3", "Oxu": 1,  "Oyu": 1,  "Fxu": 1, "Fyu": 1, "Cu": 11, "Ku": 23, "Gu": 1},
    {"id": "SU4", "Oxu": 6,  "Oyu": 6,  "Fxu": 3, "Fyu": 3, "Cu": 1,  "Ku": 1,  "Gu": 1},
    {"id": "SU5", "Oxu": 3,  "Oyu": 3,  "Fxu": 1, "Fyu": 1, "Cu": 1,  "Ku": 1,  "Gu": 11},
    {"id": "SU6", "Oxu": 15, "Oyu": 15, "Fxu": 1, "Fyu": 1, "Cu": 1,  "Ku": 1,  "Gu": 1},
    {"id": "SU7", "Oxu": 3,  "Oyu": 3,  "Fxu": 1, "Fyu": 1, "Cu": 5,  "Ku": 5,  "Gu": 1},
]

PE_COUNT = 256

def spatial_utilization(layer: dict, su: dict) -> float:
    dims = ["Ox", "Oy", "Fx", "Fy", "C", "K", "G"]
    su_keys = ["Oxu", "Oyu", "Fxu", "Fyu", "Cu", "Ku", "Gu"]
    numerator, denominator = 1, 1
    for dim, su_key in zip(dims, su_keys):
        d, u = layer[dim], su[su_key]
        numerator *= d
        denominator *= u * math.ceil(d / u)
    return min(max(numerator / denominator if denominator > 0 else 0.0, 1e-6), 1.0)

def compute_energy_latency(layer: dict, su: dict):
    sut = spatial_utilization(layer, su)
    ops = layer["Ox"] * layer["Oy"] * layer["Fx"] * layer["Fy"] * layer["C"] * layer["K"] / layer["G"]
    return (1.0 - sut) * ops, ops / (sut * PE_COUNT)

def pareto_front(points):
    pts = np.array(points)
    is_pareto = np.ones(pts.shape[0], dtype=bool)
    for i in range(pts.shape[0]):
        if not is_pareto[i]: continue
        for j in range(pts.shape[0]):
            if i == j or not is_pareto[j]: continue
            if (pts[j, 0] <= pts[i, 0] and pts[j, 1] <= pts[i, 1] and (pts[j, 0] < pts[i, 0] or pts[j, 1] < pts[i, 1])):
                is_pareto[i] = False
                break
    return np.where(is_pareto)[0]

# Setup Subplots to mimic the IEEE paper exactly: 3 rows, 2 columns
fig, axes = plt.subplots(3, 2, figsize=(11, 12))
colors_pareto = {1: "#2980b9", 2: "#e67e22", 3: "#f1c40f"} # Blue cross, Orange D, Yellow o
markers_p     = {1: "P",       2: "d",       3: "o"} 

axes_flat = axes.flatten()

for ax_idx, (net_name, layers) in enumerate(NETWORKS.items()):
    num_layers, num_sus = len(layers), len(CANDIDATE_SUS)
    energy_mat, latency_mat = np.zeros((num_layers, num_sus)), np.zeros((num_layers, num_sus))

    for i, layer in enumerate(layers):
        for j, su in enumerate(CANDIDATE_SUS):
            e, l = compute_energy_latency(layer, su)
            energy_mat[i, j], latency_mat[i, j] = e, l

    def evaluate_su_combo(su_indices):
        total_e, total_l = 0.0, 0.0
        for i in range(num_layers):
            best_e, best_l = min(((energy_mat[i, j], latency_mat[i, j]) for j in su_indices), key=lambda t: t[0]*t[1])
            total_e += best_e
            total_l += best_l
        return total_e, total_l

    results = {1: [], 2: [], 3: []}
    su_indices_all = list(range(num_sus))

    for n in [1, 2, 3]:
        for combo in itertools.combinations(su_indices_all, n):
            te, tl = evaluate_su_combo(combo)
            results[n].append({"latency": tl, "energy": te})
    
    ax = axes_flat[ax_idx]
    
    for n in [1, 2, 3]:
        pts = [(r["latency"], r["energy"]) for r in results[n]]
        p_idx = pareto_front(pts)
        
        # Transparent dots
        ax.scatter([p[0] for p in pts], [p[1] for p in pts], color=colors_pareto[n], alpha=0.15, s=40, marker=markers_p[n])
        
        # Solid Pareto lines
        pareto_l = [pts[i][0] for i in p_idx]
        pareto_e = [pts[i][1] for i in p_idx]
        order = np.argsort(pareto_l)
        ax.plot([pareto_l[k] for k in order], [pareto_e[k] for k in order], linestyle='', marker=markers_p[n], color=colors_pareto[n], label=f"{n} SU{'s' if n>1 else ''}", markersize=7)

    ax.set_title(f"{net_name}", fontsize=12, fontweight="bold")
    ax.set_xlabel("Latency [cc]", fontsize=10)
    ax.set_ylabel("Energy [pJ]", fontsize=10)
    ax.legend(fontsize=9, loc='upper right')
    ax.ticklabel_format(style="scientific", axis="both", scilimits=(0, 0))
    ax.grid(True, linestyle="--", alpha=0.5)

plt.subplots_adjust(hspace=0.4, wspace=0.3)
fig.savefig("coac_pareto_all6.png", dpi=250, bbox_inches='tight')

print("\n[✓] 6-Network IEEE Benchmark Clone Complete!")
print("[✓] Saved coac_pareto_all6.png")
