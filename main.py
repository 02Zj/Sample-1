import flet as ft

def main(page: ft.Page):
    page.title = "Engineering Tool"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    
    
    # Adding a simple UI
    page.add(
        ft.Text("Welcome, ZOREN!", size=30, weight="BOLD"),
        ft.ElevatedButton("Calculate SFD", on_click=lambda _: print("Calculating...")),
        ft.Checkbox(label="I agree", value=False),
        ft.Dropdown(options=[ft.dropdown.Option("Red"), ft.dropdown.Option("Blue")]),
        
        ft.Container(
            content=ft.IconButton(
                icon=ft.Icons.HOME,
                icon_size=50
            ),
            alignment=ft.Alignment(x=-1, y=1),
            padding=20
        )
    )


# The 'target' is your main function
ft.app(target=main)


