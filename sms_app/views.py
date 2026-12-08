from django.contrib import messages
from django.shortcuts import redirect, render

from . import sms_service
from .forms import SMSForm
from .models import SMSLog


def send_sms(request):
   
    if request.method == "POST":
        form = SMSForm(request.POST)

        if form.is_valid():
            phone = form.cleaned_data["phone_number"]
            text = form.cleaned_data["message"]

            try:
                sms_service.send_sms(phone, text)
            except sms_service.SMSError as error:
                SMSLog.objects.create(recipient=phone, message=text, status="failed", error_message=str(error))
                messages.error(request, str(error))
            else:
                SMSLog.objects.create(recipient=phone, message=text, status="submitted")
                messages.success(request, f"Message to {phone} was submitted to the SMS provider.")
                return redirect("send_sms")
    else:
        form = SMSForm()

    return render(request, "sms_app/send.html", {"form": form})


def history(request):
    """Show previous sending attempts (newest first)."""
    logs = SMSLog.objects.all()[:50]
    return render(request, "sms_app/history.html", {"logs": logs})