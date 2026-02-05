import flet as ft

def main_page(page: ft.Page):
    page.title = 'My first app '
    page.theme_mode = ft.ThemeMode.LIGHT
    text_hello = ft.Text('Hello world')
    

    def on_button_click(_):
        name = name_input.value


        if name:
            text_hello.color = None
            text_hello.value = F'Hello {name}'

        else:
            text_hello.value = 'Enter correct name'
            text_hello.color = ft.Colors.RED


    # icon_button = ft.IconButton(icon=ft.Icons.SEND)
    # text_button = ft.TextButton('send',on_click =send_click )
    elevated_button = ft.ElevatedButton('Send', icon = ft.Icons.SEND, color = ft.Colors.GREEN,
                                         icon_color=ft.Colors.ORANGE , 
                                         on_click=on_button_click)
    
    name_input= ft.TextField(label = 'Enter name' , on_submit = on_button_click)

    def theme_changer(_):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme = ft.ThemeMode.LIGHT
        else:
            page.theme_mode = ft.ThemeMode.DARK

        theme_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_6 , on_click = theme_changer)

    page.add(text_hello , name_input, elevated_button)

ft.run(main_page)