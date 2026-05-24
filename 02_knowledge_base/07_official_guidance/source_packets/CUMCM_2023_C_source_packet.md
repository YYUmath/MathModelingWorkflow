# CUMCM 2023 C Source Packet

## Source Metadata

| Field | Value |
|---|---|
| unit_id | `CUMCM_2023_C` |
| contest | CUMCM undergraduate group |
| year | 2023 |
| problem | C |
| problem title | 蔬菜类商品的自动定价与补货决策 |
| access date | 2026-05-18 |
| official problem page | https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/230523/1840580.shtml |
| official excellent paper | C228, https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmlw_2023qgdxssxjmjslwzs_2023ctlw/231104/1865128.shtml |
| official post-contest guidance | 王志勇, https://dxs.moe.gov.cn/zx/a/hd_sxjm_sxjmstjp_2023sxjmstjp/231207/1869893.shtml |
| source organization | China University Student Online / 全国大学生数学建模竞赛官方展示频道 |
| confidence | high for source identity; medium-high for OCR text |

## Local Raw Files

| Material | Local path | Status |
|---|---|---|
| official problem statement PDF | `00_raw_papers/CUMCM_2023_C/problem_attachment_cn/C_problem.pdf` | extracted from official 2023 problem archive |
| problem text | `00_raw_papers/CUMCM_2023_C/CUMCM_2023_C_problem_statement.txt` | text extracted, 1 page |
| attachment 1 | `00_raw_papers/CUMCM_2023_C/problem_attachment_cn/attachment1_category_info.xlsx` | readable |
| attachment 2 | `00_raw_papers/CUMCM_2023_C/problem_attachment_cn/attachment2_sales_detail.xlsx` | readable |
| attachment 3 | `00_raw_papers/CUMCM_2023_C/problem_attachment_cn/attachment3_wholesale_price.xlsx` | readable |
| attachment 4 | `00_raw_papers/CUMCM_2023_C/problem_attachment_cn/attachment4_loss_rate.xlsx` | readable |
| C228 official paper page | `00_raw_papers/CUMCM_2023_C/C228_official_paper_page.html` | downloaded |
| C228 article images | `00_raw_papers/CUMCM_2023_C/C228_official_paper_article_images/` | 70 article pages |
| C228 OCR | `00_raw_papers/CUMCM_2023_C/C228_official_paper_ocr.txt` | OCRed with `paddleocr-local` |
| official guidance page | `00_raw_papers/CUMCM_2023_C/official_guidance_wang_page.html` | downloaded |
| official guidance images | `00_raw_papers/CUMCM_2023_C/official_guidance_wang_article_images/` | 58 article pages |
| official guidance OCR | `00_raw_papers/CUMCM_2023_C/official_guidance_wang_ocr.txt` | OCRed with `paddleocr-local` |

## Attachment Schema

| Attachment | Rows | Columns | Key fields |
|---|---:|---:|---|
| category info | 252 | 4 | 单品编码, 单品名称, 分类编码, 分类名称 |
| sales detail | 878504 | 7 | 销售日期, 扫码销售时间, 单品编码, 销量, 销售单价, 销售类型, 是否打折销售 |
| wholesale price | 55983 | 3 | 日期, 单品编码, 批发价格 |
| loss rate | 7 and 252 | 3 | category-level and item-level loss rates |

## Input Completeness

The training sample is complete enough for official-source case study work:

- Official problem statement is available and text-extracted.
- Four official attachments are readable.
- Official excellent paper exists as scanned image pages and has OCR text.
- Official post-contest guidance exists as scanned image pages and has OCR text.
- C228 appendix lists code and result files, but the original runnable code files and submitted result workbooks are not available from the official display page.

## Evidence Boundaries

- Treat C228's model choices as excellent-paper author choices, not official guidance.
- Treat 王志勇's post-contest lecture as official guidance.
- Do not verify C228's numerical optimization results as submitted artifacts unless original support files become available.
- OCR can distort formulas, item names, and table numbers, so numerical details should be used only as low-to-medium confidence evidence unless confirmed from attachments or rerun code.
