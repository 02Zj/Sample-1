import flet as ft

def main(page: ft.Page):
    page.title = "Engineering Tool"
    page.theme_mode = ft.ThemeMode.LIGHT

    result_text = ft.Text("")

    def calculate_sfd(e):
        result_text.value = "SFD calculation started..."
        page.update()

    page.add(
        ft.Stack(
            expand=True,
            controls=[
                # Main content
                ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Welcome, ZOREN!", size=30, weight=ft.FontWeight.BOLD),
                        ft.ElevatedButton("Calculate SFD", on_click=calculate_sfd),
                        result_text,
                        ft.Checkbox(label="I agree"),
                        ft.Dropdown(
                            width=150,  # important for clickability
                            options=[
                                ft.dropdown.Option("Red"),
                                ft.dropdown.Option("Blue")
                            ],
                        ),
                    ],
                ),

                # Bottom-left HOME icon
                ft.Container(
                    content=ft.IconButton(
                        icon=ft.Icons.HOME,
                        icon_color=ft.Colors.SECONDARY,
                        icon_size=70,
                    ),
                    left=10,
                    bottom=10
                ),
                ft.Container(
                    content=ft.IconButton(
                        icon=ft.Icons.CIRCLE,
                        icon_color=ft.Colors.SECONDARY,
                        icon_size=70,
                    ),
                    left=140,
                    bottom=10
                ),
            ]
        )
              
    )


    

ft.app(target=main)