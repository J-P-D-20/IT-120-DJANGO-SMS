
import requests
from django.conf import settings

TEXTBEE_URL = "https://api.textbee.dev/api/v1/gateway/send-sms"


class SMSError(Exception):
    


    def send_sms(recipient, message):
    
        #Check that the credentials exist.
        if not settings.TEXTBEE_API_KEY:
            raise SMSError("The SMS service is not configured. Add TEXTBEE_API_KEY to the .env file.")

        payload = {"recipients": [recipient], "message": message}
        if settings.TEXTBEE_DEVICE_ID:
            payload["deviceId"] = settings.TEXTBEE_DEVICE_ID

        # Call the provider's API.
        try:
            response = requests.post(
                TEXTBEE_URL,
                json=payload,
                headers={"x-api-key": settings.TEXTBEE_API_KEY},
                timeout=15,
            )
        except requests.Timeout:
            raise SMSError("The SMS provider took too long to respond. Please try again.")
        except requests.RequestException:
            raise SMSError("Could not connect to the SMS provider. Check your internet connection.")

        # 3. Check the provider's answer.
        code = response.status_code
        if code in (401, 403):
            raise SMSError("The SMS provider rejected the API key. Check TEXTBEE_API_KEY in the .env file.")
        if code == 404:
            raise SMSError("The sending device was not found. Check TEXTBEE_DEVICE_ID in the .env file.")
        if code == 429:
            raise SMSError("The SMS provider's sending limit was reached. Please try again later.")
        if code >= 500:
            raise SMSError("The SMS provider is having problems. Please try again in a few minutes.")
        if code >= 400:
            raise SMSError("The SMS provider rejected the message. Please check the phone number.")
