import re
from pathlib import Path
from datetime import datetime
from urllib.parse import unquote, urljoin, urlparse
from playwright.sync_api import TimeoutError

def match_link(el_text, el_href, keywords, file_types):
    if el_href:
        for ext in file_types:
            if el_href.lower().endswith(ext.lower()):
                return True
    if el_text:
        for kw in keywords:
            if kw.lower() in el_text.lower():
                return True
    return False

def safe_filename(name):
    return re.sub(r'[\\/*?:"<>|]', '_', name)

def filename_from_url(url):
    path_name = Path(unquote(urlparse(url).path)).name or "downloaded_file"
    if not path_name.lower().endswith(".pdf"):
        path_name = f"{path_name}.pdf"
    return safe_filename(path_name)

def download_reports_for_country(context, page, cfg, country, logger):
    results = []
    download_page = cfg.get("download_page_url")
    keywords = cfg.get("keywords", [])
    file_types = cfg.get("file_types", [])
    base_download_dir = Path(cfg.get("download_dir", "downloads"))

    logger.info("Opening download page: %s", download_page)
    page.goto(download_page, timeout=30000)
    page.wait_for_load_state("networkidle", timeout=15000)

    link_selector = cfg.get("selectors", {}).get("file_link_selector", "a")
    logger.info("Found %d anchors to inspect", page.locator(link_selector).count())

    month_folder = datetime.now().strftime("%Y-%m")
    country_folder = base_download_dir / month_folder / country
    country_folder.mkdir(parents=True, exist_ok=True)

    index = 0
    while index < page.locator(link_selector).count():
        text = ""
        href = None
        try:
            links = page.locator(link_selector)
            a = links.nth(index)
            text = a.inner_text(timeout=5000).strip()
            href = a.get_attribute("href", timeout=5000)

            if href and "/pdf/" in href:
                pdf_url = urljoin(page.url, href)
                logger.info(f"FOUND PDF: {pdf_url}")

                response = context.request.get(pdf_url, timeout=30000)
                if not response.ok:
                    raise Exception(f"PDF request failed: HTTP {response.status}")

                target = country_folder / filename_from_url(pdf_url)
                target.write_bytes(response.body())

                results.append({
                    "file_name": str(target),
                    "download_time": datetime.now().isoformat(),
                    "country": country,
                    "status": "success",
                    "error": ""
                })

                logger.info("Saved to %s", target)
                index += 1
                continue

            if not match_link(text, href, keywords, file_types):
                index += 1
                continue

            logger.info("Attempting download: text=%s href=%s", text, href)

            with page.expect_download(timeout=30000) as download_info:
                try:
                    a.click(timeout=10000)
                except TimeoutError:
                    a.evaluate("(el)=>el.click()")

            download = download_info.value
            suggested = download.suggested_filename or "downloaded_file"
            target = country_folder / safe_filename(suggested)
            download.save_as(str(target))
            page.go_back(timeout=30000)
            page.wait_for_load_state("networkidle", timeout=15000)

            results.append({
                "file_name": str(target),
                "download_time": datetime.now().isoformat(),
                "country": country,
                "status": "success",
                "error": ""
            })

            logger.info("Saved to %s", target)
            index += 1

        except TimeoutError:
            logger.exception("Download timeout for link")
            results.append({
                "file_name": href or text,
                "download_time": datetime.now().isoformat(),
                "country": country,
                "status": "failed",
                "error": "download timeout"
            })
            index += 1

        except Exception as e:
            logger.exception("Download failed")
            results.append({
                "file_name": href or text,
                "download_time": datetime.now().isoformat(),
                "country": country,
                "status": "failed",
                "error": str(e)
            })
            index += 1

    if not results:
        logger.warning("No files found for country %s with given keywords/file types", country)
        results.append({
            "file_name": "",
            "download_time": "",
            "country": country,
            "status": "no_files",
            "error": ""
        })

    return results
