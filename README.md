# themes

Personal cross-app color theme collection generated from canonical palettes in [`palettes/`](./palettes/).

## Themes

- **Neutral Dark** ([`palettes/neutral-dark.json`](./palettes/neutral-dark.json)) — Pure neutral off-black (`#0e0e0e` / `#0b0b0b`) dark theme with `#346bf1` blue accent.
- **Neutral Light** ([`palettes/neutral-light.json`](./palettes/neutral-light.json)) — Pure neutral off-white (`#f7f7f7` / `#efefef`) light theme with `#2557d6` blue accent.

## Supported Apps

| App | Output directory | Install location |
| :--- | :--- | :--- |
| **T3 Code** | [`t3code/`](./t3code/) | `~/.t3/userdata/themes/` |
| **Vicinae** | [`vicinae/`](./vicinae/) | `~/.local/share/vicinae/themes/` |
| **Ghostty** | [`ghostty/`](./ghostty/) | `~/.config/ghostty/themes/` |

## Usage

### Build all themes from palettes

```bash
python3 scripts/build.py
```

### Install locally

```bash
./scripts/install.sh
```

Then select the theme in each app:
- **T3 Code:** Settings → Appearance → **Neutral** (includes both dark and light variants in `t3code/neutral.json`)
- **Vicinae:** Settings → Theme → **Neutral Dark** (`neutral-dark`) / **Neutral Light** (`neutral-light`)
- **Ghostty:** `theme = dark:Neutral Dark,light:Neutral Light` in `~/.config/ghostty/config.ghostty`

## Adding a new theme

1. Add `palettes/<theme-id>.json` following [`palettes/neutral-dark.json`](./palettes/neutral-dark.json).
2. Run `python3 scripts/build.py` to generate files for every app.
3. Run `./scripts/install.sh` to install locally.
