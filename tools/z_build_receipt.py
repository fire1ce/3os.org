#!/usr/bin/env python3
"""Write one deterministic source and site-tree Z receipt for 3os.org."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path


def git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), *args], check=True, capture_output=True, text=True
    ).stdout.strip()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def tree(root: Path) -> tuple[list[dict[str, object]], str]:
    files = []
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        relative = path.relative_to(root).as_posix()
        files.append({"path": relative, "bytes": path.stat().st_size, "sha256": sha256(path)})
    encoded = json.dumps(files, sort_keys=True, separators=(",", ":")).encode()
    return files, hashlib.sha256(b"3os:site-tree\0" + encoded).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", type=Path, default=Path.cwd())
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--plugin-repository", default="github.com/fire1ce/mkdocs-embed-external-markdown")
    parser.add_argument("--plugin-commit", required=True)
    parser.add_argument("--plugin-version", required=True)
    parser.add_argument("--plugin-artifact-sha256", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    repository = args.repository.resolve()
    site = args.site.resolve()
    if not site.is_dir():
        raise SystemExit("site directory is absent")
    commit = git(repository, "rev-parse", "HEAD")
    committed_at = datetime.fromisoformat(git(repository, "show", "-s", "--format=%cI", commit))
    z = committed_at.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    files, site_root = tree(site)
    body = {
        "kind": "3os-native-build-z-tuple",
        "source": {
            "repository": "github.com/fire1ce/3os.org",
            "z": z,
            "commit": commit,
            "tree": git(repository, "rev-parse", f"{commit}^{{tree}}"),
        },
        "plugin": {
            "repository": args.plugin_repository,
            "commit": args.plugin_commit,
            "native_version": args.plugin_version,
            "artifact_sha256": args.plugin_artifact_sha256,
        },
        "site": {"files": files, "tree_root": site_root},
        "effect": None,
    }
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":")).encode()
    result = {**body, "receipt_root": hashlib.sha256(b"3os:native-build-z-tuple\0" + encoded).hexdigest()}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
