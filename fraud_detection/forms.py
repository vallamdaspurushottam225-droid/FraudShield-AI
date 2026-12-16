
from django import forms
from .models import Transaction

class TransactionForm(forms.ModelForm):

    class Meta:
        model = Transaction

        fields = [
            'sender_account',
            'receiver_account',
            'amount',
            'transaction_type',
            'location'
        ]

        widgets = {
            'sender_account': forms.TextInput(attrs={
                'placeholder': 'Enter sender account'
            }),
            'receiver_account': forms.TextInput(attrs={
                'placeholder': 'Enter receiver account'
            }),
            'amount': forms.NumberInput(attrs={
                'placeholder': 'Enter amount'
            }),
            'transaction_type': forms.TextInput(attrs={
                'placeholder': 'UPI / Card / Bank Transfer'
            }),
            'location': forms.TextInput(attrs={
                'placeholder': 'Enter location'
            }),
        }
