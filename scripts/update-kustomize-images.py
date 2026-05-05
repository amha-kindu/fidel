from __future__ import annotations

import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
IMAGE_MAP = {
    "api": "ghcr.io/amha-kindu/fidel-api",
    "inference": "ghcr.io/amha-kindu/fidel-inference",
    "webui": "ghcr.io/amha-kindu/fidel-webui",
}


def overlay_path(name: str) -> Path:
    path = ROOT / "k8s" / "overlays" / name / "kustomization.yaml"
    if not path.exists():
        raise SystemExit(f"Unknown overlay '{name}': {path} does not exist.")
    return path


def parse_images(lines: list[str]) -> dict[str, dict[str, int | str]]:
    in_images = False
    current_name: str | None = None
    parsed: dict[str, dict[str, int | str]] = {}

    for index, raw_line in enumerate(lines):
        line = raw_line.rstrip("\n")
        stripped = line.strip()

        if not in_images:
            if line == "images:":
                in_images = True
            continue

        if line and not line.startswith("  "):
            break

        if stripped.startswith("- name:"):
            current_name = stripped.split(":", 1)[1].strip()
            parsed.setdefault(current_name, {})
            parsed[current_name]["name_line"] = index
            continue

        if current_name is None:
            continue

        if stripped.startswith("digest:"):
            parsed[current_name]["digest_line"] = index
            parsed[current_name]["digest"] = stripped.split(":", 1)[1].strip()

    return parsed


def load_overlay(overlay: str) -> tuple[Path, list[str], dict[str, dict[str, int | str]]]:
    path = overlay_path(overlay)
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    parsed = parse_images(lines)
    missing = [image for image in IMAGE_MAP.values() if image not in parsed]
    if missing:
        raise SystemExit(f"Overlay '{overlay}' is missing image blocks: {', '.join(missing)}")
    return path, lines, parsed


def save_overlay(path: Path, lines: list[str]) -> None:
    path.write_text("".join(lines), encoding="utf-8")


def set_digests(overlay: str, assignments: list[str]) -> None:
    path, lines, parsed = load_overlay(overlay)
    updates: dict[str, str] = {}

    for assignment in assignments:
        if "=" not in assignment:
            raise SystemExit(f"Invalid assignment '{assignment}'. Expected <image>=<digest>.")
        image_key, digest = assignment.split("=", 1)
        image_name = IMAGE_MAP.get(image_key)
        if image_name is None:
            supported = ", ".join(sorted(IMAGE_MAP))
            raise SystemExit(f"Unsupported image '{image_key}'. Supported values: {supported}")
        if not digest.startswith("sha256:"):
            raise SystemExit(f"Invalid digest for '{image_key}': {digest}")
        updates[image_name] = digest

    for image_name, digest in updates.items():
        digest_line = parsed[image_name].get("digest_line")
        if not isinstance(digest_line, int):
            raise SystemExit(f"Overlay '{overlay}' image '{image_name}' is missing a digest line.")
        lines[digest_line] = f"    digest: {digest}\n"

    save_overlay(path, lines)


def export_digests(overlay: str, output_format: str) -> None:
    _, _, parsed = load_overlay(overlay)
    records = {
        key.upper() + "_DIGEST": parsed[name]["digest"]
        for key, name in IMAGE_MAP.items()
    }

    if output_format == "github":
        for key, value in records.items():
            print(f"{key}={value}")
        return

    for key, value in records.items():
        print(f"{key.lower()}={value}")


def copy_digests(source: str, target: str) -> None:
    _, _, parsed = load_overlay(source)
    assignments = [
        f"{key}={parsed[name]['digest']}"
        for key, name in IMAGE_MAP.items()
    ]
    set_digests(target, assignments)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Update immutable image digests inside Kustomize overlays."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    set_parser = subparsers.add_parser("set", help="Set one or more image digests in an overlay.")
    set_parser.add_argument("overlay", help="Overlay name, for example: staging or prod.")
    set_parser.add_argument(
        "assignments",
        nargs="+",
        help="Assignments in the form api=sha256:..., inference=sha256:..., webui=sha256:...",
    )

    copy_parser = subparsers.add_parser("copy", help="Copy image digests from one overlay to another.")
    copy_parser.add_argument("source", help="Source overlay.")
    copy_parser.add_argument("target", help="Target overlay.")

    export_parser = subparsers.add_parser("export", help="Print the current digests for an overlay.")
    export_parser.add_argument("overlay", help="Overlay name, for example: staging or prod.")
    export_parser.add_argument(
        "--format",
        choices=("env", "github"),
        default="env",
        help="Output format.",
    )

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "set":
        set_digests(args.overlay, args.assignments)
    elif args.command == "copy":
        copy_digests(args.source, args.target)
    else:
        export_digests(args.overlay, args.format)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
