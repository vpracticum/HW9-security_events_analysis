import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def get_clean_key(data: dict, key_name: str):
    """
    Ищет ключ в словаре, игнорируя лишние пробелы.

    Например, если в JSON ключ записан как "events ",
    функция найдёт его по имени "events".
    """
    for key, value in data.items():
        if isinstance(key, str) and key.strip() == key_name:
            return value

    raise KeyError(f"Ключ '{key_name}' не найден в JSON")


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Очищает названия колонок и строковые значения от лишних пробелов.
    """
    # Удаляем пробелы в названиях колонок
    df.columns = [str(column).strip() for column in df.columns]

    # Удаляем пробелы в строковых колонках
    for column in df.columns:
        if df[column].dtype == "object":
            df[column] = df[column].astype(str).str.strip()

    return df


def main():
    # 1. Загрузка JSON-файла
    with open("events.json", "r", encoding="utf-8") as file:
        raw_data = json.load(file)

    # 2. Получаем список событий, даже если ключ записан как "events "
    events = get_clean_key(raw_data, "events")

    # 3. Преобразуем список событий в DataFrame
    df = pd.DataFrame(events)

    # 4. Очищаем названия колонок и значения от лишних пробелов
    df = clean_dataframe(df)

    # 5. Преобразуем колонку времени в формат datetime
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    # 6. Смотрим первые строки данных
    print("Первые строки данных:")
    print(df.head())

    # 7. Общая информация о данных
    print("\nОбщая информация о DataFrame:")
    print(df.info())

    # 8. Количество событий
    print("\nОбщее количество событий:")
    print(len(df))

    # 9. Анализ распределения событий по полю signature
    signature_counts = df["signature"].value_counts()

    print("\nКоличество событий по типам:")
    print(signature_counts)

    # 10. Дополнительно можно посчитать проценты
    signature_stats = signature_counts.to_frame(name="count")
    signature_stats["percent"] = (
        signature_stats["count"] / signature_stats["count"].sum() * 100
    )
    signature_stats["percent"] = signature_stats["percent"].round(2)

    print("\nКоличество и доля событий по типам:")
    print(signature_stats)
    signature_stats.to_csv("signature_stats.csv")

    # 11. Построение графика
    plt.figure(figsize=(12, 7))

    # Используем горизонтальный график, чтобы длинные подписи лучше читались
    sns.countplot(
        data=df,
        y="signature",
        order=df["signature"].value_counts().index,
        palette="viridis"
    )

    plt.title("Распределение типов событий информационной безопасности")
    plt.xlabel("Количество событий")
    plt.ylabel("Тип события")
    plt.grid(axis="x", linestyle="--", alpha=0.7)
    plt.tight_layout()

    # Можно сохранить график в файл
    plt.savefig("signature_distribution.png", dpi=300)

    # Показать график на экране
    plt.show()


if __name__ == "__main__":
    main()