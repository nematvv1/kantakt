import re


class Telifon:
    def __init__(self, name, phone, gmail):
        self.name = name
        self.phone = phone
        self.gmail = gmail


baza = []


def veiw_telifon(s: list):
    for i, item in enumerate(s):
        print(f"{i + 1}.name= {item.name} \n  phone= {item.phone} \n  gmail= {item.gmail}")


def add_telifon(s: list):
    name = input("name=")
    while True:
        phone = input("phone=")
        if re.match(r'^\+?\d{5,15}$', phone):
            break
        else:
            print("Noto'g'ri telefon raqami!")

    while True:
        gmail = input("gmail=")
        if re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', gmail):
            break
        else:
            print("Noto'g'ri gmail manzili!")

    telifonw = Telifon(name, phone, gmail)
    s.append(telifonw)
    print("Kontakt qo‘shildi!")


def update_telifon(s: list):
    veiw_telifon(s)

    if not s:
        print("Kantaktingiz bo'sh")
        return

    tanlov = int(input("Qaysi Kanataktni taxrirlaysiz ?\nKantakt tartib raqamini kiriting:")) - 1

    if tanlov < 0 or tanlov >= len(s):
        print("Notug'ri tanlov")
        return

    tel = s[tanlov]

    print("1-Ismini o'zgartirish")
    print("2-Gmailni o'zgartirish")
    print("3-Telifon raqamini o'zgartirish")

    t = input("Tanlang:")

    if t == "1":
        tel.name = input("Yangi Ism:")
        print("Ism yangilandi")
    elif t == "2":
        while True:
            new_gmail = input("Yangi Gmail:")
            if re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', new_gmail):
                tel.gmail = new_gmail
                print("Gmail yangilandi")
                break
            else:
                print("Noto'g'ri gmail manzili!")
    elif t == "3":
        while True:
            new_phone = input("Yangi Raqam:")
            if re.match(r'^\+?\d{5,15}$', new_phone):
                tel.phone = new_phone
                print("Raqam yangilandi")
                break
            else:
                print("Noto'g'ri telifon raqami !")
    else:
        print("Notog'ri tanlov")


def delete_telifon(s: list):
    veiw_telifon(s)

    if not s:
        print("Kontaktingiz bo'sh")
        return

    tanlov = int(input("Qaysi kantaktingizni o'chirmoqchisiz ?\nKantakt tartib raqamini kiriting:")) - 1

    if tanlov < 0 or tanlov >= len(s):
        print("Tanlov notug'ri")
        return

    tel = s[tanlov]
    s.remove(tel)

    print(f"{tel.name} Kantaktingizdan o‘chirildi!")


def telifon_manager(s: list):
    while True:
        kod = input(
            " 1-Kantaktlarni ko'rish \n 2-Kantak qo'shish \n 3-Kantaktni yangilash \n 4-Kantaktni o'chirish \n 5-Yopish \n ========\n Tanlang:")

        if kod == "1":
            veiw_telifon(s)
        elif kod == "2":
            add_telifon(s)
        elif kod == "3":
            update_telifon(s)
        elif kod == "4":
            delete_telifon(s)
        elif kod == "5":
            break
        else:
            print("Noto'g'ri tanlov")


telifon_manager(baza)
