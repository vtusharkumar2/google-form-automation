 Google Form Automation - Python Selenium

## What this project does
This is a small project where I used Python and Selenium to:

1. Open a Google Form.
2. Fill all the required fields (Name, Contact, Email, Address, Pin Code, Date of Birth, Gender, Captcha).
3. Submit the form.
4. Take a screenshot of the confirmation page.
5. Send an email with the screenshot and my resume attached.

---

## Files

- **form_fill.py** → Fills and submits the Google Form automatically and saves a screenshot.
- **send_email.py** → Sends the email with attachments (confirmation screenshot + resume).
- **confirmation.png** → Screenshot after submitting the form.
- **resume.pdf** → My resume.

---

## How to run

1. Install Selenium if not already installed:
```bash
pip install selenium


2. Run the form filling script:

python form_fill.py


It will fill the form and save confirmation.png.

Run the email script:

Replace EMAIL_ADDRESS and EMAIL_PASSWORD in send_email.py.  ("note: use gmail app password withour spaces")

Then run:

python send_email.py


Notes

Make sure you have a 16-character Gmail App Password (no spaces).

This project is simple and beginner-friendly.

Author

Tushar Kumar
vtusharkumar@gmail.com
https://github.com/vtusharkumar2"# google-form-automation" 
