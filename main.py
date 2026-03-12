import json
import os

FILENAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r", encoding="utf-8") as file:
            return json.load(file)
    return[]

def save_tasks(tasks):
    with open(FILENAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)

def show_tasks(tasks):
    if len(tasks) == 0:
        print("Список задач пуст")
    else:
        print("Список задач:")
        for i, task in enumerate(tasks, start=1):
            status = "Выполнено" if task["done"] else "Не выполнено"
            print(f"{i}. {task['title']} [{status}]")

def add_task(tasks):
    title = input("Введите новую задачу: ").strip()
    if title == "":
        print("Пустую задачу добавить нельзя.")
        return
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print("Задача добавлена.")

def delete_task(tasks):
    show_tasks(tasks)
    if len(tasks) == 0:
        return
    
    try:
        number = int(input("Введите номер задачи для удаления: "))
        if 1 <= number <= len(tasks):
            tasks.pop(number - 1)
            save_tasks(tasks)
            print("Задача удалена.")
        else:
            print("Неверный номер задачи.")
    except ValueError:
        print("Нужно ввести число.")

def complete_task(tasks):
    show_tasks(tasks)
    if len(tasks) == 0:
        return

    try:
        number = int(input("Введите номер выполненной задачи: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1]["done"] = True
            save_tasks(tasks)
            print("Задача отмечена как выполненная.")
        else:
            print("Неверный номер задачи.")
    except ValueError:
        print("Нужно ввести число.")


def main():
    tasks = load_tasks()

    while True:
        print("\n=== Менеджер задач ===")
        print("1. Показать задачи")
        print("2. Добавить задачу")
        print("3. Удалить задачу")
        print("4. Отметить задачу выполненной")
        print("5. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            complete_task(tasks)
        elif choice == "5":
            print("Выход из программы.")
            break
        else:
            print("Неверный пункт меню.")


if __name__ == "__main__":
    main()