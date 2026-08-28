# Derived Presentation Localization

## Applicable upstream capabilities

- `nature-paper2ppt`: evidence-led presentation arc, terminology ledger, real PPTX delivery, overflow/alignment QA, and slide-level narrative role.
- `nature-image2ppt`: high-fidelity reconstruction of an externally supplied screenshot or image-only deck when editable slide recovery is explicitly requested and the required runtime is available.

## Competition adaptation

1. A presentation is a separately requested derivative artifact. It may reuse the final paper figure files, tables, conclusions, and terminology, but it must not silently alter numerical content or create a second interpretation.
2. A final paper figure stays canonical. A slide may crop or place that same file for legibility, but the source paper figure itself is not redesigned as a presentation-only or teammate-only variant.
3. Build slides around question, model action, key evidence, conclusion, and limitation. Do not convert every paper page or all code outputs into slides.
4. For image-to-PPT reconstruction, inspect source ownership and fidelity requirements first. If OCR, formula rendering, or runtime dependencies are absent, report the exact blocker before installing anything or lowering the reconstruction standard.
5. Every generated PPTX requires rendered visual QA before delivery. The PPTX is not a substitute for the Word, TeX, or PDF paper package.
