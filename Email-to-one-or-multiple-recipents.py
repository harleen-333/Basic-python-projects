# write a Python program that can send emails to one or multiple recipients using an email account.
import smtplib

sender_email = "person@gmail.com"
receiver_email = ["person1@gmail.com, person2@gmail.com"]
password = "abcdefghijklmnop"

subject = 'pyhton test email'

body = 'hi, sending you test code for python'

email_message = f"subject: {subject}\n\n{body}"

try:
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email, password)  
        server.sendmail(sender_email, receiver_email, email_message)
        print("email sent successfully")
except Exception as e:
    print("An error occurred:", e)
        


