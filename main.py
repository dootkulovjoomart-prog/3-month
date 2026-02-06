import flet as ft
from datetime import datetime
def main_page(page: ft.Page):
    page.title = 'My first app '
    page.theme_mode = ft.ThemeMode.LIGHT
    
    text_hello = ft.Text('Hello world')

    def on_button_click(_):
        name = name_input.value
        now = datetime.now()
        time_str = now.strftime("%d/%m/%Y, %H:%M:%S")
        
        if name:
            text_hello.color = None
            text_hello.value = F' {time_str} : Hello {name}'
            name_input.value = None

        else:
            text_hello.value = 'Enter correct name'
            text_hello.color = ft.Colors.RED

   
    elevated_button = ft.ElevatedButton('Send', icon = ft.Icons.SEND, color = ft.Colors.GREEN,
                                         icon_color=ft.Colors.ORANGE , 
                                         on_click=on_button_click)
    
    name_input= ft.TextField(label = 'Enter name' , on_submit = on_button_click , expand= True)
    
    def button_changer(_):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
        else:
            page.theme_mode = ft.ThemeMode.DARK

    theme_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_6, on_click=button_changer)

    main_button = ft.Row([name_input , elevated_button , theme_button])

    page.add(text_hello , main_button)

ft.run(main_page)