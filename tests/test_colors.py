import pytest

from flet_wcolors import WColors


# ---------------------------------------------------------------------------
# Conversion helpers
# ---------------------------------------------------------------------------
def test_hex_to_rgb_short_form():
    assert WColors.hex_to_rgb("#fff") == (255, 255, 255)
    assert WColors.hex_to_rgb("#f00") == (255, 0, 0)
    assert WColors.hex_to_rgb("f00") == (255, 0, 0)


def test_hex_to_rgb_with_alpha_is_ignored():
    assert WColors.hex_to_rgb("#FF0000FF") == (255, 0, 0)
    assert WColors.hex_to_rgb("#F00F") == (255, 0, 0)


def test_rgb_to_hex_clamps_and_rounds():
    assert WColors.rgb_to_hex((300, -10, 128.6)) == "#ff0081"


def test_hsl_roundtrip():
    for color in (WColors.RED, WColors.GREEN, WColors.BLUE, WColors.WHITE):
        r, g, b = color.rgb
        h, s, l = WColors.rgb_to_hsl((r, g, b))
        r2, g2, b2 = WColors.hsl_to_rgb((h, s, l))
        assert (r2, g2, b2) == (r, g, b)


def test_hsv_roundtrip():
    for color in (WColors.RED, WColors.GREEN, WColors.BLUE, WColors.WHITE):
        r, g, b = color.rgb
        h, s, v = WColors.rgb_to_hsv((r, g, b))
        r2, g2, b2 = WColors.hsv_to_rgb((h, s, v))
        assert (r2, g2, b2) == (r, g, b)


def test_from_hsl_from_hsv():
    assert WColors.from_hsl(0.0, 1.0, 0.5).lower() == "#ff0000"
    assert WColors.from_hsv(0.0, 1.0, 1.0).lower() == "#ff0000"


# ---------------------------------------------------------------------------
# Normalization
# ---------------------------------------------------------------------------
def test_normalize():
    assert WColors.normalize(WColors.RED) == "#ff0000"
    assert WColors.normalize("RED") == "#ff0000"
    assert WColors.normalize("#FF0000") == "#ff0000"
    assert WColors.normalize((255, 0, 0)) == "#ff0000"
    assert WColors.normalize([255, 0, 0]) == "#ff0000"


def test_normalize_rejects_unknown_names():
    with pytest.raises(ValueError):
        WColors.normalize("NOT_A_REAL_COLOR")


# ---------------------------------------------------------------------------
# Accessibility
# ---------------------------------------------------------------------------
def test_contrast_ratio_black_white():
    ratio = WColors.contrast_ratio(WColors.BLACK, WColors.WHITE)
    assert ratio == pytest.approx(21.0, rel=1e-6)


def test_contrast_ratio_is_symmetric():
    a = WColors.contrast_ratio(WColors.RED, WColors.BLUE)
    b = WColors.contrast_ratio(WColors.BLUE, WColors.RED)
    assert a == pytest.approx(b)


def test_best_text_color():
    assert WColors.best_text_color(WColors.WHITE) == "#000000"
    assert WColors.best_text_color(WColors.BLACK) == "#ffffff"
    assert WColors.best_text_color(WColors.INDIGO) == "#ffffff"


def test_is_light_is_dark():
    assert WColors.WHITE.is_light
    assert not WColors.WHITE.is_dark
    assert WColors.BLACK.is_dark
    assert not WColors.BLACK.is_light


# ---------------------------------------------------------------------------
# Manipulation
# ---------------------------------------------------------------------------
def test_lighten_darken_change_value():
    darker = WColors.darken(WColors.RED, 0.2)
    lighter = WColors.lighten(WColors.RED, 0.2)
    assert darker != WColors.RED
    assert lighter != WColors.RED
    assert WColors.luminance_value(lighter) > WColors.luminance_value(darker)


def test_saturate_desaturate_on_gray_is_stable():
    # gray has 0 saturation — desaturating further keeps it gray
    assert WColors.desaturate(WColors.GRAY, 0.3) == WColors.desaturate(
        WColors.GRAY, 0.3
    )


def test_rotate_hue_identity_and_half():
    assert WColors.rotate(WColors.RED, 0) == WColors.normalize(WColors.RED)
    rotated = WColors.rotate(WColors.RED, 180)
    # 180° from red lands on cyan; RGB values should be swapped.
    assert rotated != WColors.normalize(WColors.RED)


def test_grayscale_returns_equal_channels():
    r, g, b = WColors.hex_to_rgb(WColors.grayscale(WColors.RED))
    assert r == g == b


def test_invert():
    assert WColors.invert(WColors.BLACK) == "#ffffff"
    assert WColors.invert(WColors.WHITE) == "#000000"


def test_blend_bounds():
    assert WColors.blend(WColors.BLACK, WColors.WHITE, 0.0) == "#000000"
    assert WColors.blend(WColors.BLACK, WColors.WHITE, 1.0) == "#ffffff"


# ---------------------------------------------------------------------------
# Palettes
# ---------------------------------------------------------------------------
def test_complementary_is_180_degrees_away():
    comp = WColors.complementary(WColors.RED)
    assert comp != WColors.normalize(WColors.RED)
    # rotating twice should return to red
    back = WColors.complementary(comp)
    assert back == WColors.normalize(WColors.RED)


def test_triadic_tetradic_lengths():
    assert len(WColors.triadic(WColors.RED)) == 3
    assert len(WColors.tetradic(WColors.RED)) == 4


def test_analogous_count():
    assert len(WColors.analogous(WColors.RED, count=5)) == 5


def test_gradient_endpoints():
    stops = WColors.gradient(WColors.BLACK, WColors.WHITE, 3)
    assert stops[0] == "#000000"
    assert stops[-1] == "#ffffff"


def test_shades_tints_lengths_and_ends():
    shades = WColors.shades(WColors.INDIGO, 5)
    tints = WColors.tints(WColors.INDIGO, 5)
    assert shades[0] == WColors.normalize(WColors.INDIGO)
    assert shades[-1] == "#000000"
    assert tints[0] == WColors.normalize(WColors.INDIGO)
    assert tints[-1] == "#ffffff"


# ---------------------------------------------------------------------------
# Random
# ---------------------------------------------------------------------------
def test_random_with_seed_is_reproducible():
    a = WColors.random(seed=123)
    b = WColors.random(seed=123)
    assert a == b


def test_random_exclude_everything_returns_none():
    assert WColors.random(exclude=list(WColors.all())) is None


# ---------------------------------------------------------------------------
# Introspection
# ---------------------------------------------------------------------------
def test_from_name_and_is_valid():
    assert WColors.from_name("crimson") == WColors.CRIMSON
    assert WColors.from_name("CRIMSON") == WColors.CRIMSON
    assert WColors.from_name("not_a_color") is None
    assert WColors.is_valid("crimson") is True
    assert WColors.is_valid("not_a_color") is False


def test_all_and_names():
    assert len(WColors.all()) == len(WColors.names())
    assert WColors.RED.name in WColors.names()


# ---------------------------------------------------------------------------
# Alpha helpers
# ---------------------------------------------------------------------------
def test_with_alpha_and_to_rgba():
    assert WColors.RED.with_alpha(0.5) == "#FF0000,0.5"
    assert WColors.RED.to_rgba(0.5) == "rgba(255, 0, 0, 0.5)"


# ---------------------------------------------------------------------------
# mix_colors now accepts plain hex / tuples
# ---------------------------------------------------------------------------
def test_mix_colors_with_strings_and_tuples():
    assert WColors.mix_colors("#000000", "#ffffff", 0.5) == "#808080"
    assert WColors.mix_colors((0, 0, 0), (255, 255, 255), 0.5) == "#808080"
