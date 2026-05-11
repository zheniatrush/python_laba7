import csv
import random
from datetime import date
from faker import Faker

fake = Faker(locale='uk_UA')

MALE_PATRONYMICS = [
    "Іванович", "Петрович", "Олександрович", "Миколайович", "Сергійович",
    "Володимирович", "Андрійович", "Васильович", "Юрійович", "Дмитрович",
    "Романович", "Ігорович", "Олегович", "Богданович", "Степанович",
    "Максимович", "Павлович", "Анатолійович", "Віталійович", "Арсенович"
]

FEMALE_PATRONYMICS = [
    "Іванівна", "Петрівна", "Олександрівна", "Миколаївна", "Сергіївна",
    "Володимирівна", "Андріївна", "Василівна", "Юріївна", "Дмитрівна",
    "Романівна", "Ігорівна", "Олегівна", "Богданівна", "Степанівна",
    "Максимівна", "Павлівна", "Анатоліївна", "Віталіївна", "Арсенівна"
]

POSITIONS = [
    "Бухгалтер", "Менеджер", "Інженер", "Аналітик", "Адміністратор",
    "Економіст", "Юрист", "Маркетолог", "Програміст", "Дизайнер",
    "Касир", "Оператор", "Логіст", "Секретар", "Консультант"
]


def generate_gender_list(total=500):
    male_count = int(total * 0.6)
    female_count = total - male_count

    genders = ["Чоловіча"] * male_count + ["Жіноча"] * female_count
    random.shuffle(genders)
    return genders


def generate_person(index, gender):
    if gender == "Чоловіча":
        first_name = fake.first_name_male()
        last_name = fake.last_name_male()
        patronymic = random.choice(MALE_PATRONYMICS)
    else:
        first_name = fake.first_name_female()
        last_name = fake.last_name_female()
        patronymic = random.choice(FEMALE_PATRONYMICS)

    birth_date = fake.date_between_dates(
        date_start=date(1946, 1, 1),
        date_end=date(2011, 12, 31)
    )

    return [
        last_name,
        first_name,
        patronymic,
        gender,
        birth_date.strftime("%d.%m.%Y"),
        random.choice(POSITIONS),
        fake.city(),
        fake.address().replace("\n", ", "),
        fake.phone_number(),
        fake.email()
    ]


def main():
    filename = "employees.csv"
    headers = [
        "Прізвище", "Ім'я", "По батькові", "Стать", "Дата народження",
        "Посада", "Місто проживання", "Адреса проживання", "Телефон", "Email"
    ]

    genders = generate_gender_list(500)

    try:
        with open(filename, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(headers)

            for index, gender in enumerate(genders, start=1):
                writer.writerow(generate_person(index, gender))

        print("Ok")
    except Exception as error:
        print(f"Помилка при створенні CSV файлу: {error}")


if __name__ == "__main__":
    main()
