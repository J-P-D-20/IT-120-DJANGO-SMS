import re

from django import forms
from django.conf import settings


class SMSForm(forms.Form):
    phone_number = forms.CharField(
        label="Recipient Phone Number",
        error_messages={"required": "Please enter the recipient's phone number."},
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "09171234567"}),
    )
    message = forms.CharField(
        label="Message",
        max_length=settings.SMS_MAX_LENGTH,
        error_messages={
            "required": "Please type a message before sending.",
            "max_length": f"Message is too long (maximum {settings.SMS_MAX_LENGTH} characters).",
        },
        widget=forms.Textarea(attrs={"class": "form-control", "rows": 4, "id": "id_message"}),
    )

    def clean_phone_number(self):
       #Accept 09XXXXXXXXX or +639XXXXXXXXX and return it as +639XXXXXXXXX.
        number = re.sub(r"[\s\-]", "", self.cleaned_data["phone_number"])  
        match = re.fullmatch(r"(?:\+63|0)(9\d{9})", number)
        if not match:
            raise forms.ValidationError("Invalid phone number. Example: 09171234567 or +639171234567.")
        return "+63" + match.group(1)
