import flet as ft
from flet import ControlState


def main(page: ft.Page):
    page.add(
        ft.Container(
            width = 200,
            height = 200,
            bgcolor = "blue",
            alignment = ft.Alignment.CENTER,
            content = ft.Text("Centralizado")
        )
    )

ft.run(main)