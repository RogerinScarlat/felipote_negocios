import flet as ft
import json
import os


def main(page: ft.Page):
    page.title = "Lista de Livros"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    lista_livros = ft.Column()

    def aplicar_filtro(e=None):
        indice = tabs.selected_index
        for linha in lista_livros.controls:
            lido = linha.data
            if indice == 0:
                linha.visible = True
            elif indice == 1:
                linha.visible = not lido
            elif indice == 2:
                linha.visible = lido
        page.update()

    def mostrar_snackbar(mensagem, cor = ft.Colors.GREEN_600):
        page.show_dialog(
            ft.SnackBar(
                content = ft.Text(mensagem, color = ft.Colors.WHITE),
                bgcolor = cor,
                duration = 2000,
            )
        )
    def adicionar(e):
        if campo.value.strip() == "":
            return

        checkbox = ft.Checkbox(label=campo.value)

        linha =ft.Card(
            data = False,
            elevation = 4,
            content = ft.Container(
                data=False,
                content=ft.Row(controls=[checkbox]),
                border=ft.border.all(1, ft.Colors.GREY_300),
                border_radius=8,
                padding=ft.padding.symmetric(horizontal=10, vertical=4),
            )
        )

        def deletar(ev):
            lista_livros.controls.remove(linha)
            page.pop_dialog()
            mostrar_snackbar('Livro Removido', cor = ft.Colors.RED_600)
            page.update()

        btn_deletar = ft.IconButton(
            icon=ft.Icons.DELETE_OUTLINE,
            icon_color=ft.Colors.RED_400,
            on_click=deletar,
        )

        def ao_mudar_checkbox(ev):
            linha.data = checkbox.value
            aplicar_filtro()
            if linha.data ==  True:
                mostrar_snackbar('Livro marcado como lido', 'GREY')
            else:
                mostrar_snackbar("Livro marcado como não lido", "RED")

        checkbox.on_change = ao_mudar_checkbox

        def editar(ev):
            campo_editar = ft.TextField(value=checkbox.label, expand=True)

            def salvar(ev):
                checkbox.label = campo_editar.value
                linha.content = ft.Row(
                    controls=[
                        checkbox,
                        ft.Row(controls=[btn_editar, btn_deletar])
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                )
                page.update()

            btn_salvar = ft.IconButton(icon=ft.Icons.CHECK, on_click=salvar)
            linha.content = ft.Row(
                controls=[campo_editar, btn_salvar],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            )
            page.update()

        btn_editar = ft.IconButton(icon=ft.Icons.EDIT, on_click=editar)

        linha.content = ft.Row(
            controls=[
                checkbox,
                ft.Row(controls=[btn_editar, btn_deletar]),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )
        lista_livros.controls.append(linha)
        mostrar_snackbar("Livro Adicionado!")
        campo.value = ""
        page.update()

    campo = ft.TextField(
        hint_text="Novo livro...",
        expand=True
    )

    btn_add = ft.FloatingActionButton(
        icon=ft.Icons.ADD,
        on_click=adicionar
    )

    tabs = ft.Tabs(
        selected_index=0,
        length=3,
        on_change=aplicar_filtro,
        content=ft.Column(
            controls=[
                ft.TabBar(tabs=[
                    ft.Tab(label="Todos"),
                    ft.Tab(label="Não Lidos"),
                    ft.Tab(label="Lidos"),
                ])
            ]
        )
    )

    page.add(
        ft.Column(
            width=500,
            controls=[
                ft.Row(controls=[campo, btn_add]),
                tabs, lista_livros
            ],
        )
    )


ft.run(main)