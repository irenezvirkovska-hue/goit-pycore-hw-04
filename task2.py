def get_cats_info(path: str) -> list:
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue  # пропускаємо порожні рядки

                cat_id, name, age = line.split(",")

                cat_dict = {
                    "id": cat_id,
                    "name": name,
                    "age": age
                }

                cats.append(cat_dict)

        return cats

    except FileNotFoundError:
        print("Файл не знайдено.")
        return []

    except ValueError:
        print("Помилка у форматі даних.")
        return []