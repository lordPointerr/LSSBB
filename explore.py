#!/usr/bin/env python
"""Open the Lean Six Sigma Black Belt knowledge-graph explorer in its own window.

    python explore.py              rebuild if anything changed, then open the explorer
    python explore.py --rebuild    force a full rebuild first
    python explore.py --tab        open in a normal browser tab instead of an app window
    python explore.py --view 3d    start in a given view: map, focus, full or 3d
    python explore.py cpk          open straight at a node (any node id)

On Windows you can also just double-click "Open LSSBB Explorer.bat".
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output" / "index.html"
SOURCES = [ROOT / "content", ROOT / "lssbb_kg", ROOT / "build.py"]


def newest_source() -> float:
    newest = 0.0
    for base in SOURCES:
        files = [base] if base.is_file() else (p for p in base.rglob("*") if p.is_file())
        for p in files:
            if "__pycache__" not in p.parts:
                newest = max(newest, p.stat().st_mtime)
    return newest


def needs_build() -> bool:
    return not OUT.exists() or OUT.stat().st_mtime < newest_source()


def app_browser() -> Path | None:
    """A Chromium browser that supports --app (a window with no tabs or address bar)."""
    candidates: list[Path] = []
    if sys.platform == "win32":
        for env in ("PROGRAMFILES(X86)", "PROGRAMFILES", "LOCALAPPDATA"):
            base = os.environ.get(env)
            if base:
                candidates += [Path(base) / "Microsoft/Edge/Application/msedge.exe",
                               Path(base) / "Google/Chrome/Application/chrome.exe"]
    elif sys.platform == "darwin":
        candidates += [Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
                       Path("/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge")]
    for name in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge", "msedge", "chrome"):
        found = shutil.which(name)
        if found:
            candidates.append(Path(found))
    return next((c for c in candidates if c.exists()), None)


def open_explorer(tab: bool = False, view: str | None = None, node: str | None = None) -> None:
    url = OUT.as_uri()
    if view:
        url += f"?view={view}"
    if node:
        url += f"#{node}"
    exe = None if tab else app_browser()
    if exe:
        try:
            subprocess.Popen([str(exe), f"--app={url}", "--start-maximized"],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"opened the explorer in an app window ({exe.stem})")
            return
        except OSError:
            pass
    webbrowser.open(url)
    print(f"opened {url}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Open the LSSBB knowledge-graph explorer.")
    ap.add_argument("node", nargs="?", help="node id to open at, e.g. cpk")
    ap.add_argument("--rebuild", action="store_true", help="force a full rebuild first")
    ap.add_argument("--tab", action="store_true", help="open in a browser tab instead of an app window")
    ap.add_argument("--view", choices=["map", "focus", "full", "3d"], help="view to start in")
    args = ap.parse_args(argv)

    if args.rebuild or needs_build():
        print("building the explorer (about 30 s; only needed after changes)…")
        sys.path.insert(0, str(ROOT))
        import build  # noqa: E402

        code = build.main(["--no-open"])
        if code:
            print("build failed - see the messages above", file=sys.stderr)
            return code
    open_explorer(tab=args.tab, view=args.view, node=args.node)
    return 0


if __name__ == "__main__":
    sys.exit(main())
