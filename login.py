import flet as ft

def main(page: ft.Page):
    page.title = "Login System"
    page.window_width = 400
    page.window_height = 600

    # Hardcoded credentials
    USERNAME = "admin"
    PASSWORD = "1234"

    # Inputs
    username = ft.TextField(label="Username", width=250)
    password = ft.TextField(label="Password", password=True, width=250)
    message = ft.Text("", color=ft.Colors.RED)

    # 🔐 Login function
    def login(e):
        if username.value == USERNAME and password.value == PASSWORD:
            show_dashboard()
        else:
            message.value = "Invalid username or password"
            page.update()

    # 📊 Dashboard UI
    def show_dashboard():
        page.clean()
        page.add(
            ft.Container(
                expand=True,
                alignment=ft.Alignment(0, 0),
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Dashboard", size=30, weight=ft.FontWeight.BOLD),
                        ft.Text("Welcome, Admin!"),
                        ft.ElevatedButton("Logout", on_click=logout)
                    ]
                )
            )
        )

    # 🔓 Logout function
    def logout(e):
        page.clean()
        page.add(login_ui)

    # 🔑 Login UI (CENTERED)
    login_ui = ft.Container(
        expand=True,
        alignment=ft.Alignment(0, 0),
        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text("Login", size=30, weight=ft.FontWeight.BOLD),
                username,
                password,
                ft.ElevatedButton("Login", on_click=login),
                message
            ]
        )
    )

    page.add(login_ui)

ft.app(target=main)