import flet as ft

def main(page: ft.Page):
    page.title = "Calculadora IMC"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.CrossAxisAlignment.CENTER
    titulo = ft.Text("Calculadora IMC")
    peso = ft.TextField(hint_text="Peso",
                        width = 220)
    altura = ft.TextField(hint_text="Altura",
                          width = 220)

    def clicar(e):
        p = float(peso.value)
        a = float(altura.value)
        imc = p/(a**2)
        if imc < 18.5:
            msg = "abaixo do peso"
        elif imc < 25:
            msg = "peso normal"
        elif imc < 30:
            msg = "Sobrepeso - atenção!"
        elif imc < 45:
            msg = "obesidade Grau 1 - procure orientação"
        elif imc < 40:
            msg = "obesidade grau 2 - procure orientação"
        else:
            msg = "obesidade grau 3 - procure orientação"
        resultado.value = msg


    btnimc = ft.ElevatedButton("Calcular IMC",
                       on_click = clicar)
    resultado = ft.Text("")




    page.add(titulo, peso, altura,btnimc, resultado)
ft.run(main)