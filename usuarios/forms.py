from .models import Usuario
from django import forms

class usuario_form(forms.ModelForm):
    class Meta:
        model=Usuario
        fields='__all__'
        #fields=["id","nombre"]

