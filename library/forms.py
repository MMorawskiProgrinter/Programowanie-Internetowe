from django import forms
from .models import Book

class CreateBookForm(forms.Form):
    author = forms.CharField(label ='Autor', max_length=30)
    title = forms.CharField(label ='Tytul', max_length=50)
    publication_date = forms.DateField(label='Data wydania')

class EditBookForm(forms.Form):
    author = forms.CharField(label='Autor', max_length=30)
    title = forms.CharField(label='Tytul', max_length=50)
    publication_date = forms.DateField(label='Data wydania')

    def __init__(self, *args, **kwargs):
        self.instance = kwargs.pop('instance', None) 
        
        super().__init__(*args, **kwargs)
        
        if self.instance:
            self.fields['author'].initial = self.instance.author
            self.fields['title'].initial = self.instance.title
            self.fields['publication_date'].initial = self.instance.publication_date

class SearchBookForm(forms.Form):
    author = forms.CharField(label ='Autor', max_length=30)

