import flet as ft
from datetime import datetime
def main_page(page: ft.Page):
    page.title = 'My first app '
    page.theme_mode = ft.ThemeMode.LIGHT
    
    text_hello = ft.Text('Hello world')
    greating_history = []
    history_text = ft.Text(value = 'History :')
    love_list =[]
    love_text = ft.Text(value= 'My favorites : ')



    def on_button_click(_):
        name = name_input.value
        now = datetime.now()
        
        
        if name:
            text_hello.color = None
            text_hello.value = F'Hello {name}'
            name_input.value = None

            greating_history.append((name , now))
            greating_history[:]=greating_history[-5:]
            history_text.value = "History : \n" + "\n".join(f"{n} - {t}"for n , t in greating_history )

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

    def clear_history(_):
        greating_history.clear()
        history_text.value = "History : "
    
    clear_all_button = ft.IconButton(ft.Icons.DELETE,on_click=clear_history)

    def love_history(_):
        if greating_history:
            first_history = greating_history[-1]
            love_list.append(first_history)

            love_text.value = 'My favorites : \n' + '\n'.join(F'{n}-{t}'for n , t in love_list)
        
            
    love_button =ft.IconButton(ft.Icons.FAVORITE, on_click=love_history)

    def clear_fav(_):
        love_list.clear()
        love_text.value = 'My favorites :'
    clear_fav_button =ft.IconButton(ft.Icons.DELETE_FOREVER_SHARP , on_click=clear_fav)

    def filter_time(_):
        morning_history = []
        evening_history = []
        for name , time in greating_history : 
            if time.hour <  12 :
                morning_history.append(F"{name} - {time.strftime('%H:%M:%S')}")
            else:
                evening_history.append(F"{name} - {time.strftime('%H:%M:%S')}")

        history_text.value = "Morning history: \n" + "\n".join(morning_history) + "\n\nEvening history:\n" + "\n".join(evening_history)

    def clear_last_history(_):
        if greating_history:
            greating_history.pop()

            history_text.value = 'History: \n' + "\n".join(f'{n}- {t}'for n , t in greating_history)
        else:
            history_text.value = "History none"



    delet_last_history =ft.IconButton(ft.Icons.DELETE_OUTLINE,on_click=clear_last_history)        
    filter_button = ft. IconButton (ft.Icons.FILTER_LIST, on_click=filter_time)


    def sort_func(_):
        if greating_history:
            greating_history.sort(key=lambda x : x[0] .lower())
        history_text.value = 'History:\n' + "\n".join(f'{n}-{t}'for n , t in greating_history)

    sort_button =ft.IconButton(ft.Icons.SORT_BY_ALPHA , on_click=sort_func)

    def sort_func_time(_):
        if greating_history:
            greating_history.sort(key=lambda x: x[1])
    
    sort_time_button = ft.IconButton(ft.Icons.ACCESS_TIME , on_click=sort_func_time)

    main_button = ft.Row([name_input , elevated_button , theme_button, clear_all_button, love_button , 
                          clear_fav_button, filter_button, delet_last_history, sort_button, sort_time_button])

    page.add(text_hello , main_button ,history_text,love_text)

ft.run(main_page)