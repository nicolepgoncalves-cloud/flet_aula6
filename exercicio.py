import flet as ft

def main(page: ft.Page):
    def clicou(e):
        page.add(
            ft.Text(f"Clicou no container: {e.control.content}")
    )
        
    def passou (e):
        page.add(
            ft.Text("Você passou pelo Gato silêncio, diga oi para o Gato silêncio")
        ),
        if (e.control.bgcolor == "lightblue"):
            e.control.bgcolor = "green" 
        else:
            e.control.bgcolor = "lightblue"

    page.title = "Aula 6 - Container"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.ADAPTIVE

    
    page.add(
        ft.Container(
            content=ft.Text(
             "Container do Gato lingua.",
            color="#e4e89e",
            weight="bold"
            ),
            bgcolor="lightblue",
            padding=20,
            margin=15,
            border=ft.Border.all(8, ft.Colors.BLUE),
            border_radius=10,
            width=200,
            height=200,
            on_click=clicou,
            on_hover=passou,
            image=ft.DecorationImage(
                src="imagens/gatolingua.jpg",
                fit=ft.BoxFit.COVER
            )
        )
    )

    page.add(
        ft.Container(
            content=ft.Text(
             "Container do Gato silêncio, ele gosta de caixas.",
            color="#e4e89e",
            weight="bold"
            ),
            bgcolor="lightblue",
            padding=20,
            margin=15,
            border=ft.Border.all(8, ft.Colors.PINK),
            border_radius=10,
            width=200,
            height=200,
            on_click=clicou,
            on_hover=passou,
            image=ft.DecorationImage(
                src="imagens/gatosilencio.jpg",
                fit=ft.BoxFit.COVER
            )
        )
    )

ft.run(main)