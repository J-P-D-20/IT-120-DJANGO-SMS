# Django SMS Sender

IT 120 – Integrative Programming and Technologies (Group Assignment)

## About

This is a Django web app that sends an SMS. The user types a phone number and a message, clicks Send, and the app sends the message through TextBee, an SMS gateway that uses an Android phone to send the text.

## Group Members

| Member              | Role                              | Files                                     |
| ------------------- | --------------------------------- | ----------------------------------------- |
| Jennie Rose Auditor | Forms and design                  | forms.py, HTML templates                  |
| Joshua Kyle Cabalan | SMS integration and documentation | sms_service.py, README, demo video        |
| Jhomary P. Dumanon  | Project setup and views           | settings.py, urls.py, views.py, models.py |

## Features

- Form with a phone number, a message, and a Send SMS button
- Checks for an empty phone number, an empty message, a wrong phone number format, and a message longer than 160 characters
- Sends the SMS through the TextBee API
- Shows an error for a missing or wrong API key, no internet, or a message that TextBee rejects
- Shows "Submitted" after sending, because we can't confirm the message was delivered
- History page that lists the messages we tried to send
- Character counter on the message box

## How It Works

1. The user enters a phone number and a message.
2. The form (forms.py) checks both fields and shows an error if something is wrong.
3. If everything is fine, views.py calls send_sms() in sms_service.py.
4. sms_service.py sends the request to TextBee.
5. The result is shown on the page and saved in the History.

## Project Structure

```
sms_project/
├── manage.py
├── requirements.txt
├── .env.example
├── sms_project/        (settings and main urls)
└── sms_app/
    ├── forms.py
    ├── models.py
    ├── sms_service.py
    ├── views.py
    ├── urls.py
    └── templates/sms_app/
        ├── base.html
        ├── send.html
        └── history.html
```

## Installation

1. Create and activate a virtual environment:

```
python -m venv venv
venv\Scripts\activate
```

2. Install the packages:

```
python -m pip install -r requirements.txt
```

3. Copy `.env.example` and name the copy `.env`:

```
copy .env.example .env
```

4. Create the database:

```
python manage.py migrate
```

## Setting Up TextBee

1. Make an account at https://textbee.dev.
2. Install the TextBee app on an Android phone with a SIM card and link it to your account.
3. Copy your API key and your Device ID from the dashboard.
4. Open the `.env` file and fill in your values:

```
DJANGO_SECRET_KEY=your-secret-key
TEXTBEE_API_KEY=your-api-key
TEXTBEE_DEVICE_ID=your-device-id
```

The `.env` file is in `.gitignore`, so it is not uploaded to GitHub.

## Running the App

```
python manage.py runserver
```

Then open http://127.0.0.1:8000/ in your browser.

## Testing

We tested the app by hand using a number we are allowed to send to.

| Test                         | Expected result                                      |  Result   |
| ---------------------------- | ---------------------------------------------------- | ------    |
| Valid number and message     | Shows "Submitted" and the message appears in History |Test1.png  |
| Empty phone number           | "Please enter the recipient's phone number."         |Test1&2.png|
| Empty message                | "Please type a message before sending."              |Test1&2.png|
| Invalid phone number (12345) | "Invalid phone number..."                            |Test3.png  |
| Wrong API key                | "The sending device was not found..."                |Test4.png  |
| Internet turned off          | "Could not connect to the SMS provider..."           |Test5.png  |

## Limitations

- Only Philippine mobile numbers are accepted (09XXXXXXXXX or +639XXXXXXXXX).
- The SMS provider is on free plan so it has message limit.
- There is no login, so it should only be run on your own computer.
- The page uses Bootstrap from the internet, so it needs a connection to look right.
