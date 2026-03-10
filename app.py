"""
Apps-Binary Demo Application
A cross-platform CLI tool that displays system information.
"""

import platform
import sys
import os
import datetime


APP_NAME = "Apps-Binary"
APP_VERSION = "2.0.0"

BANNER = r"""
   _                        ____  _
  / \   _ __  _ __  ___    | __ )(_)_ __   __ _ _ __ _   _
 / _ \ | '_ \| '_ \/ __|  |  _ \| | '_ \ / _` | '__| | | |
/ ___ \| |_) | |_) \__ \  | |_) | | | | | (_| | |  | |_| |
/_/   \_\ .__/| .__/|___/  |____/|_|_| |_|\__,_|_|   \__, |
        |_|   |_|                                     |___/
"""


def get_system_info() -> dict:
    """Gather system information."""
    return {
        "App Name": APP_NAME,
        "App Version": APP_VERSION,
        "Python Version": platform.python_version(),
        "Platform": platform.platform(),
        "Architecture": platform.machine(),
        "Processor": platform.processor() or "N/A",
        "OS": platform.system(),
        "OS Version": platform.version(),
        "Hostname": platform.node(),
        "Timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


def print_table(data: dict) -> None:
    """Print a nicely formatted table."""
    max_key = max(len(k) for k in data)
    separator = "+" + "-" * (max_key + 2) + "+" + "-" * 42 + "+"
    print(separator)
    print(f"| {'Field'.ljust(max_key)} | {'Value'.ljust(40)} |")
    print(separator)
    for key, value in data.items():
        print(f"| {key.ljust(max_key)} | {str(value).ljust(40)} |")
    print(separator)


def main() -> None:
    """Main entry point."""
    print(BANNER)
    print(f"  {APP_NAME} v{APP_VERSION} — Cross-Platform Demo")
    print(f"  Built with Python {platform.python_version()}")
    print()

    info = get_system_info()
    print_table(info)

    print()
    print("✅ Demo Binary v2 is running successfully!")
    print()

    # Keep the window open when double-clicked on Windows
    if platform.system() == "Windows" and not sys.stdin.isatty():
        input("Press Enter to exit...")


if __name__ == "__main__":
    main()
