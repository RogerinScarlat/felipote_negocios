import flet as ft

def main(page: ft.Page):
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.bgcolor = ft.Colors.BLACK
    titulo = ft.Text("Login",
                     size = 34)
    container = ft.Container(
        content = titulo,
        alignment = ft.Alignment.CENTER,
        padding = 30,


    )
    nome = ft.TextField(hint_text="Digite seu usuario",
                        width= 220)

    senha = ft.TextField(hint_text="Digite sua senha",
                         width = 220,
                         password = True,
                         can_reveal_password = True)
    btnLogin = ft.Button("Entrar")
    page.add(container, nome, senha, btnLogin)

ft.run(main)