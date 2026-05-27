from playwright.sync_api import TimeoutError

class LoginError(Exception):
    pass

def do_login(page, creds, cfg, logger):
    login_url = cfg.get("login_url")
    selectors = cfg.get("selectors", {})
    username_sel = selectors.get("username", "input[name='username']")
    password_sel = selectors.get("password", "input[name='password']")
    submit_sel = selectors.get("submit", "button[type='submit']")

    logger.info("Navigating to login page: %s", login_url)
    page.goto(login_url, timeout=30000)

    try:
        page.fill(username_sel, creds["username"], timeout=10000)
        page.fill(password_sel, creds["password"], timeout=10000)
        page.click(submit_sel, timeout=10000)
        page.wait_for_load_state("networkidle", timeout=15000)
    except TimeoutError as e:
        logger.exception("Login timeout or selector not found")
        raise LoginError("Login failed: timeout or selectors incorrect") from e

    if login_url in page.url:
        logger.error("Still on login page after submit")
        raise LoginError("Login appears to have failed")

    logger.info("Login succeeded; current url: %s", page.url)