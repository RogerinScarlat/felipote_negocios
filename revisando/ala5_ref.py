import flet as ft

texto_ref = ft.Ref [ft.Text] ()
def main(page: ft.Page):
    def alterar_texto(e):
        texto_ref.current.value = 'Alterado!'
        page.update() # re-renderiza a tela
        page.add(
        ft.Column(controls=[
        ft.Text('Texto inicial', ref=texto_ref),
        ft.ElevatedButton(
        Alterar,
        on_click=alterar_texto
        ])
    )
ft.run(main)