# Web Colors v2.0.0

A friendly, dependency-free color toolkit for [Flet](https://flet.dev) that makes your code clearer by using **named** colors instead of raw hex values. It also ships with the manipulation and accessibility helpers you reach for every day: palette generation, WCAG contrast checks, alpha blending, HSL/HSV conversion, and more.

## Features

- **Color management** — hundreds of named colors, always one attribute away.
- **Readable code** — `WColors.AMARANTH` beats `"#E52B50"`.
- **Color math** — lighten, darken, saturate, rotate, invert, blend, and mix.
- **Palettes** — complementary, triadic, tetradic, analogous, gradients, shades, tints.
- **Accessibility** — WCAG contrast ratio and best-text-color helpers so your UI stays legible on any background.
- **Conversions** — hex ↔ RGB ↔ HSL ↔ HSV.
- **Zero runtime dependencies** — `flet` is only needed when you're actually building a UI.

## Installation

Install from GitHub:

```bash
pip install git+https://github.com/osamalzabidi/flet-wcolors.git
```

Install from PyPi:
```bash
pip install flet-wcolors
```

## Basic usage

```python
import flet as ft
from flet_wcolors import WColors


def main(page: ft.Page):
    page.title = "Web Colors Example"

    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window.width = 800
    page.window.height = 600

    page.add(
        ft.Container(
            width=400,
            height=400,
            bgcolor=WColors.AMARANTH,
            alignment=ft.Alignment.CENTER,
            border_radius=8,
            content=ft.Text(value="AMARANTH"),
        )
    )


ft.run(main)
```

## Output of above code

![Example 2](media/example_2.png)

## Advanced usage

### Accessibility

```python
from flet_wcolors import WColors

bg = WColors.INDIGO

# Accurate WCAG contrast ratio (1.0 – 21.0)
print(WColors.contrast_ratio(bg, WColors.WHITE))   # e.g. 8.3

# Automatically pick black or white for best readability
text = WColors.best_text_color(bg)                 # "#ffffff"

print(bg.is_dark)                                  # True
print(WColors.SNOW.is_light)                       # True
```

### Manipulation

```python
from flet_wcolors import WColors

base = WColors.CORNFLOWER_BLUE

print(WColors.lighten(base, 0.15))      # lighter
print(WColors.darken(base, 0.15))       # darker
print(WColors.saturate(base, 0.2))      # more vivid
print(WColors.desaturate(base, 0.2))    # muted
print(WColors.rotate(base, 45))         # hue-shifted
print(WColors.grayscale(base))          # monochrome
print(WColors.invert(base))             # RGB-inverted
print(WColors.blend(base, WColors.WHITE, 0.4))
```

### Palettes

```python
from flet_wcolors import WColors

print(WColors.complementary(WColors.RED))
print(WColors.triadic(WColors.RED))             # [red, green, blue-ish]
print(WColors.tetradic(WColors.RED))            # four evenly spaced hues
print(WColors.analogous(WColors.RED, count=5))  # neighbors around red

print(WColors.gradient(WColors.RED, WColors.BLUE, 5))
print(WColors.shades(WColors.INDIGO, 5))        # darker → darker
print(WColors.tints(WColors.INDIGO, 5))         # lighter → lighter
```

### Conversions

```python
from flet_wcolors import WColors

r, g, b = WColors.RED.rgb
h, s, l = WColors.RED.hsl              # all in [0.0, 1.0]
h, s, v = WColors.RED.hsv              # all in [0.0, 1.0]

# Build a color from HSL/HSV components
hex_from_hsl = WColors.from_hsl(0.5, 1.0, 0.5)   # "#00ffff"
hex_from_hsv = WColors.from_hsv(0.5, 1.0, 1.0)   # "#00ffff"

# Normalize whatever you have into "#rrggbb"
WColors.normalize("RED")                 # "#ff0000"
WColors.normalize((255, 0, 0))           # "#ff0000"
WColors.normalize("#f00")                # "#ff0000"
```

### Alpha & Flet integration

```python
from flet_wcolors import WColors

# Flet can render "#RRGGBB,opacity"
bg = WColors.CRIMSON.with_alpha(0.8)
bg = WColors.CRIMSON + 0.8            # same thing

# … or an rgba() CSS string
css = WColors.CRIMSON.to_rgba(0.8)    # "rgba(220, 20, 60, 0.8)"
```

### Reproducible random

```python
from flet_wcolors import WColors

first = WColors.random(seed=42)
second = WColors.random(seed=42)
assert first == second
```

### Introspection

```python
from flet_wcolors import WColors

print(len(WColors.all()))          # every color
print(WColors.names()[:5])         # ['RED', 'CHERRY_RED', ...]

WColors.from_name("crimson")       # WColors.CRIMSON
WColors.is_valid("crimson")        # True
WColors.is_valid("nope")           # False
```

## Contributing

Pull requests and suggestions are welcome! Open an issue first to discuss any major changes.

## License

Apache-2.0 — see [`LICENSE`](LICENSE).