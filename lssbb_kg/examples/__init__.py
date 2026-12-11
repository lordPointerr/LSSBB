"""Computed worked examples.

Content files embed `{{example:<key>}}`. At build time the matching function
below is executed: it runs the real calculation (numpy / scipy / statsmodels),
draws any figures with matplotlib, and returns Markdown + figures. Every number
shown in a worked example is therefore produced by code, never typed by hand,
and you can change a dataset and rebuild to see the effect.
"""
from __future__ import annotations

import importlib
import pkgutil
import traceback
from dataclasses import dataclass, field
from typing import Callable


@dataclass
class Figure:
    svg: str
    caption: str = ""


@dataclass
class ExampleResult:
    title: str
    parts: list = field(default_factory=list)  # Markdown strings and Figure objects

    def md(self, text: str) -> "ExampleResult":
        self.parts.append(text)
        return self

    def fig(self, figure: Figure) -> "ExampleResult":
        self.parts.append(figure)
        return self


REGISTRY: dict[str, tuple[str, Callable[[], ExampleResult]]] = {}
_CACHE: dict[str, ExampleResult] = {}
_LOADED = False


def example(key: str, title: str):
    """Decorator registering a worked-example function under `key`."""

    def decorate(fn: Callable[[], ExampleResult]):
        if key in REGISTRY:
            raise ValueError(f"duplicate example key '{key}'")
        REGISTRY[key] = (title, fn)
        return fn

    return decorate


def load_all() -> None:
    global _LOADED
    if _LOADED:
        return
    for mod in pkgutil.iter_modules(__path__):
        if not mod.name.startswith("_"):
            importlib.import_module(f"{__name__}.{mod.name}")
    _LOADED = True


def run(key: str) -> ExampleResult:
    """Execute (once) and return the example registered under `key`."""
    load_all()
    if key in _CACHE:
        return _CACHE[key]
    if key not in REGISTRY:
        raise KeyError(key)
    title, fn = REGISTRY[key]
    try:
        result = fn()
    except Exception:  # keep the build going; show the failure in the page
        result = ExampleResult(title, ["**This computed example failed to run:**\n\n```text\n" + traceback.format_exc() + "\n```"])
    if not result.title:
        result.title = title
    _CACHE[key] = result
    return result
