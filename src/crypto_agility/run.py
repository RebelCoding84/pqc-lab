from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import yaml

from .runner import run_profile
from .schema import load_profile


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Functional profile check with mocks or the optional liboqs provider."
    )
    parser.add_argument("--profile", required=True, help="Path to the YAML profile.")
    parser.add_argument("--out", help="Optional output path for the JSON report.")
    args = parser.parse_args(argv)

    out = Path(args.out) if args.out else None
    try:
        if out is not None and out.exists():
            raise FileExistsError(f"Refusing to overwrite {out}")
        profile = load_profile(args.profile)
        report = run_profile(profile)
        payload = _to_json(report)
        if out is not None:
            out.parent.mkdir(parents=True, exist_ok=True)
            with out.open("x", encoding="utf-8") as stream:
                stream.write(payload + "\n")
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(f"fatal: {exc}", file=sys.stderr)
        return 1

    print(payload)
    return int(report["failure_count"] > 0 or report["success_count"] != report["iterations"])


def _to_json(report: dict[str, Any]) -> str:
    return json.dumps(report, sort_keys=True, indent=2)


if __name__ == "__main__":
    raise SystemExit(main())
