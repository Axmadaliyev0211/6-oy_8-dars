from django import forms

from .models import Category, Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        # fields = '__all__'
        exclude = ['views']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Nomi',
                'class': 'form-control'
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
            'published_year': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
            'published': forms.CheckboxInput(attrs={
                'class': 'form-checkbox'
            }),
        }
        labels = {
            'name': 'Nomi',
            'text': 'Matni',
            'price': 'Narxi',
            'published_year': 'Yil',
            'image': 'Rasmi',
            'category': 'Kategoriyasi',
            
        }


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        exclude = ['views']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Nomi',
                'class': 'form-control'
            }),
        }
        labels = {
            'name': 'Nomi',
        }