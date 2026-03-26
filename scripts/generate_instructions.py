from __future__ import annotations

import argparse
import json

from control_repo import ValidationError, generate_instructions, repo_root_from_here


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate GitHub Copilot instruction files from shared fragments.")
    parser.add_argument("--check", action="store_true", help="Fail if generated files are out of date.")
    args = parser.parse_args()

    try:
        generate_instructions(repo_root_from_here(), check=args.check)
    except (ValidationError, FileNotFoundError, json.JSONDecodeError) as exc:
        print(f"GENERATION ERROR: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
