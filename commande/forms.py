from django import forms 
from .models import Order

class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            "full_name", 
            "email", 
            "phone", 
            "autre_numero", 
            "district", 
            "city", 
            "payment_type", 
            "payment_method"
        ]
        widgets = {
            "full_name": forms.TextInput(attrs={'placeholder': 'Nom complet'}),
            "email": forms.EmailInput(attrs={'placeholder': 'Email (facultatif)'}),
            "phone": forms.TextInput(attrs={'placeholder': 'Téléphone whatsapp'}),
            "autre_numero": forms.TextInput(attrs={'placeholder': 'Autre numéro (facultatif)'}),
            "district": forms.TextInput(attrs={'placeholder': 'Quartier et point précis'}),
            "city": forms.TextInput(attrs={'placeholder': 'Ville / Commune'}),  # Champ texte libre
            "payment_type": forms.RadioSelect(),
            "payment_method": forms.RadioSelect(),
        }

    def clean(self):
        cleaned_data = super().clean()
        payment_type = cleaned_data.get("payment_type")
        payment_method = cleaned_data.get("payment_method")

        if payment_type == "paiement_immediat" and not payment_method:
            self.add_error("payment_method", "Veuillez sélectionner un mode de paiement.")