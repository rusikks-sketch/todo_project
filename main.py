def show_tasks(tasks):
    if len(tasks) == 0:
        print("Список задач пуст")
    else:
        print("Список задач пуст")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def add_task(tasks):
    task = input("Введите новую задачу")
    tasks.append(task)
    print("Задача добавлена")


def main():
    tasks = ["Сделать домашнюю работу", "Помыть посуду"]

    print("=== Меджер задач ===")
    print("1. Показать задачи")
    print("2. Добавить задачу")
    print("3. Выход")

    choise = input("Выберите действие")

    if choice == "1":
        show_tasks(tasks)
    elif choise == "2":
        add_task(tasks)
        show_tasks(tasks)


if __name__ == "__main__":
    main()