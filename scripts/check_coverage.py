#!/usr/bin/env python3
"""Check test coverage against threshold."""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def main() -> None:
    """Check coverage and exit with error if below threshold."""
    coverage_file = Path(__file__).parent.parent / "coverage.xml"
    
    if not coverage_file.exists():
        print("❌ Coverage file not found. Run tests first.")
        sys.exit(1)
    
    tree = ET.parse(coverage_file)
    root = tree.getroot()
    
    # Get coverage metrics
    coverage = root.attrib
    line_rate = float(coverage.get("line-rate", 0)) * 100
    branch_rate = float(coverage.get("branch-rate", 0)) * 100
    
    threshold = 95.0
    
    print("\n📊 Coverage Report:\n")
    print(f"{'✅' if line_rate >= threshold else '❌'} Lines:    {line_rate:.2f}% (threshold: {threshold}%)")
    print(f"{'✅' if branch_rate >= threshold else '❌'} Branches: {branch_rate:.2f}% (threshold: {threshold}%)")
    
    if line_rate < threshold or branch_rate < threshold:
        print("\n❌ Coverage below threshold!")
        sys.exit(1)
    
    print("\n✅ All coverage thresholds met!")


if __name__ == "__main__":
    main()
