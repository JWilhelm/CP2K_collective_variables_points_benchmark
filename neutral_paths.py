#!/usr/bin/env python3
"""Replaces the cluster account name and the scratch path in all files of this folder by "user" and "/scratch/...".

Usage: python3 neutral_paths.py <account name> <name of the folder below /scratch>
CP2K prints both in the header and at the end of every output; nothing else is changed. Run it on the unpacked
output folders, before they are packed into outputs_<build>.tar.xz.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    account, scratch_folder = sys.argv[1:3]
    # CP2K breaks long paths at column 80: the rest follows on the next lines, indented and without any other text
    scratch_path = re.compile(rb"/scratch/" + re.escape(scratch_folder.encode())
                              + rb"\S*(?:\n(?: CP2K\|)? {20,}\S+(?=\n))*")
    n_changed = 0
    for folder, subfolders, files in os.walk(HERE):
        subfolders[:] = [name for name in subfolders if name != ".git"]
        for name in files:
            path = os.path.join(folder, name)
            with open(path, "rb") as handle:
                content = handle.read()
            neutral = scratch_path.sub(b"/scratch/...", content).replace(account.encode(), b"user")
            if neutral != content:
                with open(path, "wb") as handle:
                    handle.write(neutral)
                n_changed += 1
    print(f"{n_changed} files changed")


if __name__ == "__main__":
    main()
