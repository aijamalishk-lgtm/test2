import flet as ft
from db  import main_db


def main(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.LIGHT

    task_list = ft.Column()
    filter_type = "all"

    def load_tasks():
        task_list.controls.clear()

        for task_id, text, completed in main_db.get_items():

            if filter_type == "active" and completed:
                continue
            if filter_type == "completed" and not completed:
                continue

            def toggle(e, t_id=task_id):
                main_db.toggle_task(t_id, int(e.control.value))
                load_tasks()

            def delete(e, t_id=task_id):
                main_db.delete_task(t_id)
                load_tasks()

            checkbox = ft.Checkbox(value=bool(completed), on_change=toggle)

            task_text = ft.Text(
                text,
                expand=True,
                style=ft.TextStyle(
                    decoration=ft.TextDecoration.LINE_THROUGH
                    if completed else None
                )
            )

            delete_btn = ft.IconButton(icon=ft.Icons.DELETE, on_click=delete)

            row = ft.Row([checkbox, task_text, delete_btn])

            task_list.controls.append(row)

        page.update()

    def add_task(e):
        if input_field.value:
            main_db.add_task(input_field.value)
            input_field.value = ""
            load_tasks()

    input_field = ft.TextField(label="Введите товар", expand=True, on_submit=add_task)
    add_button = ft.ElevatedButton("ADD", on_click=add_task)

    def set_all(e):
        nonlocal filter_type
        filter_type = "all"
        load_tasks()

    def set_active(e):
        nonlocal filter_type
        filter_type = "active"
        load_tasks()

    def set_completed(e):
        nonlocal filter_type
        filter_type = "completed"
        load_tasks()

    filters = ft.Row([
        ft.TextButton("Все", on_click=set_all),
        ft.TextButton("Купленные", on_click=set_completed),
        ft.TextButton("Некупленные", on_click=set_active),
    ])

    page.add(
        ft.Row([input_field, add_button]),
        filters,
        task_list
    )


    'GET_ALL'


if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main)