from .models import News
from django import forms

class Add_new_form(forms.ModelForm):
    class Meta:
        model = News
        fields = ['new_name', 'new_des', 'new_image', 'new_category']