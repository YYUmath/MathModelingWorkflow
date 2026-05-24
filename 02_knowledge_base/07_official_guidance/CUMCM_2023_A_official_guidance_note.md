# CUMCM 2023 A Official Guidance Note

## 1. Source Verification

| Field | Value |
|---|---|
| guidance_id | `CUMCM_2023_A_official_guidance` |
| official guidance URL | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2023sxjmstjp/231128/1867695.shtml |
| local OCR | `00_raw_papers/CUMCM_2023_A/official_guidance_wu_ocr.txt` |
| access date | 2026-05-17 |
| confidence | medium-high |

## 2. Main Official Lessons

### Problem Framing

The problem is an optical-efficiency evaluation and field-layout optimization task. The key is to convert the physical heliostat reflection process into computable geometry, then optimize layout and design parameters under rated output and spacing constraints.

### Optical Efficiency

The official guidance emphasizes the separate roles of:

- cosine efficiency,
- shadow/blocking efficiency,
- atmospheric transmittance,
- truncation efficiency,
- mirror reflectance,
- total field thermal output and unit mirror-area output.

It also highlights that the assumption granularity can differ by physical process: shadow/blocking may reasonably use near-parallel rays, while truncation efficiency should account for cone-shaped reflected rays.

### Shadow/Blocking And Truncation Methods

The guidance gives several transferable computation routes:

- geometric projection for shadow/blocking,
- ray tracing with mirror subdivision,
- Monte Carlo ray sampling,
- integral or HFLCAL-like ideas for truncation efficiency.

The reusable lesson is not a single formula, but the interface:

```text
mirror geometry and solar vector
-> mirror normal and reflected ray
-> shadow/blocking loss
-> truncation loss
-> optical efficiency
-> thermal power
```

### Layout Optimization

For Problems 2 and 3, the guidance favors using problem structure:

- estimate feasible mirror area and mirror-ground ratio,
- use layout principles from heliostat-field literature,
- use coarse-to-fine iterative search,
- consider orthogonal experimental design to decide parameter iteration order.

It explicitly warns that intelligent algorithms such as simulated annealing, genetic algorithms, particle swarm, and grey wolf algorithms are not suitable to apply blindly when parameter expression, fitness definition, and structural information are unclear.

## 3. Difference From A0165 Excellent Paper

| Topic | Official guidance | A0165 paper | Training boundary |
|---|---|---|---|
| Core approach | mechanism and structured geometric computation | mechanism analysis with grid/ray simulation | aligned |
| Optimization strategy | coarse-to-fine search, structural information, orthogonal design | ternary search for selected variables and Monte Carlo height adjustment | useful but author-specific |
| Intelligent algorithms | warns against blind use | does not rely mainly on GA/PSO | aligned |
| Rated output evidence | official example OCR shows a result around 61.8 MW and 0.532 kW/m2 | OCR reads Q2/Q3 output around 43.73/44.25 MW | do not judge final compliance without image/result-file verification; reduce confidence |
| Code/reproducibility | problem requires `result2.xlsx` and `result3.xlsx` | appendix code appears only through OCR | submitted workbooks and runnable code are unverified |

## 4. Reusable Official Guidance

1. Separate physical-efficiency components before optimizing layout.
2. Define mirror coordinate systems and transform from field coordinates to mirror coordinates.
3. Use geometry/ray-tracing gates for shadow, blocking, and truncation.
4. Use rated power and unit-area output as a constrained optimization interface.
5. Use structural search or orthogonal design before high-dimensional black-box algorithms.
6. Treat result templates as formal artifacts requiring a separate audit.

## 5. Do-Not-Generalize Notes

- Do not use GA/PSO/SA merely because the layout optimization looks high-dimensional.
- Do not trust an output-power number unless it is checked against the 60 MW rated constraint and the template result file.
- Do not compute only aggregate optical efficiency; the paper must expose which efficiency component drives the result.
- Do not copy A0165's exact ternary-search or Monte Carlo choices without checking whether the target objective is unimodal or structurally reducible.
