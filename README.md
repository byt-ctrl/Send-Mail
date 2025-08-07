# Clean Email Sender

A simple, clean, and interactive command-line email sender for Gmail. It uses secure authentication via Google App Passwords and supports sending personalized emails to single or multiple recipients with attachments.

## Features

- **Interactive CLI**: Guides you through every step, from adding recipients to attaching files.
- **Secure Authentication**: Uses Gmail's **App Passwords**, so you don't have to expose your main Google account password.
- **Single or Multiple Recipients**: Easily send an email to one person or a list of people.
- **Attachments**: Add multiple file attachments to your emails (with a 25MB size check per file).
- **Personalization**: Use placeholders like `{name}`, `{email}`, and `{num}` in the subject and body for personalized bulk emails.
- **Color-Coded UI**: Uses `colorama` for a more readable and user-friendly terminal experience.
- **Sending Summary**: Shows a summary of the email campaign before sending and asks for final confirmation.
- **Results Tracking**: Reports the number of successfully sent and failed emails, along with a success rate.
- **Spam Prevention**: Includes a small, randomized delay between sending emails to avoid being flagged by spam filters.

## Prerequisites

- Python 3.x
- `colorama` library (optional, for colored terminal output). You can install it via pip:
  ```sh
  pip install colorama
  ```

## Gmail Setup (Required)

To use this script, you **must** generate a 16-character App Password for your Google Account. This is more secure than using your regular password.

1.  Go to your Google Account: myaccount.google.com
2.  Navigate to **Security**.
3.  Under "How you sign in to Google," click on **2-Step Verification** and enable it if you haven't already.
4.  Go back to the Security page and click on **App passwords**.
5.  Under "Select app," choose **Mail**.
6.  Under "Select device," choose **Other (Custom name)** and give it a name like "Python Email Sender".
7.  Click **Generate**.
8.  Google will provide a 16-character password. **Copy this password.** You will use it when the script prompts for your "App Password".

    

## How to Run

1.  Clone or download the `email-sender.py` script.
2.  Open your terminal or command prompt.
3.  Navigate to the directory where you saved the file.
4.  Run the script using Python:
    ```sh
    python email-sender.py
    ```
5.  The script will then guide you through the following steps:
    -   Entering recipient email addresses.
    -   Writing the email subject and body.
    -   Adding any file attachments.
    -   Entering your Gmail address and the 16-character App Password you generated.

## Personalization Placeholders

You can use the following placeholders in your email's **subject** and **body** to personalize each message:

-   `{name}`: Replaced with the part of the recipient's email address before the `@`.
    -   *Example*: For `om.patel@example.com`, `{name}` becomes `om.patel`.
-   `{email}`: Replaced with the full recipient's email address.
    -   *Example*: `om.patel@example.com`.
-   `{num}`: Replaced with the sequential number of the email in the sending queue (starting from 1).

### Example Usage

**Subject:**

```
Meeting Follow-up #{num} for {name}
```

**Body:**

```
Hi {name},

This is a follow-up regarding our meeting. A copy of this message has been sent to {email}.

Thanks!
```

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## License

This project is open source and available under the MIT License.