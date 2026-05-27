import yaml
import os
from dotenv import load_dotenv
import keyring

def load_config(path="config.yaml"):
    with open(path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    # normalize download_dir
    cfg.setdefault("download_dir", "downloads")
    return cfg

def get_credentials():
    """Get credentials from .env or keyring. Returns dict or None if not required."""
    load_dotenv()
    username = os.getenv("RPA_USERNAME")
    password = os.getenv("RPA_PASSWORD")
    service = os.getenv("RPA_KEYRING_SERVICE")
    
    if service and username:
        # try keyring first
        pw = keyring.get_password(service, username)
        if pw:
            return {"username": username, "password": pw}
    
    if username and password:
        return {"username": username, "password": password}
    
    raise RuntimeError("Credentials not found. Set .env or keyring entries, or set need_login=false in config.yaml")
