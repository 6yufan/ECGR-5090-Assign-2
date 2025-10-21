# ECGR(5090) Assignment 2 Report

## Student Information
**Name:** Yufan Liu  
**Student ID:** 801442680  

---

## Part 1: NIST STS Sample Number Series Analysis

### **1.1 Objective**
To verify the performance of the NIST Statistical Test Suite (STS) using its official Sample Number Series data, which serves as a baseline for an ideal random sequence.

### **1.2 Methodology**
- #### Ran all 15 tests provided in the NIST STS.
- #### Input: the sample number series included with the STS package.
- #### Each test used 500 binary sequences (≈ 10⁶ bits each).
- #### Significance level α = 0.01; a pass rate above 488 out of 500 is considered acceptable.

### **1.3 Results and Discussion**
- #### All tests achieved p-values > 0.01 and pass rates ≥ 488/500.
- #### The frequency, runs, block-frequency, rank, FFT, and serial tests confirmed that the sample data exhibit uniform bit distribution, no detectable periodicity, and high entropy.
  
### **1.3 Conclusion**
- #### The NIST sample number series demonstrates perfect statistical randomness and unpredictability, providing a valid reference for evaluating other data sources.


## Part 2: Randomness Analysis of PUF Responses (SHDBitstrings.txt)

### **2.1 Objective**
To evaluate the randomness and unpredictability of PUF (Physical Unclonable Function) responses by running the NIST STS on the file `SHDBitstrings.txt`.

### **2.2 Experimental Setup**
- #### Input file: `data/SHDBitstrings.txt`
- #### 500 bitstreams
- #### Significance level α = 0.01
- #### Minimum pass threshold = 488/500 sequences
- #### Tool: NIST STS v2.1.2


### **2.3 Summary of Results**
| Statistical Test          | P-Value         | Passed / Total | Result         |
|---------------------------|-----------------|----------------|----------------|
| Frequency                 | 0.0786          | 495/500        | ✅ Pass         |
| Block Frequency           | 0.1013          | 493/500        | ✅ Pass         |
| Cumulative Sums (2 tests) | 0.0034 / 0.0325 | 492–495/500    | ⚠ Borderline   |
| Runs                      | 0.4597          | 497/500        | ✅ Pass         |
| Longest Run of Ones       | 0.1719          | 497/500        | ✅ Pass         |
| Rank                      | 0.0000          | 490/500        | ❌ Fail         |
| FFT                       | 0.0000          | 493/500        | ❌ Fail         |
| Non-Overlapping Template  | < 0.01 (many)   | ≈ 485–495/500  | ⚠ Partial Fail |
| Overlapping Template      | 0.0000          | 492/500        | ❌ Fail         |
| Universal                 | 0.0000          | 500/500        | ❌ Fail         |
| Approximate Entropy       | 0.0000          | 17/500         | ❌ Severe Fail  |
| Serial (2 variants)       | 0.6288 / 0.4299 | 495/500        | ✅ Pass         |
| Linear Complexity         | 0.0000          | 487/500        | ⚠ Marginal     |

### **2.4 Interpretation**

#### Test Passed:
- #### Frequency, Block Frequency, Runs, and Serial indicate that overall the number of 0s and 1s is balanced and the sequences are generally uniform.
    #### → The PUF output shows baseline randomness.

#### Borderline or Partial Failures:
- #### Cumulative Sums, Linear Complexity, and several Template tests suggest minor structural regularities or dependencies between bits.
    #### → These deviations might come from device-level correlations or measurement noise.

#### Major Failures:
- #### Rank, FFT, Approximate Entropy, and Universal tests all failed.
    #### → Evidence of strong linear dependencies, periodic patterns, and low entropy.
    #### → The sequence is partially predictable and may include repeated structures produced by the PUF circuit.

### **2.5 Overall Assessment**
| Criterion                 | Evaluation                                                  |
|---------------------------|-------------------------------------------------------------|
| Randomness                | Moderate – basic balance of bits but noticeable patterns    |
| Unpredictability          | Weak – FFT and Entropy failures show partial predictability |
| Entropy Level             | Lower than ideal random sources                             |
| Cryptographic Suitability | Limited – needs post-processing or whitening                |


### **2.6 Conclusion**
The NIST STS analysis of `SHDBitstrings.txt` reveals that the PUF responses possess basic statistical balance but fail several higher-order randomness tests. While the outputs show some random behavior, low entropy and detectable structure indicate that the PUF is not a fully unpredictable source. Further entropy enhancement or post-processing is required for cryptographic-grade applications.


## Part 3: Intra-chip randomness comparison using CHIP 1 TV0–TV12

### **3.1 Table of Intra-chip Hamming Distances (Chip 1,3,5,7)**
| Chip   | Intra-chip HD | 
|--------|---------------|
| CHIP 1 | 0.001939      | 
| CHIP 3 | 0.000039      | 
| CHIP 5 | 0.000002      | 
| CHIP 7 | 0.000000      | 

### **3.2 Intra-chip Hamming Distances Result Graphs (Chip 1,3,5,7)**
- **Fig-3.2.1 Intra-chip HD of Chip 1:**
 ![Fig-3.2.1 Intra-chip HD of Chip 1](./images/CHIP_1_intraHD.png)
- **Fig-3.2.2 Intra-chip HD of Chip 3:**
 ![Fig-3.2.2 Intra-chip HD of Chip 3](./images/CHIP_3_intraHD.png)
- **Fig-3.2.3 Intra-chip HD of Chip 5:**
 ![Fig-3.2.3 Intra-chip HD of Chip 5](./images/CHIP_5_intraHD.png)
- **Fig-3.2.4 Intra-chip HD of Chip 7:**
 ![Fig-3.2.4 Intra-chip HD of Chip 7](./images/CHIP_7_intraHD.png)

### **3.3 Conclusions**
#### All chips show **excellent repeatability and reliability**, meaning the PUF responses are **highly stable** across different environmental or test conditions.

## Part 4: Inter-chip randomness comparison using  TV_0–12 (CHIP 1,3,5,7)

### **4.1 Table of Inter-chip Hamming Distances (TV_0-12)**
| TV | Inter-chip HD | 
|----|---------------|
| 0  | 0.500115      | 
| 1  | 0.500113      | 
| 2  | 0.500115      | 
| 3  | 0.500118      | 
| 4  | 0.500108      | 
| 5  | 0.500115      | 
| 6  | 0.500112      | 
| 7  | 0.500096      | 
| 8  | 0.500110      | 
| 9  | 0.500125      | 
| 10 | 0.500113      | 
| 11 | 0.500113      | 
| 12 | 0.500093      | 


### **4.2 Inter-chip Hamming Distances Result Graphs (e.g. TV_0, TV_1, TV_12)**
- **Fig-4.2.1 Inter-chip HD of TV_0:**
 ![Fig-4.2.1 Inter-chip HD of TV_0](./images/TV_0_interHD.png)
- **Fig-4.2.2 Inter-chip HD of TV_1:**
 ![Fig-4.2.2 Inter-chip HD of Chip 3](./images/TV_1_interHD.png)
- **Fig-4.2.3 Inter-chip HD of TV_12:**
 ![Fig-4.2.3 Inter-chip HD of Chip 5](./images/TV_12_interHD.png)

### **4.3 Conclusions**
- #### **Average Inter-Chip HD:** ≈ 0.50011

- #### **Expected Ideal Value:** 0.5

#### The PUF demonstrates strong inter-chip uniqueness and excellent uniformity, which is desirable for secure device identification.