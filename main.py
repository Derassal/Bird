from Fun import 1f
import need

while True:
    need.menu()
    choice = input("Выбор: ")

    if choice == "1":
        text = input("Текст: ")
        1f.add_note(text)

    elif choice == "2":
        1f.show_notes()

    elif choice == "3":
        i = int(input("Индекс: "))
        1f.delete_note(i)

    elif choice == "0":
        break