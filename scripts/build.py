#!/usr/bin/env python3
"""Generate app-specific themes from palettes/*.json."""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PALETTES_DIR = ROOT / "palettes"


def t3code_colors(p: dict) -> dict[str, str]:
    n, a, s = p["neutral"], p["accent"], p["semantic"]
    overrides = p.get("overrides", {}).get("t3code", {})

    colors = {
        "accent": a["primary"],
        "accentForeground": a["on"],
        "accentSurface": n["bgRaised"],
        "accentSurfaceForeground": n["fg"],
        "border": n["border"],
        "canvas": n["bgBase"],
        "chrome": n["bgBase"],
        "codeBackground": n["bgSurface"],
        "codeForeground": n["fg"],
        "error": s["error"],
        "errorForeground": s["errorForeground"],
        "errorSurface": s["errorSurface"],
        "focus": a["primary"],
        "iconMuted": n["fgMuted"],
        "input": n["input"],
        "messageAction": a["primary"],
        "messageActionForeground": a["on"],
        "messageActionHover": a["hover"],
        "messageForeground": n["fg"],
        "messageSurface": n["bgRaised"],
        "muted": n["bgSurface"],
        "mutedForeground": n["fgMuted"],
        "placeholder": n["fgMuted"],
        "searchMatchActiveBackground": s["searchActiveBg"],
        "searchMatchActiveForeground": s["searchActiveFg"],
        "searchMatchBackground": s["searchBg"],
        "searchMatchForeground": s["searchFg"],
        "secondary": n["bgSurface"],
        "secondaryForeground": n["fg"],
        "secondaryLabel": n["fgMuted"],
        "sidebar": n["bgDeep"],
        "sidebarBorder": n["borderSubtle"],
        "sidebarControlSurface": n["bgHover"],
        "sidebarForeground": n["fg"],
        "sidebarMutedForeground": n["fgSubtle"],
        "sidebarRowActive": n["bgSurface"],
        "sidebarRowHover": n["bgHover"],
        "sidebarRowSelected": n["bgSelected"],
        "surface": n["bgSurface"],
        "surfaceOverlay": n["bgRaised"],
        "surfaceRaised": n["bgRaised"],
        "terminalBackground": n["bgBase"],
        "terminalCursor": s["cursor"],
        "terminalForeground": n["fg"],
        "terminalScrollbar": n["scrollbar"],
        "terminalScrollbarHover": n["scrollbarHover"],
        "terminalSelection": s["selectionBg"],
        "text": n["fg"],
        "textMuted": n["fgMuted"],
        "toolbar": n["bgBase"],
        "toolbarBorder": n["border"],
        "toolbarControl": n["bgSurface"],
        "toolbarControlForeground": n["fg"],
        "toolbarControlHover": n["bgRaised"],
        "toolbarForeground": n["fg"],
        "update": s["info"],
        "updateForeground": s["infoForeground"],
        "updateSurface": s["infoSurface"],
        "warning": s["warning"],
        "warningForeground": s["warningForeground"],
        "warningSurface": s["warningSurface"],
    }
    colors.update(overrides.get("colors", {}))
    return colors


def build_t3code_groups(palettes: list[dict]) -> list[tuple[Path, str]]:
    """Group palettes by meta.family into a single T3 Code theme with light/dark variants."""
    groups: dict[str, list[dict]] = defaultdict(list)
    for p in palettes:
        m = p["meta"]
        groups[m.get("family") or m["id"]].append(p)

    outputs: list[tuple[Path, str]] = []
    for group_id, members in groups.items():
        by_appearance = {p["meta"]["appearance"]: p for p in members}
        primary = by_appearance.get("dark") or members[0]
        primary_app = primary["meta"]["appearance"]
        other_app = "light" if primary_app == "dark" else "dark"

        doc: dict = {
            "version": 1,
            "name": primary["meta"].get("familyName", primary["meta"]["name"])
            if len(members) > 1
            else primary["meta"]["name"],
            "appearance": primary_app,
            "canvas": primary["neutral"]["bgBase"],
            "accent": primary["accent"]["primary"],
            "colors": t3code_colors(primary),
        }

        if other_app in by_appearance:
            doc["variants"] = {other_app: t3code_colors(by_appearance[other_app])}

        css_parts: list[str] = []
        for p in members:
            css = p.get("overrides", {}).get("t3code", {}).get("css")
            if css and css not in css_parts:
                css_parts.append(css)
        if css_parts:
            doc["css"] = "\n".join(css_parts)

        outputs.append((ROOT / "t3code" / f"{group_id}.json", json.dumps(doc, indent=2) + "\n"))
    return outputs


def build_vicinae(p: dict) -> tuple[Path, str]:
    m, n, a, ansi = p["meta"], p["neutral"], p["accent"], p["ansi"]
    overrides = p.get("overrides", {}).get("vicinae", {})
    icon_line = f'icon = "{overrides["icon"]}"\n' if overrides.get("icon") else ""

    content = (
        f"# {m['name']} - {m['description']}\n"
        f"\n"
        f"[meta]\n"
        f"version = 1\n"
        f'name = "{m["name"]}"\n'
        f'description = "{m["description"]}"\n'
        f'variant = "{m["appearance"]}"\n'
        f"{icon_line}"
        f"\n"
        f"[colors.core]\n"
        f'background = "{n["bgBase"]}"\n'
        f'foreground = "{n["fg"]}"\n'
        f'secondary_background = "{n["bgDeep"]}"\n'
        f'border = "{n["border"]}"\n'
        f'accent = "{a["primary"]}"\n'
        f"\n"
        f"[colors.accents]\n"
        f'blue = "{ansi["blue"]}"\n'
        f'green = "{ansi["green"]}"\n'
        f'magenta = "{ansi["magenta"]}"\n'
        f'orange = "{ansi["orange"]}"\n'
        f'purple = "{ansi["brightMagenta"]}"\n'
        f'red = "{ansi["red"]}"\n'
        f'yellow = "{ansi["yellow"]}"\n'
        f'cyan = "{ansi["cyan"]}"\n'
        f"\n"
        f"[colors.list.item.selection]\n"
        f'background = "{n["bgSurface"]}"\n'
        f'secondary_background = "{n["bgRaised"]}"\n'
        f"\n"
        f"[colors.grid.item]\n"
        f'background = "{n["bgSurface"]}"\n'
    )
    return ROOT / "vicinae" / f"{m['id']}.toml", content


def build_ghostty(p: dict) -> tuple[Path, str]:
    m, n, ansi, s = p["meta"], p["neutral"], p["ansi"], p["semantic"]
    ansi_order = [
        "black",
        "red",
        "green",
        "yellow",
        "blue",
        "magenta",
        "cyan",
        "white",
        "brightBlack",
        "brightRed",
        "brightGreen",
        "brightYellow",
        "brightBlue",
        "brightMagenta",
        "brightCyan",
        "brightWhite",
    ]
    lines = [f"palette = {i}={ansi[key]}" for i, key in enumerate(ansi_order)]
    lines.extend(
        [
            f"background = {n['bgBase']}",
            f"foreground = {n['fg']}",
            f"cursor-color = {s['cursor']}",
            f"cursor-text = {s['cursorText']}",
            f"selection-background = {s['selectionBg']}",
            f"selection-foreground = {s['selectionFg']}",
        ]
    )
    return ROOT / "ghostty" / m["name"], "\n".join(lines) + "\n"


def main() -> None:
    palette_paths = sorted(PALETTES_DIR.glob("*.json"))
    if not palette_paths:
        raise SystemExit("No palettes found in palettes/")

    palettes = [json.loads(path.read_text(encoding="utf-8")) for path in palette_paths]

    outputs: list[tuple[Path, str]] = []
    outputs.extend(build_t3code_groups(palettes))
    for p in palettes:
        outputs.append(build_vicinae(p))
        outputs.append(build_ghostty(p))

    for out_path, content in outputs:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(content, encoding="utf-8")
        print(f"wrote {out_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
