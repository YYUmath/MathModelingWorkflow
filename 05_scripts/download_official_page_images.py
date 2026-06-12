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


urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def build_session() -> requests.Session:
    session = requests.Session()
    retry = Retry(total=3, backoff_factor=1, status_forcelist=(429, 500, 502, 503, 504))
    session.mount("https://", HTTPAdapter(max_retries=retry))
    session.mount("http://", HTTPAdapter(max_retries=retry))
    session.headers.update(
        {
            "User-Agent": "Mozilla/5.0",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        }
    )
    return session


def extract_asset_links(html: str, page_url: str) -> list[str]:
    links: list[str] = []
    for attr in re.findall(r"""(?:src|href)=["']([^"']+)["']""", html, flags=re.I):
        if attr.startswith("#") or attr.startswith("javascript:"):
            continue
        links.append(urljoin(page_url, attr))
    return links


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    parser.add_argument("--html-input")
    parser.add_argument("--html-output", required=True)
    parser.add_argument("--image-dir", required=True)
    parser.add_argument("--urls-output", required=True)
    parser.add_argument("--manifest-output", required=True)
    parser.add_argument("--contains", action="append", default=[])
    args = parser.parse_args()

    html_output = Path(args.html_output)
    image_dir = Path(args.image_dir)
    urls_output = Path(args.urls_output)
    manifest_output = Path(args.manifest_output)
    html_output.parent.mkdir(parents=True, exist_ok=True)
    image_dir.mkdir(parents=True, exist_ok=True)
    urls_output.parent.mkdir(parents=True, exist_ok=True)
    manifest_output.parent.mkdir(parents=True, exist_ok=True)

    session = build_session()
    if args.html_input:
        html = Path(args.html_input).read_text(encoding="utf-8")
    else:
        resp = session.get(args.url, timeout=50, verify=False)
        resp.raise_for_status()
        resp.encoding = resp.apparent_encoding or resp.encoding
        html = resp.text
    html_output.write_text(html, encoding="utf-8")

    links = [
        u
        for u in extract_asset_links(html, args.url)
        if re.search(r"\.(?:jpg|jpeg|png)(?:\?|$)", u, flags=re.I)
    ]
    if args.contains:
        selected = [u for u in links if all(token in u for token in args.contains)]
        if selected:
            links = selected
    links = list(dict.fromkeys(links))

    urls_output.write_text("\n".join(links), encoding="utf-8")

    downloaded: list[str] = []
    for i, url in enumerate(links, start=1):
        suffix = Path(url.split("?")[0]).suffix or ".jpg"
        out = image_dir / f"page_{i:02d}{suffix.lower()}"
        if not out.exists():
            image_resp = session.get(url, timeout=80, verify=False)
            image_resp.raise_for_status()
            out.write_bytes(image_resp.content)
        downloaded.append(str(out))

    manifest = {
        "url": args.url,
        "html_output": str(html_output),
        "image_dir": str(image_dir),
        "urls_output": str(urls_output),
        "image_count": len(downloaded),
        "images": downloaded,
    }
    manifest_output.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"image_count": len(downloaded), "manifest": str(manifest_output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
