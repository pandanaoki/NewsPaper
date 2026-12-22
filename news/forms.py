from django import forms

from .models import Post


class PostForm(forms.ModelForm):

    class Meta:
        model = Post

        fields = [
            'author',
            'category',
            'title',
            'text',
        ]

        labels = {
            'author': 'Автор',
            'category': 'Категории',
            'title': 'Заголовок',
            'text': 'Текст публикации',
        }

        widgets = {
            'author': forms.Select(attrs={
                'class': 'form-select',
            }),

            'category': forms.SelectMultiple(attrs={
                'class': 'form-select',
                'size': 5,
            }),

            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите заголовок публикации',
            }),

            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': 'Введите текст публикации',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['author'].empty_label = 'Выберите автора'

        self.fields['author'].label_from_instance = (
            lambda author: author.user.username
        )

        self.fields['category'].label_from_instance = (
            lambda category: category.name
        )