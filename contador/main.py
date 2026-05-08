import flet as ft

def main(page: ft.Page):
    page.title = "Contador"
    page.horizontal_alignment = ft.MainAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.bgcolor = "white"

    input = ft.TextField(value = 0,
                         text_align = ft.TextAlign.CENTER,
                         width = 200)

    def Adicionar():
        input.value = str(int(input.value) + 1)

    def Subtrair():
        input.value = str(int(input.value) - 1)

    page.add(
        ft.Row(
            [
                ft.Container(
                    content = ft.Row(
                        alignment = ft.MainAxisAlignment.CENTER,
                        controls = [
                            ft.IconButton(ft.Icons.REMOVE, on_click=Subtrair),
                            input,
                            ft.IconButton(ft.Icons.ADD, on_click=Adicionar)
                        ],
                        vertical_alignment = ft.MainAxisAlignment.CENTER,
                    ),
                    bgcolor = ft.Colors.WHITE_54,
                    padding = 20
                )

            ]
        )
    )

ft.run(main)