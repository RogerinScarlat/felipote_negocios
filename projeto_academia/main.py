import flet as ft

lista_treinos = ft.Column()


def main(page: ft.Page):
    page.title = "Diario de Treinos"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.bgcolor = ft.Colors.ORANGE_50

    def mostrar_snackbar(mensagem, cor=ft.Colors.GREEN_600):
        page.show_dialog(
            ft.SnackBar(
                content=ft.Text(mensagem, color=ft.Colors.WHITE),
                bgcolor=cor,
                duration=2000,
            )
        )

    tab_bar = ft.TabBar(
        tabs=[
            ft.Tab(label="Todos"),
            ft.Tab(label="Pendente"),
            ft.Tab(label="Concluido"),
        ],
    )

    tabs = ft.Tabs(
        selected_index=0,
        length=3,
        content=ft.Column(
            controls=[
                tab_bar,
            ]
        ),
    )

    def aplicar_filtro(e=None):
        indice = tabs.selected_index
        for linha in lista_treinos.controls:
            concluido = linha.data.get("concluido", False) if isinstance(linha.data, dict) else False
            if indice == 0:
                linha.visible = True
            elif indice == 1:
                linha.visible = not concluido
            elif indice == 2:
                linha.visible = concluido
        page.update()

    tabs.on_change = aplicar_filtro

    def adicionar(e):
        if campo.value.strip() == "" or campo_series.value.strip() == "":
            mostrar_snackbar("Preencha todos os campos!", cor=ft.Colors.RED_400)
            return

        nome_exercicio = campo.value.strip()
        series_reps = campo_series.value.strip()

        checkbox = ft.Checkbox(label="Concluido")

        linha = ft.Card(
            data={"exercicio": nome_exercicio, "series": series_reps, "concluido": False},
            elevation=4,
        )

        def mostrar_detalhes(ev):
            dados = ev.control.data

            def fechar(ev2):
                page.pop_dialog()

            dialogo_detalhes = ft.AlertDialog(
                modal=True,
                title=ft.Text("Detalhes do Exercicio", weight=ft.FontWeight.BOLD),
                content=ft.Column(
                    tight=True,
                    controls=[
                        ft.Row(controls=[
                            ft.Icon(ft.Icons.FITNESS_CENTER, color=ft.Colors.ORANGE_700),
                            ft.Text(dados["exercicio"], size=16, weight=ft.FontWeight.W_600),
                        ]),
                        ft.Text(f"Series/Reps: {dados['series']}", size=14, color=ft.Colors.GREY_700),
                    ]
                ),
                actions=[
                    ft.TextButton("Fechar", on_click=fechar),
                ],
            )
            page.show_dialog(dialogo_detalhes)

        def ao_mudar_checkbox(ev):
            linha.data["concluido"] = checkbox.value
            aplicar_filtro()
            if checkbox.value:
                mostrar_snackbar("Exercicio concluido!")
            else:
                mostrar_snackbar("Marcado como pendente!", cor=ft.Colors.ORANGE_600)

        checkbox.on_change = ao_mudar_checkbox

        def abrir_confirmacao(ev):
            def deletar(ev2):
                page.pop_dialog()
                lista_treinos.controls.remove(linha)
                mostrar_snackbar("Exercicio removido!", cor=ft.Colors.RED_400)
                page.update()

            def cancelar(ev2):
                page.pop_dialog()

            dialogo_confirmar = ft.AlertDialog(
                modal=True,
                title=ft.Text("Remover Exercicio"),
                content=ft.Text(f'Tem certeza que deseja remover "{nome_exercicio}"?'),
                actions=[
                    ft.TextButton("Cancelar", on_click=cancelar),
                    ft.TextButton(
                        "Remover",
                        on_click=deletar,
                        style=ft.ButtonStyle(color=ft.Colors.RED_400),
                    ),
                ],
            )
            page.show_dialog(dialogo_confirmar)

        btn_deletar = ft.IconButton(
            icon=ft.Icons.DELETE_OUTLINE,
            icon_color=ft.Colors.RED_400,
            on_click=abrir_confirmacao,
            tooltip="Remover exercicio",
        )

        conteudo_card = ft.GestureDetector(
            data={"exercicio": nome_exercicio, "series": series_reps, "concluido": False},
            on_tap=mostrar_detalhes,
            content=ft.Container(
                padding=ft.padding.symmetric(horizontal=12, vertical=8),
                content=ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Row(
                            controls=[
                                ft.Icon(ft.Icons.FITNESS_CENTER, color=ft.Colors.ORANGE_700, size=28),
                                ft.Column(
                                    tight=True,
                                    spacing=2,
                                    controls=[
                                        ft.Text(nome_exercicio, weight=ft.FontWeight.W_600, size=15),
                                        ft.Text(series_reps, color=ft.Colors.GREY_600, size=13),
                                    ],
                                ),
                            ],
                            spacing=12,
                        ),
                        ft.Row(
                            controls=[checkbox, btn_deletar],
                            spacing=0,
                        ),
                    ],
                ),
            ),
        )

        linha.content = conteudo_card
        lista_treinos.controls.append(linha)
        mostrar_snackbar("Exercicio registrado!")
        campo.value = ""
        campo_series.value = ""
        aplicar_filtro()

    campo = ft.TextField(hint_text="Exercicio...", expand=True)
    campo_series = ft.TextField(hint_text="Series/Reps", width=140)
    btn_add = ft.FloatingActionButton(icon=ft.Icons.ADD, on_click=adicionar)

    page.add(
        ft.Column(
            width=520,
            controls=[
                ft.Text("Diario de Treinos", size=22, weight=ft.FontWeight.BOLD, color=ft.Colors.ORANGE_800),
                ft.Row(controls=[campo, campo_series, btn_add]),
                tabs,
                lista_treinos,
            ],
        )
    )


ft.run(main)