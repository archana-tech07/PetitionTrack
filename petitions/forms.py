from django import forms
from .models import Petition
class PetitionForm(forms.ModelForm):
    class Meta:
        model=Petition
        fields=["citizen_name","village","category","subject","description"]
        widgets={"description":forms.Textarea(attrs={"rows":5})}
