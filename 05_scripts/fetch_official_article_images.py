from __future__ import annotations

import argparse
import hashlib
import json
import re
import ssl
import time
from datetime import date
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urljoin, urlparse
from urllib.request import Request, urlopen


ROOT = Path(r"D:/MathModelingWorkflow")


SSL_CONTEXT = ssl.create_default_context()
SSL_CONTEXT.check_hostname = False
SSL_CONTEXT.verify_mode = ssl.CERT_NONE


def fetch(url: str, timeout: int) -> tuple[bytes, str | None]:
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 Chrome/124 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    }
    last_error: Exception | None = None
    for attempt in range(4):
        try:
            with urlopen(Request(url, headers=headers), timeout=timeout, context=SSL_CONTEXT) as response:
                return response.read(), response.headers.get_content_charset()
        except (HTTPError, URLError, TimeoutError) as exc:
            last_error = exc
            if attempt < 3:
                time.sleep(2**attempt)
    raise RuntimeError(f"Unable to fetch {url}: {last_error}") from last_error


def extract_image_urls(html: str, page_url: str) -> list[tuple[str, str]]:
    candidates: list[tuple[str, str]] = []
    for tag in re.findall(r"<img\b[^>]*>", html, flags=re.I):
        src_match = re.search(
            r"(?:src|data-src|data-original)=[\"']([^\"']+)[\"']", tag, flags=re.I
        )
        if not src_match:
            continue
        alt_match = re.search(r"alt=[\"']([^\"']*)[\"']", tag, flags=re.I)
        candidates.append((src_match.group(1), alt_match.group(1) if alt_match else ""))
    for href in re.findall(
        r"href=[\"']([^\"']+\.(?:jpg|jpeg|png|webp)(?:\?[^\"']*)?)[\"']",
        html,
        flags=re.I,
    ):
        candidates.append((href, ""))

    result: list[tuple[str, str]] = []
    seen: set[str] = set()
    for candidate, label in candidates:
        candidate = candidate.replace("&amp;", "&").strip()
        if not candidate or candidate.startswith(("data:", "javascript:")):
            continue
        url = urljoin(page_url, candidate)
        if not re.search(r"\.(?:jpg|jpeg|png|webp)(?:\?|$)", url, flags=re.I):
            continue
        if url not in seen:
            seen.add(url)
            result.append((url, label))
    return result


def safe_suffix(url: str) -> str:
    suffix = Path(urlparse(url).path).suffix.lower()
    return suffix if suffix in {".jpg", ".jpeg", ".png", ".webp"} else ".jpg"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Fetch an official article page and its page-image assets with a traceable manifest."
    )
    parser.add_argument("--url", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--source-id", required=True)
    parser.add_argument(
        "--match",
        help="Optional regular expression matched against decoded image URLs.",
    )
    parser.add_argument("--expected-min", type=int, default=1)
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = ROOT / output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    image_dir = output_dir / "images"
    image_dir.mkdir(parents=True, exist_ok=True)

    page_bytes, charset = fetch(args.url, timeout=60)
    html = page_bytes.decode(charset or "utf-8", errors="replace")
    (output_dir / "source_page.html").write_text(html, encoding="utf-8")

    image_records = extract_image_urls(html, args.url)
    if args.match:
        matcher = re.compile(args.match, flags=re.I)
        image_records = [
            (url, label)
            for url, label in image_records
            if matcher.search(unquote(url) + " " + label)
        ]

    if len(image_records) < args.expected_min:
        raise RuntimeError(
            f"Only {len(image_records)} matching images found; expected at least {args.expected_min}."
        )

    downloaded: list[dict[str, object]] = []
    for index, (url, label) in enumerate(image_records, start=1):
        suffix = safe_suffix(url)
        output = image_dir / f"page_{index:03d}{suffix}"
        content, _ = fetch(url, timeout=90)
        output.write_bytes(content)
        downloaded.append(
            {
                "sequence": index,
                "url": url,
                "source_label": label,
                "path": str(output.relative_to(ROOT)).replace("\\", "/"),
                "bytes": len(content),
                "sha256": hashlib.sha256(content).hexdigest(),
            }
        )

    (output_dir / "image_urls.txt").write_text(
        "\n".join(item["url"] for item in downloaded) + "\n", encoding="utf-8"
    )
    manifest = {
        "source_id": args.source_id,
        "source_url": args.url,
        "access_date": date.today().isoformat(),
        "source_organization_status": "must_be_verified_in_source_note",
        "source_type": "official_hosted_article_or_slide_images",
        "image_match_regex": args.match,
        "image_count": len(downloaded),
        "images": downloaded,
    }
    (output_dir / "source_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps({"source_id": args.source_id, "image_count": len(downloaded)}, ensure_ascii=True))


if __name__ == "__main__":
    main()
