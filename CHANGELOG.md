# Changelog

All notable changes to **flet-wcolors** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com),
and this project adheres to [Semantic Versioning](https://semver.org).

## v2.0.0

### Added
- `WColors.normalize()` — accept any supported color input and return
  a normalized `#rrggbb` string.
- WCAG helpers: `WColors.relative_luminance()`,
  `WColors.contrast_ratio()`, `WColors.best_text_color()`.
- `WColors.is_light` / `WColors.is_dark` properties.
- Full HSL/HSV conversions: `rgb_to_hsl`, `hsl_to_rgb`, `rgb_to_hsv`,
  `hsv_to_rgb` — plus `WColors.from_hsl`, `WColors.from_hsv`
  and the `WColors.hsl` / `WColors.hsv` properties.
- Color manipulation: `lighten`, `darken`, `saturate`, `desaturate`,
  `rotate`, `grayscale`, `invert`, `blend`.
- Palette generation: `complementary`, `triadic`, `tetradic`,
  `analogous`, `gradient`, `shades`, `tints`.
- Introspection helpers: `WColors.all()`, `WColors.names()`,
  `WColors.from_name()`, `WColors.is_valid()`.
- Instance helpers: `WColors.with_alpha()` and `WColors.to_rgba()`.
- Optional `seed` argument for `WColors.random()` for reproducible
  selections.

### Changed
- `hex_to_rgb` now supports short-form `#RGB` / `#RGBA` and safely
  ignores an alpha component in `#RRGGBBAA`.
- `rgb_to_hex` clamps out-of-range channel values to `[0, 255]`.
- `mix_colors` now accepts raw hex strings and `(r, g, b)` tuples
  consistently (it previously assumed the input exposed a `.rgb`).
- `luminance_value` now gracefully handles arbitrary inputs and returns
  `0.0` instead of raising on unknown names.

### Fixed
- `luminance_value` no longer raises `AttributeError` when a color name
  is not present in `WColors`.
- `mix_colors` no longer raises `AttributeError` when the caller passes
  a plain hex string.

## v1.1.2

- Added: `rgb_to_hex`, `mix_colors`, `mix_dark`, `mix_light` methods

## v1.1.0

- Changed: `WColors.luminance` has been renamed to `WColors.luminance_value`
- Added: `WColors.rgb` property value.
- Added: `WColors.luminance` property value.
- Added: `WColors + opacity` to add opacity to the color value.

## v1.0.2

- Changed: `WColors.luminance_color` method now accepts only `ColorValue|WColors` and returns `str`
- Fixed: `WColors.luminance` when entering an `Enum` value
- Fixed: `WColors.luminance` 'is not a valid color' error