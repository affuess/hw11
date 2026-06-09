from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Назва книги")
    author = models.CharField(max_length=100, verbose_name="Автор")
    pub_year = models.PositiveIntegerField(verbose_name="Рік видання")
    genre = models.CharField(max_length=100, verbose_name="Стиль / Жанр")
    publisher = models.CharField(max_length=100, verbose_name="Видавництво")
    is_available = models.BooleanField(default=True, verbose_name="Наявність в бібліотеці")

    def __str__(self):
        return f'"{self.title}" — {self.author}'

class Reader(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Ім'я")
    last_name = models.CharField(max_length=50, verbose_name="Прізвище")
    phone = models.CharField(max_length=20, verbose_name="Контактний телефон")
    email = models.EmailField(unique=True, verbose_name="Email")
    registration_date = models.DateField(verbose_name="Дата запису")
    borrowed_books = models.ManyToManyField(Book, blank=True, related_name="borrowers", verbose_name="Взяті книги")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"