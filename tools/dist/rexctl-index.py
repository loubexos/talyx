#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Write the release index a fork's rexctl reads in place of fluxer.dev.

It needs checksums.txt and rexctl-release.json in the current folder.
"""

import json
import sys

TARGETS = [
    ("linux", "amd64", "tar.gz"),
    ("linux", "arm64", "tar.gz"),
    ("darwin", "amd64", "tar.gz"),
    ("darwin", "arm64", "tar.gz"),
    ("windows", "amd64", "zip"),
    ("windows", "arm64", "zip"),
]


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: rexctl-index.py OWNER/REPO VERSION")
    repo, version = sys.argv[1:]
    base = f"https://github.com/{repo}/releases/download/fluxer-release@{version}"
    with open("checksums.txt", encoding="utf-8") as file:
        sums = {name.lstrip("*"): digest for digest, name in (line.split() for line in file if line.strip())}

    def asset(system, arch, name):
        if name not in sums:
            sys.exit(f"checksums.txt has no {name}")
        return {"os": system, "arch": arch, "url": f"{base}/{name}", "sha256": sums[name]}

    with open("rexctl-release.json", encoding="utf-8") as file:
        index = {"version": version, **json.load(file)}
    index["assets"] = [asset(system, arch, f"rexctl_{version}_{system}_{arch}.{ext}") for system, arch, ext in TARGETS]
    index["dist"] = [asset("linux", arch, f"fluxer-{version}-linux-{arch}.tar.zst") for arch in ("amd64", "arm64")]
    with open("rexctl-index.json", "w", encoding="utf-8") as file:
        json.dump(index, file, indent=2)
        file.write("\n")


if __name__ == "__main__":
    main()
