import flet as ft

def main(page: ft.Page):
     rowzim = ft.Row(
        alignment = ft.MainAxisAlignment.CENTER,
        vertical_alignment = ft.CrossAxisAlignment.CENTER,
        controls = [
            ft.Container(width=100,
                         height=100,
                         bgcolor="red"),
            ft.Container(width=100,
                         height=100,
                         bgcolor="green")
        ]

     )
     page.add(rowzim)

ft.run(main)