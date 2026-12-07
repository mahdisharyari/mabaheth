import os

NOTES_FILE = "notes.txt"

def add_note():
    note = input("یادداشت خود را وارد کنید: ").strip()
    if not note:
        print("یادداشت خالی ذخیره نمی‌شود!")
        return
    with open(NOTES_FILE, "a", encoding="utf-8") as f:
        f.write(note + "\n")
    print("✅ یادداشت با موفقیت ذخیره شد.")

def show_notes():
    if not os.path.exists(NOTES_FILE):
        print("هنوز هیچ یادداشتی ثبت نشده است.")
        return

    with open(NOTES_FILE, "r", encoding="utf-8") as f:
        notes = f.readlines()

    if not notes:
        print("فایل یادداشت خالی است.")
        return

    print("\n📋 لیست یادداشت‌ها:")
    print("-" * 40)
    for i, note in enumerate(notes, start=1):
        print(f"{i}. {note.strip()}")
    print("-" * 40)

def main():
    while True:
        print("\n===== منوی یادداشت‌ها =====")
        print("1) افزودن یادداشت")
        print("2) نمایش همه یادداشت‌ها")
        print("3) خروج")
        choice = input("انتخاب شما: ").strip()

        if choice == "1":
            add_note()
        elif choice == "2":
            show_notes()
        elif choice == "3":
            print("خداحافظ!")
            break
        else:
            print("گزینه نامعتبر است!")

if __name__ == "__main__":
    main()