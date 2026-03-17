import flet as ft

def main(page: ft.Page):
    # definindo propriedades da janela
    page.title = 'Calculadora'
    page.bgcolor = ft.Colors.BLACK
    page.window.width = 290
    page.window.height = 325
    page.window.resizable = False
    page.window.maximizable = False

    # variável que recebe as operações
    resultado = ft.Text(value = "0", color = ft.Colors.WHITE, size = 20)

    # função para que os botões sejam disparados
    def Select(self,e):
        resultado.value = '1'

    # criando classes para os botões da calculadora
    @ft.control
    class CalcButton(ft.Button):
        expand: int = 1
        on_click: Select
    
    @ft.control
    class DigitButton(CalcButton):
        bgcolor: ft.Colors = ft.Colors.WHITE_24
        color: ft.Colors = ft.Colors.WHITE
    
    @ft.control
    class ActionButton(CalcButton):
        bgcolor: ft.Colors = ft.Colors.ORANGE
        color: ft.Colors = ft.Colors.WHITE
    
    @ft.control
    class ExtraActionButton(CalcButton):
        bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
        color: ft.Colors = ft.Colors.BLACK

    # adicionando todos os botôes à tela
    page.add(
        # display onde os números e operações aparecem
        ft.Row(controls = [resultado], alignment = ft.MainAxisAlignment.END),

        # organizando os botões em linhas diferentes
        ft.Row(controls = [
            ExtraActionButton(content = 'C'),
            ExtraActionButton(content = '+/-', expand = 2),
            ExtraActionButton(content = '/'),
        ]),

        ft.Row(controls = [
            DigitButton(content = '7'),
            DigitButton(content = '8'),
            DigitButton(content = '9'),
            ActionButton(content = 'x'),
        ]),

        ft.Row(controls = [
            DigitButton(content = '4'),
            DigitButton(content = '5'),
            DigitButton(content = '6'),
            ActionButton(content = '-'),
        ]),

        ft.Row(controls = [
            DigitButton(content = '1'),
            DigitButton(content = '2'),
            DigitButton(content = '3'),
            ActionButton(content = '+'),
        ]),

        ft.Row(controls = [
            DigitButton(content = '0', expand = 2),
            DigitButton(content = ','),
            ActionButton(content = '='),
        ])
    )

ft.run(main)