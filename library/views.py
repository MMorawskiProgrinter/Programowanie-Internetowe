
from enum import auto
from turtle import title
from unittest import result
from django.shortcuts import render
from .models import Book
from .forms import CreateBookForm, EditBookForm, SearchBookForm

def ListView(request):
    if (request.method == "POST"):
        form = SearchBookForm(request.POST)
        if (form.is_valid()):
            Books = list(Book.objects.filter(author=form.cleaned_data['author']))
            return render(request, 'library/main.html', {'form' : form,'Books' : Books})  
    Books = list(Book.objects.values())
    form = SearchBookForm()
    return (render(request, 'library/main.html', {'form' : form,'Books' : Books}))
        

def CreateView(request):
    if (request.method == "POST"):
        form = CreateBookForm(request.POST)
        if (form.is_valid()):
            tytul = form.cleaned_data['title']
            autor = form.cleaned_data['author']
            data_wydania = form.cleaned_data['publication_date']
            ksiazka = Book.objects.create(title=tytul, author=autor, publication_date=data_wydania)
            ksiazka.save()
    form = CreateBookForm()
    return render(request, 'library/bookCreate.html', {'form': form})

def UpdateView(request, book):
     specificBook = Book.objects.get(title=book)
     if (request.method == "POST"):
        print('post')
        form = EditBookForm(request.POST, instance=specificBook)
        if (form.is_valid()):
            print('edit')
            specificBook.title = form.cleaned_data['title']
            specificBook.author = form.cleaned_data['author']
            specificBook.publication_date = form.cleaned_data['publication_date']
            specificBook.save()
     form = EditBookForm(instance=specificBook)
     return render(request,'library/bookEdit.html', {'form': form, 'book': book})

def DeleteView(request, book):
     Book.objects.get(title=book).delete()
     return(render(request, 'library/bookDelete.html'))
