from django.shortcuts import render, redirect, get_object_or_404

from .models import Book

from .forms import BookForm


def library_list(request):

    query = request.GET.get('q')

    books = Book.objects.all()

    if query:

        books = books.filter(title__icontains=query)

    return render(request, 'library/list.html', {'books': books})


def add_book(request):

    form = BookForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('/library/')

    return render(request, 'library/form.html', {'form': form})


def edit_book(request, pk):

    book = get_object_or_404(Book, pk=pk)

    form = BookForm(request.POST or None, instance=book)

    if form.is_valid():

        form.save()

        return redirect('/library/')

    return render(request, 'library/form.html', {'form': form})


def delete_book(request, pk):

    book = get_object_or_404(Book, pk=pk)

    book.delete()

    return redirect('/library/')