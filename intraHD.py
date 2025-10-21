from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


# ---- Function: Read bitstring files ----
def read_puf_file(filepath: str | Path) -> np.ndarray:
    s = Path(filepath).read_text()
    cleaned = ''.join(c for c in s if c in ('0', '1'))
    if not cleaned:
        raise ValueError(f"{filepath} contains no 0/1 data.")
    arr = np.frombuffer(cleaned.encode('ascii'), dtype='S1').astype(np.uint8) - ord('0')
    return arr  # uint8: 0/1


# ---- Load all CHIP_1 bitstrings (e.g., TV_0 ... TV_12) ----
folder = Path("./data/NISTLabb")  # local path
files = sorted(folder.glob("CHIP_1_Bitstrings_TV_*.txt"))
if not files:
    raise FileNotFoundError("No CHIP_1_Bitstrings_TV_*.txt files found.")

bit_arrays = [read_puf_file(f) for f in files]
names = [f.stem for f in files]  # e.g., CHIP_1_Bitstrings_TV_0

# ---- Ensure equal bitstring length ----
# If files have slightly different lengths, trim them to the shortest one
min_len = min(len(a) for a in bit_arrays)
bit_arrays = [a[:min_len] for a in bit_arrays]

# ---- Compute pairwise Hamming distances ----
# Each element hd[i, j] = fraction of bits that differ between TV_i and TV_j
n = len(bit_arrays)
hd = np.zeros((n, n), dtype=float)
for i in range(n):
    for j in range(i + 1, n):
        hd_ij = np.mean(bit_arrays[i] != bit_arrays[j])
        hd[i, j] = hd[j, i] = hd_ij

# ---- Compute average intra-chip Hamming distance ----
tri = hd[np.triu_indices(n, k=1)]
avg_hd = float(tri.mean()) if tri.size else 0.0
print(f"Average intra-chip HD = {avg_hd:.6f}")

# ---- Plot: Histogram of off-diagonal HD values ----
plt.figure(figsize=(7, 4.5))
vals = tri if tri.size else np.array([0.0])
plt.hist(vals, bins=min(30, max(5, len(vals) // 2)))
plt.xlabel("Hamming Distance (fraction)")
plt.ylabel("Count of TV pairs")
plt.title("Distribution of Intra-Chip HDs (off-diagonal pairs)")
plt.tight_layout()
plt.savefig('./images/CHIP_1_IntraHD.png')
plt.show()