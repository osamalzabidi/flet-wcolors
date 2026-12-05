import flet as ft

from flet_wcolors import WColors


def main(page: ft.Page):
    page.title = "Web Colors Example 3 — Palettes"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window.width = 1000
    page.window.height = 700

    base = WColors.INDIGO

    def swatch(color: str) -> ft.Container:
        return ft.Container(
            width=60,
            height=60,
            bgcolor=color,
            border_radius=8,
            alignment=ft.Alignment.CENTER,
            content=ft.Text(
                value=color,
                size=8,
                color=WColors.best_text_color(color),
                text_align=ft.TextAlign.CENTER,
            ),
        )

    def section(label: str, colors: list[str]) -> ft.Column:
        return ft.Column(
            [
                ft.Text(label, weight=ft.FontWeight.BOLD),
                ft.Row([swatch(c) for c in colors], wrap=True),
            ]
        )

    page.add(
        ft.Column(
            [
                section("Base", [WColors.normalize(base)]),
                section("Tints", WColors.tints(base, 5)),
                section("Shades", WColors.shades(base, 5)),
                section("Complementary", [WColors.complementary(base)]),
                section("Triadic", WColors.triadic(base)),
                section("Analogous", WColors.analogous(base, count=5)),
            ],
            spacing=16,
        )
    )


if __name__ == "__main__":
    ft.run(main)
