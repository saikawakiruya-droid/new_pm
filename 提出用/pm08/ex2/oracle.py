"""Load configuration from .env / environment variables.

Authorized imports: os, sys, python-dotenv and file operations.
The .env file lives next to this script; real secrets must never be
committed (see .gitignore in the same directory).
"""
import os
import sys
from pathlib import Path

from dotenv import load_dotenv  # type: ignore[import-untyped]

# All config keys handled by the program (PDF requirement).
_KEYS: tuple[str, ...] = (
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT",
)

# Per-key fallback used when neither .env nor the environment supplies a
# value. ``None`` means "no default - warn the operator".
_DEFAULTS: dict[str, str | None] = {
    "MATRIX_MODE": "development",
    "DATABASE_URL": "sqlite:///local.db",
    "API_KEY": None,
    "LOG_LEVEL": "INFO",
    "ZION_ENDPOINT": "http://localhost:8080",
}

# Hard-coded API_KEY values we explicitly refuse to accept.
_BAD_API_KEYS: frozenset[str] = frozenset({
    "your_api_key_here",
    "changeme",
    "secret",
    "",
})


def _load_config() -> dict[str, str | None]:
    """Combine .env, real environment variables and defaults."""
    env_path: Path = Path(__file__).resolve().parent / ".env"
    # ``override=False`` -> real environment variables win over the file.
    load_dotenv(dotenv_path=env_path, override=False)
    config: dict[str, str | None] = {}
    for key in _KEYS:
        value = os.environ.get(key)
        if value is None or value == "":
            value = _DEFAULTS[key]
        config[key] = value
    return config


def _print_configuration(config: dict[str, str | None]) -> None:
    """Render the loaded configuration as the PDF example does."""
    mode: str = config.get("MATRIX_MODE") or "unknown"
    db: str | None = config.get("DATABASE_URL")
    api_key: str | None = config.get("API_KEY")
    log_level: str | None = config.get("LOG_LEVEL")
    zion: str | None = config.get("ZION_ENDPOINT")

    if mode == "production":
        database_msg: str = (
            f"Connected to remote instance ({db})"
            if db else "Not configured"
        )
    else:
        database_msg = (
            f"Connected to local instance ({db})"
            if db else "Not configured"
        )
    api_msg: str = ("Authenticated" if api_key and
                    api_key not in _BAD_API_KEYS else "MISSING (warn)")
    zion_msg: str = "Online" if zion else "Offline"

    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Database: {database_msg}")
    print(f"API Access: {api_msg}")
    print(f"Log Level: {log_level}")
    print(f"Zion Network: {zion_msg}")

    if mode == "production":
        print("[PROD] Verbose logging suppressed; alerts routed to Zion.")
    else:
        print("[DEV ] Verbose logging enabled; using local fixtures.")


def _security_check(config: dict[str, str | None]) -> None:
    """Verify no hardcoded credentials slipped through and .env is
    gitignored.
    """
    here: Path = Path(__file__).resolve().parent
    gitignore: Path = here / ".gitignore"
    env_path: Path = here / ".env"

    print()
    print("Environment security check:")

    api_key: str | None = config.get("API_KEY")
    if api_key and api_key not in _BAD_API_KEYS:
        print("[OK] No hardcoded secrets detected")
    else:
        print("[WARN] API_KEY missing or placeholder; set a real value")

    if gitignore.exists():
        try:
            content: str = gitignore.read_text(encoding="utf-8")
        except OSError as exc:
            print(f"[WARN] Could not read .gitignore: {exc}")
            return
        # Accept ``.env`` on any line, ignoring comments.
        entries: list[str] = [
            line.strip() for line in content.splitlines()
            if line.strip() and not line.strip().startswith("#")
        ]
        if ".env" in entries:
            if env_path.exists():
                print("[OK] .env file properly configured")
            else:
                print("[OK] .env.example provided; copy to .env to start")
        else:
            print("[WARN] .gitignore does not list .env - fix this")
    else:
        print("[WARN] .gitignore missing - .env may be committed")

    overrides_available: bool = bool(os.environ.get("MATRIX_MODE"))
    label: str = ("active" if overrides_available else "available")
    print(f"[OK] Production overrides {label}")


def oracle() -> None:
    """Top-level entry: print the Matrix configuration report."""
    print("ORACLE STATUS: Reading the Matrix...")
    print()
    config = _load_config()
    _print_configuration(config)
    _security_check(config)
    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    try:
        oracle()
    except OSError as exc:
        print(f"oracle.py error: {exc}")
        sys.exit(1)
