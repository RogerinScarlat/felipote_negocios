import flet as ft

def main(page: ft.Page):
    page.add(
        ft.Container(
            alignment = ft.Alignment.CENTER,
            expand = True,
            content = ft.Column(
                alignment = ft.MainAxisAlignment.CENTER,
                horizontal_alignment = ft.CrossAxisAlignment.CENTER,
                controls = [
                    ft.Text('Centralizado')
                ]
            )
        )
    )

ft.run(main)