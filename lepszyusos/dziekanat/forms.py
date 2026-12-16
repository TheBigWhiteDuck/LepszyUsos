from django import forms

from accounts.forms import BootstrapMixin
from .models import WiadomoscDoDziekanatu


class WiadomoscForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = WiadomoscDoDziekanatu
        fields = ('powod', 'temat', 'tresc')
        widgets = {
            'tresc': forms.Textarea(attrs={'rows': 8, 'maxlength': 3000}),
            'temat': forms.TextInput(attrs={'maxlength': 150}),
        }
        help_texts = {
            'temat': 'Od 5 do 150 znaków.',
            'tresc': 'Od 20 do 3000 znaków.',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['powod'].choices = [('', '— wybierz powód —')] + list(WiadomoscDoDziekanatu.Powod.choices)

    def clean_temat(self):
        temat = self.cleaned_data['temat'].strip()
        if len(temat) < 5:
            raise forms.ValidationError('Temat musi mieć co najmniej 5 znaków.')
        return temat

    def clean_tresc(self):
        tresc = self.cleaned_data['tresc'].strip()
        if len(tresc) < 20:
            raise forms.ValidationError('Treść musi mieć co najmniej 20 znaków.')
        if len(tresc) > 3000:
            raise forms.ValidationError('Treść może mieć najwyżej 3000 znaków.')
        return tresc
