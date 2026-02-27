from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Feedback

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # 🔥 REMOVE ALL DEFAULT HELP TEXT & LABELS
        placeholder_map = {
            'username': 'Username',
            'password1': 'Password',
            'password2': 'Confirm Password'
        }

        for field_name, field in self.fields.items():
            field.help_text = None
            field.label = ""
            field.widget.attrs.update({
                'class': 'shadow-lg p-2 rounded w-full focus:ring-2 focus:ring-blue-500',
                'placeholder': placeholder_map.get(field_name, field_name)
            })


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={
                'class': 'shadow-lg p-2 rounded w-full focus:ring-2 focus:ring-green-500',
                'placeholder': 'Write your feedback here...',
                'rows': 4
            })
        }