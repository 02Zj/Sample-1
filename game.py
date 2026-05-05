import flet as ft
from flet import canvas
import random
import asyncio

CELL_SIZE = 20
CANVAS_SIZE = 370  # 👈 single source of truth
GRID_SIZE = CANVAS_SIZE // CELL_SIZE  # 👈 dynamic grid

def main(page: ft.Page):
    page.title = "Snake Game"

    snake = [(5, 5)]
    direction = (1, 0)
    score = 0
    game_over = False

    def spawn_food():
        while True:
            new_food = (
                random.randint(0, GRID_SIZE - 1),
                random.randint(0, GRID_SIZE - 1),
            )
            if new_food not in snake:
                return new_food

    food = spawn_food()

    c = canvas.Canvas(width=CANVAS_SIZE, height=CANVAS_SIZE)

    canvas_box = ft.Container(
        content=c,
        width=CANVAS_SIZE,
        height=CANVAS_SIZE,
        bgcolor=ft.Colors.GREY_900,
        border=ft.border.all(2, ft.Colors.WHITE)
    )

    score_text = ft.Text(f"Score: {score}", size=40, color=ft.Colors.BLACK)

    game_over_text = ft.Text(
        "GAME OVER",
        size=50,
        color=ft.Colors.RED,
        weight=ft.FontWeight.BOLD,
        visible=False
    )

    def draw():
        c.shapes.clear()

        for x, y in snake:
            c.shapes.append(
                canvas.Rect(
                    x * CELL_SIZE,
                    y * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE,
                    paint=ft.Paint(color=ft.Colors.GREEN),
                )
            )

        fx, fy = food
        c.shapes.append(
            canvas.Rect(
                fx * CELL_SIZE,
                fy * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE,
                paint=ft.Paint(color=ft.Colors.RED),
            )
        )

    async def game_loop():
        nonlocal snake, food, score, game_over

        while True:
            if not game_over:
                head_x, head_y = snake[0]
                dx, dy = direction
                new_head = (head_x + dx, head_y + dy)

                # ✅ Boundary now matches canvas border perfectly
                if (
                    new_head[0] < 0 or new_head[0] >= GRID_SIZE or
                    new_head[1] < 0 or new_head[1] >= GRID_SIZE or
                    new_head in snake
                ):
                    game_over = True
                    game_over_text.visible = True
                    page.update()
                    continue

                snake.insert(0, new_head)

                if new_head == food:
                    score += 1
                    score_text.value = f"Score: {score}"
                    food = spawn_food()
                else:
                    snake.pop()

                draw()
                page.update()

            await asyncio.sleep(0.2)

    # Controls
    def go_up(e):
        nonlocal direction
        if direction != (0, 1):
            direction = (0, -1)

    def go_down(e):
        nonlocal direction
        if direction != (0, -1):
            direction = (0, 1)

    def go_left(e):
        nonlocal direction
        if direction != (1, 0):
            direction = (-1, 0)

    def go_right(e):
        nonlocal direction
        if direction != (-1, 0):
            direction = (1, 0)

    def restart(e):
        nonlocal snake, direction, food, score, game_over
        snake = [(5, 5)]
        direction = (1, 0)
        score = 0
        game_over = False
        food = spawn_food()
        score_text.value = "Score: 0"
        game_over_text.visible = False
        draw()
        page.update()

    def control_button(icon, action):
        return ft.Container(
            content=ft.IconButton(
                icon=icon,
                icon_size=50,
                icon_color=ft.Colors.WHITE,
                on_click=action
            ),
            width=80,
            height=80,
            bgcolor=ft.Colors.BLUE,
            border_radius=40,
            alignment=ft.Alignment(0, 0)
        )

    game_area = ft.Stack(
        width=CANVAS_SIZE,
        height=CANVAS_SIZE,
        controls=[
            canvas_box,
            ft.Container(
                content=game_over_text,
                alignment=ft.Alignment(0, 0)
            )
        ]
    )

    controls = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            score_text,
            game_area,

            ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    control_button(ft.Icons.KEYBOARD_ARROW_UP, go_up),

                    ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        controls=[
                            control_button(ft.Icons.KEYBOARD_ARROW_LEFT, go_left),
                            control_button(ft.Icons.KEYBOARD_ARROW_RIGHT, go_right),
                        ]
                    ),

                    control_button(ft.Icons.KEYBOARD_ARROW_DOWN, go_down),
                ]
            ),

            ft.ElevatedButton("Restart", on_click=restart)
        ]
    )

    page.add(controls)

    draw()
    page.run_task(game_loop)

ft.app(target=main)