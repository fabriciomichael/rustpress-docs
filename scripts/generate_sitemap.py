
from pathlib import Path
from urllib.parse import quote
from xml.etree import ElementTree as ET
import argparse


SITEMAP_NAMESPACE = "http://www.sitemaps.org/schemas/sitemap/0.9"

ET.register_namespace("", SITEMAP_NAMESPACE)


def generate_sitemap(site_dir: Path, base_url: str) -> None:
    base_url = base_url.rstrip("/")
    urlset = ET.Element(f"{{{SITEMAP_NAMESPACE}}}urlset")

    excluded_files = {
        "404.html",
        "print.html",
        "googleb461de2512ab94e2.html",
    }

    html_files = sorted(
        path
        for path in site_dir.rglob("*.html")
        if path.name not in excluded_files
    )

    for html_file in html_files:
        relative_path = html_file.relative_to(site_dir).as_posix()

        if relative_path == "index.html":
            url_path = "/"
        elif relative_path.endswith("/index.html"):
            url_path = f"/{relative_path[:-10]}"
        else:
            url_path = f"/{quote(relative_path, safe='/-._~')}"

        url = ET.SubElement(urlset, f"{{{SITEMAP_NAMESPACE}}}url")
        location = ET.SubElement(
            url,
            f"{{{SITEMAP_NAMESPACE}}}loc"
        )
        location.text = f"{base_url}{url_path}"

    sitemap_path = site_dir / "sitemap.xml"

    tree = ET.ElementTree(urlset)
    tree.write(
        sitemap_path,
        encoding="UTF-8",
        xml_declaration=True
    )

    print(f"Sitemap generated: {sitemap_path}")
    print(f"URLs included: {len(html_files)}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate the RustPress documentation sitemap."
    )
    parser.add_argument(
        "--site-dir",
        type=Path,
        default=Path("site")
    )
    parser.add_argument(
        "--base-url",
        default="https://fabriciomichael.github.io/rustpress-docs"
    )

    args = parser.parse_args()

    if not args.site_dir.is_dir():
        parser.error(f"Site directory not found: {args.site_dir}")

    generate_sitemap(args.site_dir, args.base_url)


if __name__ == "__main__":
    main()
