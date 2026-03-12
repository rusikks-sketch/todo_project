def show_tasks(tasks):
    if len(tasks) == 0:
        print("Список задач пуст")
    else:
        print("Список задач:")
        for i, task in enumerate(tasks, start=1):
            status = "Выполнено" if task["done"] else "Не выполнено"
            print(f"{i}. {task['title']} [{status}]")

def add_task(tasks):
    task = input("Введите новую задачу: ")
    tasks.append(task)
    print("Задача добавлена.")

def delete_task(tasks):
    show_tasks(tasks)
    if len(tasks) == 0:
        return
    
    number = int(input("Введите номер задачи для удаления: "))
    tasks.pop(number - 1)
    print("Задача удалена")

def complete_task(tasks):
    show_tasks(tasks)
    if len(tasks) == 0:
        return
    
    number = int(input("Введите номер выполненной задачи: "))
    tasks[number - 1]["done"] = True
    print("Задача отмечена как выполненная.")

def main():
    tasks = []

    while True:
        print("\n=== Меджер задач ===")
        print("1. Показать задачи")
        print("2. Добавить задачу")
        print("3. Выход")

        choice = input("Выберите дейтсвия: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            print("Выход из программы")
        elif choice == "4":
            complete_task(tasks)
        elif choice == "5":
            print("Выход из программы.")
            break

if __name__ == "__main__":
    main()