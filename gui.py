from threading import Event

import functions
import FreeSimpleGUI as sg

Label = sg.Text("Type in a to-do")
input_box = sg.InputText(tooltip="Type in a to-do",key = "todo")
add_button = sg.Button("Add")

window = sg.Window("My To-Do App",
                   layout=[[Label],[input_box, add_button]],
                   font =("Cat",20))
while True:
    event,values = window.read()
    print(event)
    print(values)
    match event:
        case "Add":
            todos = functions.get_todos()
            new_todo = values['todo'] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
        case sg.WIN_CLOSED:
            break


window.close()