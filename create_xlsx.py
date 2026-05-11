import pandas as pd
from datetime import datetime


def calculate_age(birth_date_str):
    birth_date = datetime.strptime(birth_date_str, "%d.%m.%Y").date()
    today = datetime.today().date()

    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1

    return age


def prepare_dataframe(df):
    df["Вік"] = df["Дата народження"].apply(calculate_age)
    df.insert(0, "№", range(1, len(df) + 1))

    result_df = df[["№", "Прізвище", "Ім'я", "По батькові", "Дата народження", "Вік"]]
    return result_df


def main():
    csv_file = "employees.csv"
    xlsx_file = "employees.xlsx"

    try:
        df = pd.read_csv(csv_file, encoding="utf-8-sig")
    except Exception as error:
        print(f"Повідомлення про відсутність, або проблеми при відкритті файлу CSV: {error}")
        return

    try:
        result_df = prepare_dataframe(df)

        with pd.ExcelWriter(xlsx_file, engine="openpyxl") as writer:
            result_df.to_excel(writer, sheet_name="all", index=False)

            result_df[result_df["Вік"] < 18].to_excel(writer, sheet_name="younger_18", index=False)
            result_df[(result_df["Вік"] >= 18) & (result_df["Вік"] <= 45)].to_excel(writer, sheet_name="18-45", index=False)
            result_df[(result_df["Вік"] > 45) & (result_df["Вік"] <= 70)].to_excel(writer, sheet_name="45-70", index=False)
            result_df[result_df["Вік"] > 70].to_excel(writer, sheet_name="older_70", index=False)

        print("Ok")
    except Exception as error:
        print(f"Повідомлення про неможливість створення XLSX файлу: {error}")


if __name__ == "__main__":
    main()
