import os
import re
import sys
from pathlib import Path


def check_markdown_files():
    """Check for common markdown issues in docs/."""
    docs_dir = Path("docs")
    if not docs_dir.exists():
        print("✓ No docs/ directory found (skipping)")
        return True

    issues_found = False
    for md_file in docs_dir.glob("*.md"):
        with open(md_file, "r", encoding="utf-8") as f:
            content = f.read()
            lines = content.split("\n")

        # Check 1: File should not be wrapped in code fence
        if content.startswith("```") and content.strip().endswith("```"):
            print(f"✗ {md_file}: Entire file wrapped in code fence (remove leading/trailing ```)")
            issues_found = True

        # Check 2: Check for proper heading structure (at least one H1)
        if not re.search(r"^# ", content, re.MULTILINE):
            print(f"✗ {md_file}: No H1 heading found (add '# Title' at top)")
            issues_found = True

        # Check 3: Warn if file is empty
        if len(content.strip()) == 0:
            print(f"✗ {md_file}: File is empty")
            issues_found = True

    if not issues_found:
        print("✓ All markdown files look good (basic checks passed)")

    return not issues_found


def check_yaml_templates():
    """Check YAML templates in templates/."""
    templates_dir = Path("templates")
    if not templates_dir.exists():
        print("✓ No templates/ directory found (skipping)")
        return True

    issues_found = False
    for yaml_file in templates_dir.glob("*.yaml"):
        with open(yaml_file, "r", encoding="utf-8") as f:
            content = f.read()

        # Check: Basic YAML structure (should have colons or be valid list)
        if not content.strip() or content.startswith("#"):
            print(f"⚠ {yaml_file}: File is empty or comment-only")
            issues_found = True

    return not issues_found


def check_copilot_modes():
    """Check .copilot/chat-modes/ JSON files for required fields."""
    modes_dir = Path(".copilot/chat-modes")
    if not modes_dir.exists():
        print("✓ No .copilot/chat-modes/ directory found (skipping)")
        return True

    import json
    issues_found = False

    for json_file in modes_dir.glob("*.json"):
        try:
            with open(json_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            # Check required fields
            required = ["name", "description", "systemPrompt"]
            for field in required:
                if field not in data:
                    print(f"✗ {json_file}: Missing required field '{field}'")
                    issues_found = True

        except json.JSONDecodeError as e:
            print(f"✗ {json_file}: Invalid JSON: {e}")
            issues_found = True

    if not issues_found:
        print("✓ All chat-mode JSON files valid")

    return not issues_found


if __name__ == "__main__":
    print("Running repo validation checks...\n")

    all_pass = True
    all_pass &= check_markdown_files()
    print()
    all_pass &= check_yaml_templates()
    print()
    all_pass &= check_copilot_modes()
    print()

    if all_pass:
        print("✅ All checks passed!")
        sys.exit(0)
    else:
        print("❌ Some checks failed. Review the issues above.")
        sys.exit(1)
