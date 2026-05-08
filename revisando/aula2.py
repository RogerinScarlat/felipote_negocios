import flet as ft

def main(page: ft.Page):
    Coluna = ft.Column(
        alignment = ft.MainAxisAlignment.CENTER,
        horizontal_alignment = ft.CrossAxisAlignment.CENTER,
        controls = [
            ft.Container(width = 100,
                         height = 100,
                         bgcolor = "red"),
            ft.Container(width = 100,
                         height = 100,
                         bgcolor = "green")
        ]

    )
    page.add(Coluna)
ft.run(main)