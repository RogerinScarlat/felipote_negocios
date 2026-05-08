import flet as ft

def main(page: ft.Page):
    page.title = "Calculadora"
    page.bgcolor = "#000000"
    display=ft.Text(
        value='0',
        size=46,
        color=ft.Colors.WHITE,
        text_align=ft.TextAlign.RIGHT
    )

    expressao= ""

    def clicar(e):
        nonlocal expressao
        tecla = e.control.content.value

        if tecla == "AC":
            expressao = ""
            display.value = "0"
        elif tecla == "=":
            try:
                resultado = eval(expressao.replace("x", "*").replace(",", "."))
                display.value = str(resultado)
                expressao = str(resultado)
            except:
                display.value = "Erro"
                expressao = ""
        else:
            expressao += tecla
            display.value = expressao

        page.update()


    def botao(texto, cor, cor_texto= ft.Colors.WHITE):
        return ft.Container(
            content=ft.Text(texto, size=22, color = cor_texto),
            bgcolor=cor,
            alignment=ft.Alignment.CENTER,
            border_radius=35,
            width=70,
            height=70,
            on_click=clicar,
            ink = True)

    def botao_zero():
        return ft.Container(
            content=ft.Text('0', size=22, color=ft.Colors.WHITE),
            bgcolor='#231e56',
            alignment=ft.Alignment.CENTER_LEFT,
            border_radius=35,
            width=150,
            height=70,
            padding=ft.Padding.only(left=28),
            on_click=clicar,
            ink=True
        )
    conteudo = ft.Column(
        spacing=12,
        controls=[
            ft.Container(content=display,
                         alignment=ft.Alignment.CENTER_RIGHT,
                         padding=20,
                         height=120),
            ft.Row(
                [
                    botao('AC', '#8d99fd', ft.Colors.BLACK),
                    botao('+/-', '#3f36a2'),
                    botao('%', '#3f36a2'),
                    botao('÷', '#3f36a2'),
                ],
                spacing=10,
                alignment=ft.MainAxisAlignment.CENTER),

            ft.Row(
                [
                    botao('7', '#231e56'),
                    botao('8', '#231e56'),
                    botao('9', '#231e56'),
                    botao('x', '#3f36a2'),
                ],
                spacing=10,
                alignment=ft.MainAxisAlignment.CENTER),
            ft.Row(
                [
                    botao('4', '#231e56'),
                    botao('5', '#231e56'),
                    botao('6', '#231e56'),
                    botao('-', '#3f36a2'),
                ],
                spacing=10,
                alignment=ft.MainAxisAlignment.CENTER),
            ft.Row(
                [
                    botao('1', '#231e56'),
                    botao('2', '#231e56'),
                    botao('3', '#231e56'),
                    botao('+', '#3f36a2'),
                ],
                spacing=10,
                alignment=ft.MainAxisAlignment.CENTER),

            ft.Row(
                [
                    botao_zero(),
                    botao(',', '#231e56'),
                    botao('=', '#feafe7'),
                ],
                spacing=10,
                alignment=ft.MainAxisAlignment.CENTER),
        ]
    )
    page.add(
        ft.Container(
            alignment=ft.Alignment.CENTER,
            expand=True,
            content=conteudo
        )
    )

ft.run(main)