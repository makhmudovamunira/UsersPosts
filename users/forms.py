from os import write

from django import forms
from users.models import User


class UserCreateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username','password']

    def save(self, commit=True):
        user = super(UserCreateForm, self).save(commit=False)
        user.set_password(self.cleaned_data['password'])
        user.save()
        return user


