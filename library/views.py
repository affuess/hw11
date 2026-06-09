from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Book, Reader


def is_staff_or_admin(user):
    return user.is_superuser or not user.groups.filter(name='Readers').exists()



@login_required
def book_list_view(request):
    mode = request.GET.get('mode', 'all')

    if mode == 'available':
        books = Book.objects.filter(is_available=True)
    else:
        books = Book.objects.all()

    return render(request, 'library_templates/books.html', {'books': books, 'mode': mode})



@login_required
@user_passes_test(is_staff_or_admin, login_url='/books/', redirect_field_name=None)
def reader_list_view(request):
    readers = Reader.objects.all()
    return render(request, 'library_templates/readers.html', {'readers': readers})



def seed_data(request):
    b1 = Book.objects.create(title="Кобзар", author="Тарас Шевченко", pub_year=1840, genre="Поезія", publisher="Основи",
                             is_available=True)
    b2 = Book.objects.create(title="Тигролови", author="Іван Багряний", pub_year=1944, genre="Роман",
                             publisher="Золоті ворота", is_available=False)
    b3 = Book.objects.create(title="Intermezzo", author="Михайло Коцюбинський", pub_year=1908, genre="Новела",
                             publisher="Дніпро", is_available=True)

    r1 = Reader.objects.create(first_name="Оксана", last_name="Петренко", phone="+380991112233",
                               email="oksana@mail.com", registration_date="2026-01-15")
    r1.borrowed_books.add(b2)
    return redirect('/')