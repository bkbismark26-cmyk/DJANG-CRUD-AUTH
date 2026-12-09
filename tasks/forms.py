from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import Task


class BootstrapFields:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = (
                "form-check-input" if isinstance(field.widget, forms.CheckboxInput) else "form-control"
            )


class SignupForm(BootstrapFields, UserCreationForm):
    pass


class SigninForm(BootstrapFields, AuthenticationForm):
    pass


class TaskForm(BootstrapFields, forms.ModelForm):
    class Meta:
        model = Task
        fields = ("title", "description", "important")
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}
