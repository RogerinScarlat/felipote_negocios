import flet as ft

def main(page: ft.Page):
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    titulo = ft.Text("Hello World!",
                     size = 34)
    container = ft.Container(
        content = titulo,
        alignment = ft.Alignment.CENTER,
        padding = 30
    )
    nome = ft.TextField(hint_text="tamanho do seu pau?",
                        width= 220)
    turma = ft.Dropdown(width = 220,
                        value = "A",
                        options = [ft.DropdownOption(key = "A", text = "Turma A"),
                                   ft.DropdownOption(key = "B", text = "Turma B")])
    senha = ft.TextField(hint_text="insira sua senha",
                         width = 220,
                         password = True,
                         can_reveal_password = True)
    btnCadastro = ft.Button("Cadastrar")
    page.add(container, nome, turma, senha, btnCadastro)

ft.run(main)