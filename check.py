#!/usr/bin/env python3
"""Checks that the index, the packages and the sources of this repository agree.

    python check.py                    # this repository on its own
    python check.py --mitmora ../Mitmora   # and with the plugins in a checkout of Mitmora
    python check.py --base origin/main     # and that no published package was changed

Mitmora offers an update only when the version in the index is higher than the installed one.
A change under the same version never reaches anyone, so it counts as an error here.
"""

import argparse
import hashlib
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOWNLOADS = "https://raw.githubusercontent.com/nomukii/Mitmora-Plugins/main/packages/"
PACKAGE = re.compile(r"(?P<folder>[a-z0-9-]+)-(?P<version>\d+\.\d+\.\d+)\.mitmora-plugin")


def text(data):
    """File contents without the line endings a checkout may have added."""
    return data.replace(b"\r\n", b"\n")


def tree(folder):
    """The files of a plugin folder by their path."""
    files = (path for path in folder.rglob("*") if path.is_file())
    return {path.relative_to(folder).as_posix(): text(path.read_bytes()) for path in files}


def archive(path):
    with zipfile.ZipFile(path) as package:
        return {name: text(package.read(name)) for name in package.namelist()}


def differences(ours, theirs):
    return sorted(name for name in ours.keys() | theirs.keys() if ours.get(name) != theirs.get(name))


def number(version):
    return tuple(int(part) for part in version.split("."))


def check_entry(entry, folder, version, package):
    """Yields what is wrong with one entry of the index and the files it stands for."""
    source = tree(ROOT / "source" / folder)
    if "plugin.json" not in source:
        yield f"source/{folder} has no plugin.json"
        return
    plugin = json.loads(source["plugin.json"])
    author = plugin.get("author")
    expected = {
        "id": plugin["id"],
        "version": plugin["version"],
        "name": plugin["name"],
        "description": plugin.get("description"),
        "author": author.get("name") if isinstance(author, dict) else author,
        "permissions": plugin.get("permissions") or None,
        "sha256": hashlib.sha256(package.read_bytes()).hexdigest(),
    }
    for field, value in expected.items():
        if (entry.get(field) or None) != value:
            yield f"index has {field} {entry.get(field)!r} instead of {value!r}"
    if entry["apiVersion"].removesuffix(".0") != plugin["compatibility"]["apiVersion"].removesuffix(".0"):
        yield f"index has apiVersion {entry['apiVersion']!r}"
    if version != plugin["version"]:
        yield f"{package.name} holds version {plugin['version']}"
    for name in differences(archive(package), source):
        yield f"{name} is not the same in the package and in source/{folder}"


def check_mitmora(official, published):
    """Yields plugins whose published version is not what Mitmora has under that version."""
    for folder in sorted(path for path in official.iterdir() if (path / "plugin.json").is_file()):
        files = tree(folder)
        version = json.loads(files["plugin.json"])["version"]
        current = published.get(folder.name)
        if current is None or number(version) > number(current):
            print(f"note: {folder.name} {version} is not published yet (now {current})")
        elif version != current:
            yield f"{folder.name}: {current} is published, but Mitmora has {version}"
        else:
            for name in differences(tree(ROOT / "source" / folder.name), files):
                yield f"{folder.name} {version}: {name} differs from Mitmora; raise the version"


def changed_packages(base):
    git = ["git", "diff", "--name-only", "--diff-filter=MTR", f"{base}...HEAD", "--", "packages"]
    return subprocess.run(git, cwd=ROOT, check=True, capture_output=True, text=True).stdout.split()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--mitmora", type=Path, help="a checkout of nomukii/Mitmora")
    parser.add_argument("--base", help="the published commit or branch")
    options = parser.parse_args()

    problems, published = [], {}
    for entry in json.loads((ROOT / "index.json").read_bytes())["plugins"]:
        match = PACKAGE.fullmatch(entry["downloadUrl"].removeprefix(DOWNLOADS))
        package = ROOT / "packages" / (match[0] if match else "")
        if not match or not package.is_file():
            problems.append(f"{entry['id']}: no package at {entry['downloadUrl']}")
            continue
        folder, version = match["folder"], match["version"]
        if folder in published:
            problems.append(f"{folder} is in the index twice")
        published[folder] = version
        problems += (f"{folder}: {problem}" for problem in check_entry(entry, folder, version, package))
        if f"(packages/{match[0]}?raw=true)" not in (ROOT / "README.md").read_text(encoding="utf-8"):
            problems.append(f"{folder}: README.md does not link to {match[0]}")
    for folder in sorted((ROOT / "source").iterdir()):
        if folder.name not in published:
            problems.append(f"source/{folder.name} is not in the index")
    if options.mitmora:
        problems += check_mitmora(options.mitmora / "plugins" / "official", published)
    if options.base:
        problems += (f"{path} was published already" for path in changed_packages(options.base))

    for problem in problems:
        print(f"error: {problem}")
    print(f"{len(published)} plugins, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
