from __future__ import annotations

from control_repo import (
    ValidationError,
    generate_instructions,
    repo_root_from_here,
    validate_compatibility,
    validate_docs,
    validate_install_spec,
    validate_no_personal_paths,
    validate_valid_packets,
)


def main() -> int:
    root = repo_root_from_here()
    try:
        validate_docs(root)
        validate_no_personal_paths(root)
        validate_install_spec(root)
        validate_compatibility(root)
        validate_valid_packets(root)
        generate_instructions(root, check=True)
    except ValidationError as exc:
        print(f"VALIDATION ERROR: {exc}")
        return 1

    print("Validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
