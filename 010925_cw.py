# -*- coding: utf-8 -*-
# Модуль 11. ООП
# Тема: ООП. Частина 3
#  Завдання 1
# Створіть клас Message з атрибутами
#  user – ім’я автора повідомлення
#  text – текст повідомлення
#  time – час повідомлення(використайте модуль datetime)
# приклад datetime.strptime('10:23', '%H:%M')
# методи:
#  __str__(self) – повертає текст повідомлення та час
#  __len__(self)  – повертає довжину повідомлення
#  __gt__(self, other)  – перевіряє чи є повідомлення self
# старішим за other
# Створіть список з декількома повідомленнями та виведіть
# його. Відсортуйте список і знову виведіть

from datetime import datetime


class Message:
    def __init__(self, user: str, text: str, time: datetime):
        self.user = user
        self.text = text
        self.time = time  # datetime-об'єкт (час у форматі %H:%M)

    def __str__(self) -> str:
        return f"[{self.time.strftime('%H:%M')}] {self.user}: {self.text}"

    def __len__(self) -> int:
        return len(self.text)

    def __gt__(self, other) -> bool:
        if not isinstance(other, Message):
            return NotImplemented
        # "Старіше" означає раніше за часом
        return self.time < other.time


# Завдання 2
# Створіть клас Song з атрибутами
#  name – назва пісні
#  author – ім’я автора
# методи:
#  __eq__(self, other) – перевіряє чи дві пісні однакові
#  __str__(self, other) – повертає рядок з назвою та автором
# Створіть клас Playlist з атрибутами
#  songs – список пісень(об’єкти класу Song)
# методи:
#   __len__(self)  – повертає кількість пісень
#  __contains__(self, item) – перевіряє чи є пісня в плейлисті
#  __iter__(self) – повертає літератор для циклу for
#  add_song(self, song) – додає пісню в плейлист
#  remove_song(self, song) – видаляє пісню з плейлиста
# Створіть порожній плейлист
# Створіть 3 пісні:
# "Imagine", "John Lennon"
# "Bohemian Rhapsody", "Queen"
# "Shape of You", "Ed Sheeran"
# Добавте їх в плейлист
# Пройдіться циклом for по плейлисту та виведіть кожну
# пісню на екран

class Song:
    """Клас пісні з назвою та автором.
    Атрибути:
        name (str): Назва пісні.
        author (str): Автор пісні.
    """

    def __init__(self, name: str, author: str):
        """Ініціалізує об'єкт Song.
        Args:
            name (str): Назва пісні.
            author (str): Автор пісні.
        """
        self.name = name
        self.author = author

    def __eq__(self, other) -> bool:
        """Порівнює дві пісні на рівність.
        Пісні вважаються однаковими, якщо збігаються назва та автор.
        Args:
            other: Інший об'єкт для порівняння.
        Returns:
            bool: True, якщо пісні однакові, інакше False.
        """
        if not isinstance(other, Song):
            return NotImplemented
        return self.name == other.name and self.author == other.author

    def __str__(self) -> str:
        """Повертає рядкове представлення пісні.
        Returns:
            str: Рядок у форматі 'name by author'.
        """
        return f"{self.name} by {self.author}"


class Playlist:
    """Клас плейлиста, що зберігає пісні та надає зручні методи роботи з ними.
    Атрибути:
        songs (list[Song]): Список об'єктів Song.
    """

    def __init__(self) -> None:
        """Ініціалізує порожній плейлист."""
        self.songs: list[Song] = []

    def __len__(self) -> int:
        """Повертає кількість пісень у плейлисті."""
        return len(self.songs)

    def __contains__(self, item: "Song") -> bool:
        """Перевіряє, чи є пісня в плейлисті."""
        return item in self.songs

    def __iter__(self):
        """Повертає ітератор для обходу пісень у плейлисті."""
        return iter(self.songs)

    def __str__(self) -> str:
        """Повертає рядкове представлення плейлиста."""
        if not self.songs:
            return "Плейлист порожній"
        return "\n".join(str(song) for song in self.songs)

    def add_song(self, song: "Song") -> None:
        """Додає пісню до плейлиста."""
        self.songs.append(song)

    def remove_song(self, song: "Song") -> None:
        """Видаляє пісню з плейлиста, якщо вона є."""
        if song in self.songs:
            self.songs.remove(song)

# Завдання 3
# Створіть клас Cart з атрибутами
#  items – список товарів
#  total – загальна ціна товарів
# методи:
#  __str__(self) – повертає рядок зі списком товарів
#  __len__(self)  – повертає кількість товарів
#  __add__(self, other)  – об’єднує 2 кошики та повертає
# новий кошик
# Створіть два кошики. Виведіть кількість товарів в кожному
# з них. Виведіть самі кошики. Об’єднайте їх та виведіть
# кількість товарів в новому кошику та товари в ньому
class Cart:
    """Кошик покупок без цін.
    Зберігає перелік товарів (лише назви).
    Атрибути:
        items (list[str]): Список назв товарів у кошику.
    """

    def __init__(self, items: list[str] | None = None) -> None:
        """Ініціалізує кошик.
        Args:
            items: Початковий список назв товарів.
        """

        self.items: list[str] = list(items) if items else []

    def add_item(self, name: str) -> None:
        """Додає товар (за назвою) до кошика.
        Args:
            name: Назва товару.
        """

        self.items.append(name)

    def __len__(self) -> int:
        """Повертає кількість товарів у кошику."""
        return len(self.items)

    def __str__(self) -> str:
        """Повертає читабельний список товарів."""

        if not self.items:
            return "Кошик порожній"
        return "\n".join(f"- {name}" for name in self.items)

    def __add__(self, other: "Cart") -> "Cart":
        """Об'єднує два кошики у новий.
        Args:
            other: Інший кошик.
        Returns:
            Cart: Новий кошик з об'єднаними товарами.
        """

        if not isinstance(other, Cart):
            return NotImplemented
        return Cart(self.items + other.items)


if __name__ == "__main__":
    # завдання 1
    messages = [
        Message("Іван", "Привіт!", datetime.strptime("09:15", "%H:%M")),
        Message("Оля", "Як справи?", datetime.strptime("10:23", "%H:%M")),
        Message("Іван", "Все добре, дякую.", datetime.strptime("10:25", "%H:%M")),
        Message("Марко", "Працюю над завданням.", datetime.strptime("09:45", "%H:%M")),
    ]

    print("Повідомлення (оригінальний порядок):")
    for m in messages:
        print(m)

    print("\nПовідомлення (відсортовано за часом):")
    for m in sorted(messages, key=lambda msg: msg.time):
        print(m)

    # завдання 2
    # Створіть порожній плейлист
    playlist = Playlist()

    # Створіть 3 пісні:
    # "Imagine", "John Lennon"
    # "Bohemian Rhapsody", "Queen"
    # "Shape of You", "Ed Sheeran"
    s1 = Song("Imagine", "John Lennon")
    s2 = Song("Bohemian Rhapsody", "Queen")
    s3 = Song("Shape of You", "Ed Sheeran")

    # Добавте їх в плейлист
    playlist.add_song(s1)
    playlist.add_song(s2)
    playlist.add_song(s3)

    # Пройдіться циклом for по плейлисту та виведіть кожну пісню на екран
    for song in playlist:
        print(song)

    # завдання 3 (без цін)
    cart1 = Cart()
    cart1.add_item("Хліб")
    cart1.add_item("Молоко")

    cart2 = Cart()
    cart2.add_item("Яйця (10 шт.)")
    cart2.add_item("Сир")
    cart2.add_item("Кава")

    print("\nКошик 1:")
    print(f"Кількість товарів: {len(cart1)}")
    print(cart1)

    print("\nКошик 2:")
    print(f"Кількість товарів: {len(cart2)}")
    print(cart2)

    combined = cart1 + cart2
    print("\nОб'єднаний кошик:")
    print(f"Кількість товарів: {len(combined)}")
    print(combined)

