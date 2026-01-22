from django import forms

# class AddBookForm (forms.Form):
#     title=forms.CharField()
#     author=forms.CharField()
#     price=forms.IntegerField()
#     pages=forms.IntegerField()
#     language=forms.CharField()


from books.models import AddBook


class AddBookForm(forms.ModelForm):
    class Meta:
        model = AddBook
        fields='__all__'