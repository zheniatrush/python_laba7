import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime


def calculate_age(birth_date_str):
    birth_date = datetime.strptime(birth_date_str, "%d.%m.%Y").date()
    today = datetime.today().date()

    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1

    return age


def get_age_group(age):
    if age < 18:
        return "younger_18"
    elif 18 <= age <= 45:
        return "18-45"
    elif 45 < age <= 70:
        return "45-70"
    else:
        return "older_70"


def main():
    csv_file = "employees.csv"

    try:
        df = pd.read_csv(csv_file, encoding="utf-8-sig")
        print("Ok")
    except Exception as error:
        print(f"Повідомлення про відсутність, або проблеми при відкритті файлу CSV: {error}")
        return

    df["Вік"] = df["Дата народження"].apply(calculate_age)
    df["Вікова категорія"] = df["Вік"].apply(get_age_group)

    gender_counts = df["Стать"].value_counts()
    print("\nКількість співробітників чоловічої і жіночої статі:")
    print(gender_counts)

    age_order = ["younger_18", "18-45", "45-70", "older_70"]
    age_group_counts = df["Вікова категорія"].value_counts().reindex(age_order, fill_value=0)
    print("\nКількість співробітників кожної вікової категорії:")
    print(age_group_counts)

    gender_age_counts = pd.crosstab(df["Вікова категорія"], df["Стать"]).reindex(age_order, fill_value=0)
    print("\nКількість співробітників жіночої та чоловічої статі кожної вікової категорії:")
    print(gender_age_counts)

    plt.figure(figsize=(8, 5))
    gender_counts.plot(kind="bar")
    plt.title("Кількість співробітників за статтю")
    plt.xlabel("Стать")
    plt.ylabel("Кількість")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("gender_chart.png")
    plt.show()

    plt.figure(figsize=(8, 5))
    age_group_counts.plot(kind="bar")
    plt.title("Кількість співробітників за віковими категоріями")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("age_groups_chart.png")
    plt.show()

    plt.figure(figsize=(10, 6))
    gender_age_counts.plot(kind="bar")
    plt.title("Кількість чоловіків і жінок у вікових категоріях")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("gender_age_chart.png")
    plt.show()


if __name__ == "__main__":
    main()