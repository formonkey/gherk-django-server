#!/usr/bin/env python3
"""Update version across the project."""
import json
import re
from pathlib import Path


def main() -> None:
    """Update version in all relevant files."""
    # Read version from package.json
    package_json_path = Path(__file__).parent.parent / "package.json"
    with open(package_json_path, "r", encoding="utf-8") as f:
        package_data = json.load(f)
    
    version = package_data["version"]
    
    # Update backend/core/version.py
    version_file = Path(__file__).parent.parent / "backend" / "core" / "version.py"
    version_content = f'"""Application version."""\n\nAPP_VERSION = "{version}"\n'
    
    with open(version_file, "w", encoding="utf-8") as f:
        f.write(version_content)
    
    print(f"✅ Updated version to {version}")


if __name__ == "__main__":
    main()
