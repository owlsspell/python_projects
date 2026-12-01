from .models import Articles
from django.forms import ModelForm, TextInput, Textarea, DateTimeInput


class ArticlesForm(ModelForm):
    class Meta:
        model = Articles
        fields = ['title', 'anons', 'full_text', 'date']

        widgets = {
            'title': TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Title'
            }),
            'anons': TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Anons'
            }),
            'full_text': Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Text',
                'rows': "4"
            }),
            'date': DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            })
        }