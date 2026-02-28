from django import forms
from .models import Review, Order

class BookSearchForm(forms.Form):
    query = forms.CharField(label='Szukaj', required=False)
    min_price = forms.DecimalField(label='Cena od', required=False, min_value=0)
    max_price = forms.DecimalField(label='Cena do', required=False, min_value=0)
    category = forms.CharField(label='Kategoria', required=False)
    available_only = forms.BooleanField(label='Tylko dostępne', required=False)

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.RadioSelect(choices=[(i, str(i)) for i in range(1, 6)]),
            'comment': forms.Textarea(attrs={'rows': 4}),
        }

class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            'full_name',
            'email',
            'address',
            'city',
            'postal_code',
            'delivery_date',
            'agree_terms',
        ]
        widgets = {
            'delivery_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_agree_terms(self):
        agree = self.cleaned_data.get('agree_terms')
        if not agree:
            raise forms.ValidationError("Musisz zaakceptować regulamin.")
        return agree
