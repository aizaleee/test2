import flet as ft
from db import main_db

def main(page: ft.Page):
    page.title = 'List of groceries'
    page.theme_mode = ft.ThemeMode.LIGHT

    grocery_list = ft.Column(spacing=20)
    filter_type = 'all' 

    def load_task():
        grocery_list.controls.clear()

        for grocery_id, grocery, quantity, done in main_db.get_grocery(filter_type=filter_type):
            grocery_list.controls.append(
                view_tasks(grocery_id=grocery_id, quantity=quantity, grocery=grocery, done=done)
            )

            page.update()
    
    def view_tasks(grocery_id, grocery, quantity, done=None):
        grocery_window = ft.TextField(value=grocery, read_only=True, expand=True)
        quantity_text = ft.Text(value=f"x{quantity}")

        checkbox = ft.Checkbox(value=bool(done), on_change=lambda e:toogle_task(grocery_id=grocery_id, done_deal=e.control.value))
        

        def delete_chosen(_):
            main_db.delete_grocery(grocery_id=grocery_id)
            print('deleted successfully')
            load_task()
            page.update()

        delete_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=delete_chosen)

        return ft.Row([grocery_window, quantity_text, checkbox, delete_button])

        
    
    def toogle_task(grocery_id, done_deal):
         main_db.update_grocery(grocery_id=grocery_id, done=int(done_deal))

    


    def new_grocery(_):
        if grocery_added.value:
            grocery = grocery_added.value
            quantity = int(quantity_input.value or 1)
            main_db.new_grocery(grocery=grocery, quantity=quantity)

            print('added successfully')

            grocery_added.value = None
            load_task()
        
    

    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        print(filter_type)
        load_task()


    filter_buttons = ft.Row([
        ft.Button('all groceries', on_click=lambda e: set_filter('all')),
        ft.Button('need to buy', on_click=lambda e: set_filter('not_done')),
        ft.Button('been bought', on_click=lambda e: set_filter('done')),
    ], alignment= ft.MainAxisAlignment.SPACE_EVENLY)


    quantity_input = ft.TextField(label="qty", width=80, value="1",on_submit=new_grocery)
    grocery_added = ft.TextField(label='enter your grocery', expand=True, on_submit=new_grocery)
    add_button = ft.Button("ADD", on_click=new_grocery)
    
    

    main_page = ft.Column([
    ft.Row([grocery_added, quantity_input, add_button]),
    filter_buttons,
    grocery_list
])
    page.add(main_page)
    load_task()

if __name__ == '__main__':
    main_db.init_db()
    ft.run(main)

