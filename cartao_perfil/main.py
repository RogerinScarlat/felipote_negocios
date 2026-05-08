import flet as ft

texto_ref = ft.Ref[ft.Text]()
campo_ref = ft.Ref[ft.TextField]()

def main(page: ft.Page):
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    def alterar_texto(e):
        texto_ref.current.value = campo_ref.current.value
        campo_ref.current.value = ""
        page.update()

    cont = ft.Container(
        width=500,
        height=350,
        padding=20,
        bgcolor="#89CFF0",
        border=ft.border.all(5, "#22b8cf"),

        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text("👤", size=40),
                ft.Text("Vini Cria", size=20, weight="bold"),
                ft.Text("Tec. Desenvolvimento Sistemas", size=12),
                ft.Text("📘 Estudando Fret", ref=texto_ref, italic=True),

                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.TextField(
                            ref=campo_ref,
                            width=220
                        ),
                        ft.ElevatedButton(
                            "Atualizar",
                            on_click=alterar_texto
                        )
                    ]
                )
            ]
        )
    )

    page.add(cont)

ft.app(main)
