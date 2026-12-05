import flet as ft

from flet_wcolors import WColors


def main(page: ft.Page):
    page.title = "flet-wcolors · Advanced Showcase"
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO
    page.window.width = 1150
    page.window.height = 950
    page.bgcolor = WColors.WHITE_SMOKE

    # Helpers
    def card(title: str, subtitle: str, content: ft.Control) -> ft.Container:
        return ft.Container(
            content=ft.Column(
                [
                    ft.Text(
                        title, size=18, weight=ft.FontWeight.BOLD, color=WColors.INDIGO
                    ),
                    ft.Text(subtitle, size=12, color=WColors.GRAY),
                    ft.Divider(height=1, color=WColors.GRAY_CLOUD),
                    content,
                ],
                spacing=10,
            ),
            padding=20,
            bgcolor=WColors.WHITE,
            border_radius=12,
            border=ft.Border.all(1, WColors.GRAY_CLOUD),
            margin=ft.Margin.only(bottom=16),
        )

    def tiny_swatch(
        color: str, w: int = 50, h: int = 50, label: str | None = None
    ) -> ft.Container:
        txt = label if label is not None else color
        return ft.Container(
            width=w,
            height=h,
            bgcolor=color,
            border_radius=6,
            alignment=ft.Alignment.CENTER,
            content=ft.Text(
                str(txt)[:10],
                size=8,
                color=WColors.best_text_color(color),
                text_align="center",
            ),
        )

    # Header
    header = ft.Container(
        content=ft.Column(
            [
                ft.Text(
                    "flet-wcolors · Showcase",
                    size=30,
                    weight=ft.FontWeight.BOLD,
                    color=WColors.INDIGO,
                ),
                ft.Text(
                    "Named colors, palettes, accessibility, manipulation, "
                    "and conversions — all in one place.",
                    size=13,
                    color=WColors.SLATE,
                ),
            ],
            spacing=2,
        ),
        margin=ft.Margin.only(bottom=20),
    )

    # 1 · Random
    rand_display = ft.Container(
        width=130,
        height=130,
        bgcolor=WColors.INDIGO,
        border_radius=16,
        alignment=ft.Alignment.CENTER,
    )
    rand_info = ft.Text("", size=11, color=WColors.SLATE)
    seed_field = ft.TextField(
        label="Seed", width=110, value="", hint_text="e.g. 42", dense=True
    )

    def _show_random(c: WColors) -> None:
        rand_display.bgcolor = c.value
        rand_display.content = ft.Text(
            c.name,
            color=WColors.best_text_color(c.value),
            size=10,
            weight=ft.FontWeight.BOLD,
            text_align="center",
        )
        rand_info.value = f"{c.value}  ·  HSL: {tuple(round(x, 3) for x in c.hsl)}"
        page.update()

    def do_random(e=None):
        _show_random(WColors.random())

    def do_seeded_random(e=None):
        try:
            s = int(seed_field.value) if seed_field.value else None
        except ValueError:
            s = None
        _show_random(WColors.random(seed=s))

    sec_random = card(
        "1 · Random Color",
        "Pick a random color, or use a seed to make the result reproducible.",
        ft.Row(
            [
                rand_display,
                ft.Column(
                    [
                        ft.Row(
                            [
                                ft.Button("Random", on_click=do_random),
                                seed_field,
                                ft.Button("Seeded", on_click=do_seeded_random),
                            ],
                            spacing=8,
                        ),
                        rand_info,
                    ],
                    spacing=10,
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
            ],
            spacing=24,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )

    # 2 · Accessibility
    a11y_bg = ft.Container(
        width=140,
        height=70,
        bgcolor=WColors.INDIGO,
        border_radius=10,
        alignment=ft.Alignment.CENTER,
        content=ft.Text("Sample text", color=WColors.WHITE, weight=ft.FontWeight.BOLD),
    )
    a11y_vs_white = ft.Text("", size=11)
    a11y_vs_black = ft.Text("", size=11)
    a11y_best = ft.Text("", size=11, weight=ft.FontWeight.BOLD)

    def update_a11y(color_hex: str):
        best = WColors.best_text_color(color_hex)
        a11y_bg.bgcolor = color_hex
        a11y_bg.content = ft.Text("Sample text", color=best, weight=ft.FontWeight.BOLD)
        a11y_vs_white.value = (
            f"Contrast vs WHITE: "
            f"{WColors.contrast_ratio(color_hex, WColors.WHITE):.2f}"
        )
        a11y_vs_black.value = (
            f"Contrast vs BLACK: "
            f"{WColors.contrast_ratio(color_hex, WColors.BLACK):.2f}"
        )
        a11y_best.value = f"Best text color: {best}"
        page.update()

    a11y_dd = ft.Dropdown(
        label="Background",
        width=240,
        value="INDIGO",
        options=[ft.dropdown.Option(n) for n in WColors.names()[:150]],
        on_select=lambda e: update_a11y(WColors.from_name(e.control.value).value),
    )

    sec_a11y = card(
        "2 · Accessibility",
        "WCAG contrast ratios and automatic best-text-color selection.",
        ft.Row(
            [
                a11y_dd,
                a11y_bg,
                ft.Column([a11y_vs_white, a11y_vs_black, a11y_best], spacing=2),
            ],
            spacing=24,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )

    # 3 · Manipulation
    manip_row = ft.Row(spacing=8, wrap=True)

    def update_manip(color_hex: str):
        results = {
            "base": color_hex,
            "lighten": WColors.lighten(color_hex, 0.15),
            "darken": WColors.darken(color_hex, 0.15),
            "saturate": WColors.saturate(color_hex, 0.2),
            "desaturate": WColors.desaturate(color_hex, 0.2),
            "rotate 45°": WColors.rotate(color_hex, 45),
            "rotate 180°": WColors.rotate(color_hex, 180),
            "grayscale": WColors.grayscale(color_hex),
            "invert": WColors.invert(color_hex),
        }
        manip_row.controls = [
            ft.Column(
                [
                    tiny_swatch(v, w=70, h=70),
                    ft.Text(k, size=9, color=WColors.SLATE),
                ],
                spacing=4,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
            for k, v in results.items()
        ]
        page.update()

    manip_dd = ft.Dropdown(
        label="Base color",
        width=240,
        value="CORNFLOWER_BLUE",
        options=[ft.dropdown.Option(n) for n in WColors.names()[:150]],
        on_select=lambda e: update_manip(WColors.from_name(e.control.value).value),
    )

    sec_manip = card(
        "3 · Manipulation",
        "Adjust lightness, saturation, hue, and more.",
        ft.Column([manip_dd, manip_row], spacing=12),
    )

    # 4 · Palettes
    palette_rows = ft.Column(spacing=6)

    def palette_row(label: str, colors: list[str]) -> ft.Row:
        return ft.Row(
            [
                ft.Text(label, width=140, size=11, color=WColors.SLATE),
                *[tiny_swatch(c) for c in colors],
            ],
            spacing=6,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

    def update_palette(color_hex: str):
        palette_rows.controls = [
            palette_row("Complementary", [WColors.complementary(color_hex)]),
            palette_row("Triadic", WColors.triadic(color_hex)),
            palette_row("Tetradic", WColors.tetradic(color_hex)),
            palette_row("Analogous (5)", WColors.analogous(color_hex, count=5)),
            palette_row("Tints (5)", WColors.tints(color_hex, 5)),
            palette_row("Shades (5)", WColors.shades(color_hex, 5)),
        ]
        page.update()

    palette_dd = ft.Dropdown(
        label="Base color",
        width=240,
        value="AMBER",
        options=[ft.dropdown.Option(n) for n in WColors.names()[:150]],
        on_select=lambda e: update_palette(WColors.from_name(e.control.value).value),
    )

    sec_palette = card(
        "4 · Palettes",
        "Color harmonies generated from a single seed color.",
        ft.Column([palette_dd, palette_rows], spacing=12),
    )

    # 5 · Gradient
    gradient_row = ft.Row(spacing=2)

    def update_gradient(e=None):
        try:
            steps = max(2, int(steps_field.value or 8))
        except ValueError:
            steps = 8
        start = WColors.from_name(start_dd.value) or WColors.RED
        end = WColors.from_name(end_dd.value) or WColors.BLUE
        stops = WColors.gradient(start, end, steps)
        gradient_row.controls = [
            ft.Container(
                expand=True,
                height=60,
                bgcolor=c,
                border_radius=4,
                alignment=ft.Alignment.CENTER,
                content=ft.Text(c, size=7, color=WColors.best_text_color(c)),
            )
            for c in stops
        ]
        page.update()

    start_dd = ft.Dropdown(
        label="Start",
        width=140,
        value="RED",
        options=[ft.dropdown.Option(n) for n in WColors.names()[:120]],
        on_select=update_gradient,
    )
    end_dd = ft.Dropdown(
        label="End",
        width=140,
        value="BLUE",
        options=[ft.dropdown.Option(n) for n in WColors.names()[:120]],
        on_select=update_gradient,
    )
    steps_field = ft.TextField(
        label="Steps", width=90, value="8", on_submit=update_gradient
    )

    sec_gradient = card(
        "5 · Gradient Builder",
        "Interpolate any two colors into N evenly spaced stops.",
        ft.Column(
            [
                ft.Row(
                    [
                        start_dd,
                        end_dd,
                        steps_field,
                        ft.Button("Build", on_click=update_gradient),
                    ],
                    spacing=8,
                ),
                gradient_row,
            ],
            spacing=12,
        ),
    )

    # 6 · Conversions
    conv_swatch = ft.Container(
        width=110, height=110, bgcolor=WColors.TEAL, border_radius=12
    )
    conv_hex = ft.Text("", font_family="monospace", size=12)
    conv_rgb = ft.Text("", font_family="monospace", size=12)
    conv_hsl = ft.Text("", font_family="monospace", size=12)
    conv_hsv = ft.Text("", font_family="monospace", size=12)
    conv_rgba = ft.Text("", font_family="monospace", size=12)

    def update_conv(color_hex: str):
        c = WColors.normalize(color_hex)
        r, g, b = WColors.hex_to_rgb(c)
        h, s, l = WColors.rgb_to_hsl((r, g, b))
        h2, s2, v2 = WColors.rgb_to_hsv((r, g, b))
        conv_swatch.bgcolor = c
        conv_hex.value = f"HEX  →  {c.upper()}"
        conv_rgb.value = f"RGB  →  ({r}, {g}, {b})"
        conv_hsl.value = f"HSL  →  ({h:.3f}, {s:.3f}, {l:.3f})"
        conv_hsv.value = f"HSV  →  ({h2:.3f}, {s2:.3f}, {v2:.3f})"
        conv_rgba.value = f"CSS  →  rgba({r}, {g}, {b}, 0.8)"
        page.update()

    conv_dd = ft.Dropdown(
        label="Color",
        width=240,
        value="TEAL",
        options=[ft.dropdown.Option(n) for n in WColors.names()[:150]],
        on_select=lambda e: update_conv(WColors.from_name(e.control.value).value),
    )

    sec_conv = card(
        "6 · Conversions",
        "HEX ↔ RGB ↔ HSL ↔ HSV, ready for CSS or Flet.",
        ft.Row(
            [
                conv_dd,
                conv_swatch,
                ft.Column(
                    [conv_hex, conv_rgb, conv_hsl, conv_hsv, conv_rgba],
                    spacing=2,
                ),
            ],
            spacing=24,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )

    # 7 · Mix & Blend
    mix_row = ft.Row(spacing=8, wrap=True)

    def _mix_block(color: str, label: str) -> ft.Column:
        return ft.Column(
            [
                ft.Container(
                    width=80,
                    height=80,
                    bgcolor=color,
                    border_radius=8,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Text(
                        color, size=7, color=WColors.best_text_color(color)
                    ),
                ),
                ft.Text(label, size=9, color=WColors.SLATE),
            ],
            spacing=4,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

    def update_mix(color_hex: str):
        with_white = WColors.mix_colors(color_hex, WColors.WHITE, 0.7)
        with_black = WColors.mix_colors(color_hex, WColors.BLACK, 0.7)
        blended = WColors.blend(color_hex, WColors.WHITE, 0.5)
        mix_row.controls = [
            _mix_block(color_hex, "base"),
            _mix_block(with_white, "mix 70% white"),
            _mix_block(with_black, "mix 70% black"),
            _mix_block(blended, "blend 50% white"),
        ]
        page.update()

    mix_dd = ft.Dropdown(
        label="Base color",
        width=240,
        value="CRIMSON",
        options=[ft.dropdown.Option(n) for n in WColors.names()[:150]],
        on_select=lambda e: update_mix(WColors.from_name(e.control.value).value),
    )

    sec_mix = card(
        "7 · Mix & Blend",
        "Combine colors with mix_colors and alpha blending.",
        ft.Column([mix_dd, mix_row], spacing=12),
    )

    # 8 · Browse
    browse_search = ft.TextField(label="Search colors", width=300, dense=True)
    browse_grid = ft.Row(spacing=4, wrap=True)

    def refresh_browse(e=None):
        q = (browse_search.value or "").lower()
        items = [(n, WColors[n]) for n in WColors.names() if q in n.lower()][:150]
        browse_grid.controls = [
            ft.Container(
                width=60,
                height=60,
                bgcolor=c.value,
                border_radius=6,
                alignment=ft.Alignment.CENTER,
                content=ft.Text(
                    n,
                    size=7,
                    color=WColors.best_text_color(c.value),
                    text_align="center",
                ),
            )
            for n, c in items
        ]
        page.update()

    browse_search.on_change = refresh_browse

    sec_browse = card(
        "8 · Browse",
        "Search all named colors — try 'red', 'sky', 'neon'…",
        ft.Column([browse_search, browse_grid], spacing=12),
    )

    # Assemble
    page.add(
        header,
        sec_random,
        sec_a11y,
        sec_manip,
        sec_palette,
        sec_gradient,
        sec_conv,
        sec_mix,
        sec_browse,
    )

    # Initialize
    do_random()
    update_a11y(WColors.INDIGO.value)
    update_manip(WColors.CORNFLOWER_BLUE.value)
    update_palette(WColors.AMBER.value)
    update_gradient()
    update_conv(WColors.TEAL.value)
    update_mix(WColors.CRIMSON.value)
    refresh_browse()


if __name__ == "__main__":
    ft.run(main)
