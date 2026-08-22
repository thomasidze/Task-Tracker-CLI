import json
import os
import sys

def load_task():
    if os.path.isfile("tasks.json"):
            try:
                with open("tasks.json", "r", encoding="utf-8") as file:
                    return json.load(file)
            except json.JSONDecodeError:
                 return []
    else:
        return []

def save_task(tasks):
    with open ("tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False)

def add_task(text):
    tasks = load_task()
    next_id = 0 
    if len(tasks) == 0:
         next_id = 1
    if len(tasks) > 0:
        next_id = len(tasks) + 1
    new_task = {
         "id": next_id,
         "text": text,
         "status": "todo"
    }
    tasks.append(new_task)
    save_task(tasks)
    print("Задача добавлена с ID: ",new_task["id"])

def show_tasks(status = None):
    tasks = load_task()
    if status != None:
        tasks = [t for t in tasks if t["status"] == status]
    if len(tasks) == 0:
        print("Задачи не найдены!")
        return
    for task in tasks:
        print(f"[{task['id']}] {task['text']} | Статус: {task['status']}")

def change_status(task_id):
    tasks = load_task()
    for i in tasks:
        if i['id'] == task_id:
            i['status'] = 'done'
            save_task(tasks)
            print('Статус успешно изменен!')
            return
    print('Задача с таким ID не найдена!')

def del_task(task_id):
    tasks = load_task()
    l = len(tasks)
    tasks = [t for t in tasks if t['id'] != task_id]
    if len(tasks) < l:
        save_task(tasks)
        print(f"Задача с ID {task_id} удалена!")
    else:
        print(f"Ошибка! Задача с ID {task_id} не найдена.")

if len(sys.argv) > 1:
    if sys.argv[1] == "add":
        add_task(sys.argv[2])
    elif sys.argv[1] == "show":
        if sys.argv > 2:
            show_tasks(sys.argv[2])
        else:
            show_tasks()
    elif sys.argv[1] == "done":
        change_status(int(sys.argv[2]))
    elif sys.argv[1] == "remove":
        del_task(int(sys.argv[2]))
    else:
        print("Неверная команда!")
else:
    print("Введите команду (show, add, done, remove)")

         


    


     

                
                    


