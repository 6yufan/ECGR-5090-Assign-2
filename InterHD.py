from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

def compute_inter_chip_hd(tv_index: int = 0,
                          data_dir: str = "./data/NISTLabb",
                          save_dir: str = "./images"):
    """
    Compute and plot inter-chip Hamming distance among all CHIP_*_Bitstrings_TV_<tv_index>.txt files.

    Parameters
    ----------
    tv_index : int
        TV index number (e.g., 0 for TV_0)
    data_dir : str
        Folder containing the CHIP bitstring text files
    save_dir : str
        Folder to save the output histogram image

    Output
    ------
    Prints the average inter-chip HD and saves histogram plot to <save_dir>/TV_<tv_index>_InterHD.png
    """
    folder = Path(data_dir)
    files = sorted(folder.glob(f"CHIP_*_Bitstrings_TV_{tv_index}.txt"))
    if not files:
        raise FileNotFoundError(f"No CHIP_*_Bitstrings_TV_{tv_index}.txt files found in {data_dir}")

    # ---- Function: Read bitstring files ----
    def read_puf_file(filepath: str | Path) -> np.ndarray:
        s = Path(filepath).read_text()
        cleaned = ''.join(c for c in s if c in ('0', '1'))
        if not cleaned:
            raise ValueError(f"{filepath} contains no 0/1 data.")
        arr = np.frombuffer(cleaned.encode('ascii'), dtype='S1').astype(np.uint8) - ord('0')
        return arr  # uint8: 0/1

    # ---- Load bitstrings ----
    bit_arrays = [read_puf_file(f) for f in files]
    names = [f.stem for f in files]

    # ---- Ensure equal bitstring length ----
    min_len = min(len(a) for a in bit_arrays)
    bit_arrays = [a[:min_len] for a in bit_arrays]

    # ---- Compute pairwise Hamming distances ----
    n = len(bit_arrays)
    hd = np.zeros((n, n), dtype=float)
    for i in range(n):
        for j in range(i + 1, n):
            hd_ij = np.mean(bit_arrays[i] != bit_arrays[j])
            hd[i, j] = hd[j, i] = hd_ij

    # ---- Compute average inter-chip Hamming distance ----
    tri = hd[np.triu_indices(n, k=1)]
    avg_hd = float(tri.mean()) if tri.size else 0.0
    print(f"Average inter-chip HD (TV_{tv_index}) = {avg_hd:.6f}")

    # ---- Plot: Histogram of off-diagonal HD values ----
    Path(save_dir).mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(7, 4.5))
    vals = tri if tri.size else np.array([0.0])
    plt.hist(vals, bins=min(30, max(5, len(vals)//2)))
    plt.xlabel("Hamming Distance (fraction)")
    plt.ylabel("Count of CHIP pairs")
    plt.title(f"Distribution of Inter-Chip HDs (TV_{tv_index})")
    plt.tight_layout()
    plt.savefig(f"{save_dir}/TV_{tv_index}_InterHD.png")
    plt.show()

    return avg_hd


for tv_index in range(0, 13):
    compute_inter_chip_hd(tv_index)
