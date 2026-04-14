import flet as ft

def main(page: ft.Page):
    page.title = "FLEXOLABEL"
    page.theme_mode = ft.ThemeMode.DARK
    page.window_width = 400  # Tamaño tipo celular
    page.window_height = 650

    def calcular(e):
        try:
            # Fórmula: Ancho * Largo * Colores * 0.04 * 1.18
            res = float(ancho.value) * float(largo.value) * int(colores.value) * 0.04 * 1.18
            resultado.value = f"TOTAL: $ {res:,.2f}"
            resultado.color = "yellow"
        except:
            resultado.value = "Datos inválidos"
            resultado.color = "red"
        page.update()

    ancho = ft.TextField(label="Ancho (cm)", keyboard_type="number")
    largo = ft.TextField(label="Largo (cm)", keyboard_type="number")
    colores = ft.TextField(label="Colores", keyboard_type="number")
    resultado = ft.Text("$ 0.00", size=30, weight="bold")

    page.add(
        ft.Text("COTIZADOR MÓVIL", size=25, weight="bold", color="blue"),
        ancho, largo, colores,
        ft.ElevatedButton("CALCULAR", on_click=calcular, width=200),
        resultado
    )

# Esto abre el navegador automáticamente
ft.app(target=main, view=ft.AppView.WEB_BROWSER, host="0.0.0.0", port=8550)