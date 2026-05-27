#!/usr/bin/env python3
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, TimeoutError as PWTimeout
from src.config_loader import load_config, get_credentials
from src.logger import setup_logger
from src.login import do_login
from src.downloader import download_reports_for_country
from src.report import write_summary

def ensure_dirs(cfg):
    Path(cfg["download_dir"]).mkdir(parents=True, exist_ok=True)
    Path("logs").mkdir(parents=True, exist_ok=True)

def should_login(cfg):
    """Check if login is required"""
    login_url = cfg.get("login_url")
    need_login = cfg.get("need_login", True)
    # Skip login if: need_login is False, or login_url is empty/None
    if not need_login:
        return False
    if not login_url:
        return False
    return True

def main():
    cfg = load_config("config.yaml")
    ensure_dirs(cfg)
    logger = setup_logger("logs\\rpa.log")
    summary_rows = []

    # Only get credentials if login is needed
    creds = None
    if should_login(cfg):
        creds = get_credentials()
        logger.info("Credentials loaded for login")
    else:
        logger.info("Login skipped (need_login=false or login_url empty)")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=cfg.get("headless", True))
        for country in cfg.get("countries", []):
            logger.info(f"Start processing country: {country}")
            try:
                ctx = browser.new_context(accept_downloads=True)
                page = ctx.new_page()
                
                # Only login if needed
                if should_login(cfg):
                    do_login(page, creds, cfg, logger)
                
                rows = download_reports_for_country(ctx, page, cfg, country, logger)
                summary_rows.extend(rows)
            except PWTimeout as e:
                logger.exception(f"Playwright timeout for {country}: {e}")
                summary_rows.append({"file_name":"", "download_time":"", "country":country, "status":"failed", "error":"page timeout"})
            except Exception as e:
                logger.exception(f"Unhandled error for {country}: {e}")
                summary_rows.append({"file_name":"", "download_time":"", "country":country, "status":"failed", "error":str(e)})
            finally:
                try:
                    page.close()
                except:
                    pass
                try:
                    ctx.close()
                except:
                    pass
        browser.close()

    out_xlsx = Path("downloads") / "download_summary.xlsx"
    write_summary(summary_rows, out_xlsx)
    logger.info("Run finished. Summary written to %s", out_xlsx)

if __name__ == "__main__":
    main()
