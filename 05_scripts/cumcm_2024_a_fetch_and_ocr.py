from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from urllib.parse import urljoin

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import urllib3


ROOT = Path(r"D:/MathModelingWorkflow")
UNIT = "CUMCM_2024_A"
BASE_DIR = ROOT / "00_raw_papers" / UNIT
PAPER_URL = (
    "https://dxs.moe.gov.cn/zx/a/"
    "hd_sxjm_sxjmlw_2024qgdxssxjmjslwzs_2024atlw/241104/1977935.shtml"
)
PROBLEM_URL = "https://dxs.moe.gov.cn/zx/a/hd_sxjm_sthb/240605/1887443.shtml"


urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def session() -> requests.Session:
    s = requests.Session()
    retry = Retry(total=3, backoff_factor=1, status_forcelist=(429, 500, 502, 503, 504))
    s.mount("https://", HTTPAdapter(max_retries=retry))
    s.mount("http://", HTTPAdapter(max_retries=retry))
    s.headers.update(
        {
            "User-Agent": "Mozilla/5.0",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        }
    )
    return s


SESSION = session()


def fetch_text(url: str) -> str:
    resp = SESSION.get(url, timeout=40, verify=False)
    resp.raise_for_status()
    resp.encoding = resp.apparent_encoding or resp.encoding
    return resp.text


def fetch_binary(url: str) -> bytes:
    resp = SESSION.get(url, timeout=80, verify=False)
    resp.raise_for_status()
    return resp.content


def extract_links(html: str, page_url: str) -> list[str]:
    links: list[str] = []
    for attr in re.findall(r"""(?:src|href)=["']([^"']+)["']""", html, flags=re.I):
        if attr.startswith("javascript:") or attr.startswith("#"):
            continue
        links.append(urljoin(page_url, attr))
    return links


def download_sources() -> dict[str, object]:
    BASE_DIR.mkdir(parents=True, exist_ok=True)
    image_dir = BASE_DIR / "A163_official_paper_images"
    image_dir.mkdir(parents=True, exist_ok=True)

    paper_html = fetch_text(PAPER_URL)
    problem_html = fetch_text(PROBLEM_URL)
    (BASE_DIR / "A163_official_paper_page.html").write_text(paper_html, encoding="utf-8")
    (BASE_DIR / "problem_statement_page.html").write_text(problem_html, encoding="utf-8")

    paper_links = extract_links(paper_html, PAPER_URL)
    image_links = [
        u
        for u in paper_links
        if re.search(r"\.(?:jpg|jpeg|png)(?:\?|$)", u, flags=re.I)
        and "A163" in u
    ]
    if not image_links:
        image_links = [
            u
            for u in paper_links
            if re.search(r"\.(?:jpg|jpeg|png)(?:\?|$)", u, flags=re.I)
        ]

    downloaded_images: list[str] = []
    for i, url in enumerate(image_links, start=1):
        suffix = Path(url.split("?")[0]).suffix or ".jpg"
        out = image_dir / f"page_{i:02d}{suffix.lower()}"
        if not out.exists():
            out.write_bytes(fetch_binary(url))
        downloaded_images.append(str(out.relative_to(ROOT)).replace("\\", "/"))

    problem_links = extract_links(problem_html, PROBLEM_URL)
    archive_links = [
        u
        for u in problem_links
        if re.search(r"\.(?:rar|zip|pdf|doc|docx)(?:\?|$)", u, flags=re.I)
    ]
    downloaded_archives: list[str] = []
    for i, url in enumerate(archive_links, start=1):
        suffix = Path(url.split("?")[0]).suffix or ".bin"
        out = BASE_DIR / f"official_problem_attachment_{i:02d}{suffix.lower()}"
        if not out.exists():
            out.write_bytes(fetch_binary(url))
        downloaded_archives.append(str(out.relative_to(ROOT)).replace("\\", "/"))

    manifest = {
        "unit_id": UNIT,
        "paper_url": PAPER_URL,
        "problem_url": PROBLEM_URL,
        "paper_image_count": len(downloaded_images),
        "paper_images": downloaded_images,
        "attachment_count": len(downloaded_archives),
        "attachments": downloaded_archives,
    }
    (BASE_DIR / "source_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return manifest


def flatten_ocr(result: object) -> list[str]:
    texts: list[str] = []
    if result is None:
        return texts
    if isinstance(result, dict):
        for key in ("rec_texts", "texts"):
            value = result.get(key)
            if isinstance(value, list):
                texts.extend(str(x) for x in value if str(x).strip())
        for value in result.values():
            texts.extend(flatten_ocr(value))
    elif isinstance(result, (list, tuple)):
        if len(result) == 2 and isinstance(result[1], (list, tuple)) and result[1]:
            maybe_text = result[1][0]
            if isinstance(maybe_text, str):
                texts.append(maybe_text)
        for item in result:
            texts.extend(flatten_ocr(item))
    return texts


def run_ocr(limit: int | None = None) -> dict[str, object]:
    from paddleocr import PaddleOCR

    image_dir = BASE_DIR / "A163_official_paper_images"
    images = sorted(image_dir.glob("page_*.*"))
    if limit is not None:
        images = images[:limit]
    ocr = PaddleOCR(use_angle_cls=True, lang="ch")
    page_texts: list[str] = []
    for i, image in enumerate(images, start=1):
        try:
            result = ocr.ocr(str(image), cls=True)
        except TypeError:
            result = ocr.ocr(str(image))
        texts = flatten_ocr(result)
        # De-duplicate adjacent repeated recursive hits from multiple API formats.
        cleaned: list[str] = []
        for text in texts:
            text = text.strip()
            if text and (not cleaned or cleaned[-1] != text):
                cleaned.append(text)
        page_texts.append(f"--- Page {i} ({image.name}) ---\n" + "\n".join(cleaned))
    out = BASE_DIR / "A163_official_paper_ocr.txt"
    out.write_text("\n\n".join(page_texts), encoding="utf-8")
    return {
        "unit_id": UNIT,
        "ocr_pages": len(images),
        "ocr_output": str(out.relative_to(ROOT)).replace("\\", "/"),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--ocr", action="store_true")
    parser.add_argument("--limit", type=int)
    args = parser.parse_args()
    result: dict[str, object] = {}
    if args.download or not args.ocr:
        result["download"] = download_sources()
    if args.ocr:
        result["ocr"] = run_ocr(args.limit)
    print(json.dumps(result, ensure_ascii=True))


if __name__ == "__main__":
    main()
