import flet as ft
import flet_gnav_bar as fgb

def main(page: ft.Page):
    page.title = "Flet GNavBar example"
    
    home_color = "#4CAF50"
    search_color = "#2196F3"
    settings_color = "#FF9800"

    home_btn = fgb.FletGNavBarButton("Home", "home", color=home_color)
    search_btn = fgb.FletGNavBarButton("Search", "search", color=search_color)
    settings_btn = fgb.FletGNavBarButton("Settings", "tools", color=settings_color)

    home_container = ft.Container(content=ft.Text("Home"), bgcolor=home_color, padding=20)
    search_container = ft.Container(content=ft.Text("Search"), bgcolor=search_color, padding=20)
    settings_container = ft.Container(content=ft.Text("Settings"), bgcolor=settings_color, padding=20)

    search_container.visible = False
    settings_container.visible = False

    content_column = ft.Column([home_container, search_container, settings_container])

    bar = fgb.FletGNavBar(
        tabs=[home_btn, search_btn, settings_btn]
    )

    def update_containers(_):
        home_container.visible = bar.selected_index == 0
        search_container.visible = bar.selected_index == 1
        settings_container.visible = bar.selected_index == 2
        page.update()

    bar.on_change = update_containers

    # Column with space-between to push nav bar to bottom
    page.add(
        ft.Column(
            [content_column, bar],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            expand=True
        )
    )

ft.app(main)
