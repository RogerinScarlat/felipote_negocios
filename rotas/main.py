import asyncio
import flet as ft

def tela_inicio():
    return ft.Container(
    expand=True,
    alignment=ft.Alignment.CENTER,
    content=ft.Column(
    controls=[
        ft.Icon(ft.Icons.HOME, size=60, color=ft.Colors.BLUE),
        ft.Text("Bem-vindo à tela Início!", size=24, weight=ft.FontWeight.BOLD),
        ft.Text("Aqui ficaria o conteúdo principal do app."),
        ],
    alignment = ft.MainAxisAlignment.CENTER,
    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )
def tela_buscar():
    return ft.Container(
    expand=True,
    alignment=ft.Alignment.CENTER,
    content=ft.Column(
    controls=[
        ft.Icon(ft.Icons. SEARCH, size=60, color= ft.Colors.GREEN),
        ft.Text("Tela de Busca", size= 24, weight= ft.FontWeight.BOLD),
        ft.TextField(label="Digite algo para buscar...", width=300),
        ],
    alignment=ft.MainAxisAlignment.CENTER,
    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )

def tela_favoritos():
    return ft. Container(
    expand=True,
    alignment=ft.Alignment.CENTER,
    content=ft.Column(
    controls=[
        ft.Icon(ft.Icons. FAVORITE, size= 60, color= ft.Colors.RED),
        ft.Text("Seus Favoritos", size= 24, weight= ft.FontWeight.BOLD),
        ft.Text("Nenhum favorito ainda "),
        ],
    alignment=ft.MainAxisAlignment.CENTER,
    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )

def tela_perfil():
    return ft.Container(
    expand=True,
    alignment=ft.Alignment.CENTER,
    content=ft.Column(
    controls=[
        ft.Icon(ft.Icons. PERSON, size= 60, color= ft.Colors.PURPLE),
        ft. Text("Meu Perfil", size=24, weight= ft.FontWeight.BOLD),
        ft.Text("Nome: Aluno Flet"),
        ft.Text("Email: aluno@flet.dev"),
        ],
    alignment=ft.MainAxisAlignment.CENTER,
    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )
ROTAS = ["/", "/buscar", "/favoritos", "/perfil"]

def main(page: ft.Page):
    page.title = "app com NavigationBar + Rotas"

    async def ao_mudar_aba(e):
        indice = e.control.selected_index
        await page.push_route(ROTAS[indice])

    nav_bar = ft.NavigationBar(
        selected_index = 0,
        on_change = ao_mudar_aba,
        destinations = [
            ft.NavigationBarDestination(
                icon = ft.Icons.HOME,
                label = "inicio",
            ),
            ft.NavigationBarDestination(
                icon = ft.Icons.SEARCH,
                label = "buscar",
            ),ft.NavigationBarDestination(
                icon = ft.Icons.PERSON_4_OUTLINED,
                selected_icon = ft.Icons.PERSON_4,
                label = "perfil",
            )
        ]
    )

    def ao_mudar_rota(e):
        if page.route in ROTAS:
            nav_bar.selected_index = ROTAS.index(page.route)

        if page.route == "/":
            conteudo = tela_inicio()
        elif page.route == "/buscar":
            conteudo = tela_buscar()
        elif page.route == "/favoritos":
            conteudo = tela_favoritos()
        elif page.route == "/perfil":
            conteudo = tela_perfil()
        else:
            conteudo = ft.Text("Página não encontrada ")

        page.views.clear()
        page.views.append(
            ft.View(
                route = page.route,
                controls = [conteudo],
                navigation_bar = nav_bar,
            )
        )
    page.on_route_change = ao_mudar_rota
    ao_mudar_rota(None)
ft.run(main)