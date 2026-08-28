# Q2 Reproduction Instructions

Run commands from the repository root unless noted otherwise.

## Model and evidence

The verified local modeling environment is:

```text
C:\Users\ycy78\.conda\envs\mathmodel\python.exe
```

Run the prediction-realism audit with the core-code directory on `PYTHONPATH`:

```powershell
$env:PYTHONPATH = 'D:\MathModelingWorkflow\04_projects\APMCM2026_B_Chip_Thermal_Optimization\11_question_deliverables\Q2\v1\05_core_code'
& 'C:\Users\ycy78\.conda\envs\mathmodel\python.exe' '04_projects/APMCM2026_B_Chip_Thermal_Optimization/11_question_deliverables/Q2/v1/05_core_code/audit_q2_prediction_realism.py'
```

The scripts read the original project attachment and write project tables/audits.
Use the package CSV snapshot to compare results before replacing any accepted
artifact.

## Word

`build_q2_word.py` requires Python with `python-docx`, `lxml`, and
`latex2mathml`; these dependencies are already available in the system Python
used for this package. MathType 6 is installed and may be used for manual
refinement, but the generated formulas are native editable Word equations.

## LaTeX/PDF

From the package root:

```powershell
xelatex -interaction=nonstopmode -halt-on-error -output-directory=02_paper 02_paper/q2_surrogate_model.tex
xelatex -interaction=nonstopmode -halt-on-error -output-directory=02_paper 02_paper/q2_surrogate_model.tex
```

The TeX source uses the single final figure set under `03_figures/`.

## Dependency gate

If a necessary dependency is absent, stop and report its role, quality impact,
and installation cost/risk to the user. Do not silently switch to a
lower-quality fallback.
