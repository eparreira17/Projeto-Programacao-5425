from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.forms import UserCreationForm


class RegisterForm(UserCreationForm):
    Nome = forms.CharField(max_length=100)
    email = forms.EmailField()
    Telemovel = forms.IntegerField(max_value=12)

    class Meta:
        model = User
        fields = ["username", "Nome", "password1", "password2", "email", "Telemovel"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.help_text = ""
        self.fields["password2"].label = "Confirmar Password"
