# Code Walkthrough: Email Sender

This document provides a detailed breakdown of the `email-sender.py` script, explaining its structure, dependencies, and the logic behind each method in the `EmailSender` class.

## Overall Structure

The script is organized into a single class, `EmailSender`, which encapsulates all the functionality and state (like sent/failed email counts). This object-oriented approach keeps the code clean and organized. A `main()` function at the end instantiates this class and starts the application.

## Dependencies

-   **Standard Libraries**:
    -   `smtplib`: The core library for sending emails using the Simple Mail Transfer Protocol (SMTP).
    -   `ssl`: Used to create a secure, encrypted SSL/TLS connection to the Gmail SMTP server.
    -   `time`: Used to pause the script between sending multiple emails to avoid being flagged as spam.
    -   `mimetypes`: Helps guess the MIME type (e.g., `image/jpeg`, `application/pdf`) of file attachments.
    -   `pathlib`: Provides a modern, object-oriented interface for handling filesystem paths, making file operations cleaner and more reliable.
    -   `email.message.EmailMessage`: A modern and flexible class for creating complex email messages, including headers, body, and attachments.
    -   `getpass`: Allows for securely prompting the user for a password without echoing the characters to the terminal.
    -   `random`: Used to generate a random delay duration between sending emails.
-   **Third-Party Library**:
    -   `colorama`: An optional library for producing colored terminal text, which greatly improves the user interface's readability. The script includes a fallback mechanism to ensure it runs without errors if `colorama` is not installed.

---

## `EmailSender` Class Breakdown

### `__init__(self)`
The constructor initializes the state for an `EmailSender` instance.
-   `self.sent = 0`: A counter for successfully sent emails.
-   `self.failed = 0`: A counter for failed email attempts.

### UI and Helper Methods
-   **`print_color(self, text, color)`**: A utility function to print colored text to the console. It gracefully handles cases where `colorama` is not installed by using a blank dummy class.
-   **`print_header(self)`**: Prints a static, decorative header for the application.
-   **`show_gmail_setup(self)`**: Prints the crucial instructions for generating a Google App Password. This is a critical usability feature.

### User Input Methods
-   **`get_emails(self)`**:
    -   Prompts the user to choose between a single recipient or multiple recipients.
    -   For multiple recipients, it reads emails one per line until the user enters a blank line.
    -   It performs a basic validation check (`"@" in email`).
    -   If no emails are entered, it calls itself recursively to re-prompt the user.

-   **`get_message(self)`**:
    -   Asks for the email's subject and body.
    -   Provides default content if the user leaves either field blank.
    -   For the body, it allows for multi-line input by continuing to read lines until the user presses Enter twice consecutively.

-   **`add_attachments(self)`**:
    -   Enters a loop asking for file paths. The loop breaks when the user enters a blank line.
    -   Uses `pathlib.Path` to validate if the file exists.
    -   Checks the file size against Gmail's approximate 25MB limit (`25 * 1024 * 1024` bytes) to prevent `smtplib` errors with oversized attachments.

-   **`get_credentials(self)`**:
    -   Calls `show_gmail_setup()` first to ensure the user knows what password to use.
    -   Prompts for the sender's Gmail address and the 16-character App Password using `getpass.getpass()` for security.
    -   It conveniently appends `@gmail.com` if the user omits it.

### Core Logic Methods

-   **`create_message(self, sender_email, recipient, subject, body, attachments, index)`**:
    -   This method constructs a single `EmailMessage` object for one recipient.
    -   **Personalization**: It replaces placeholders (`{name}`, `{email}`, `{num}`) in the subject and body with recipient-specific data.
    -   It sets the essential `From`, `To`, and `Subject` headers.
    -   It attaches the plain text body using `msg.set_content()`.
    -   It iterates through the list of attachment paths. For each file, it:
        1.  Opens the file in binary read mode (`'rb'`).
        2.  Guesses the file's MIME type (e.g., `image/jpeg`).
        3.  Defaults to `application/octet-stream` if the type cannot be guessed.
        4.  Attaches the file data to the message using `msg.add_attachment()`.

-   **`send_emails(self, ...)`**:
    -   This is the main engine of the script. It handles the connection and sending loop.
    -   **Connection**: It connects to Gmail's SMTP server (`smtp.gmail.com`) on port `587` (the standard port for TLS).
        1.  `server.ehlo()`: Initiates the conversation with the server.
        2.  `server.starttls()`: Upgrades the connection to be secure and encrypted using TLS.
        3.  `server.login()`: Authenticates using the provided email and App Password.
    -   **Error Handling**: The connection logic is wrapped in a `try...except` block to catch `SMTPAuthenticationError` (for bad passwords) and other connection exceptions, providing user-friendly error messages.
    -   **Sending Loop**:
        1.  It iterates through the list of recipient emails using `enumerate` to get both the index and the email.
        2.  Inside the loop, it calls `create_message()` to build the personalized email.
        3.  It sends the message with `server.send_message(msg)`.
        4.  It increments the `self.sent` or `self.failed` counter.
        5.  **Rate Limiting**: It calls `time.sleep(random.uniform(1, 3))` to pause for 1-3 seconds between sends. This is a crucial step to make the sending behavior seem more human and avoid being rate-limited or blocked by Gmail for suspicious activity.
    -   **Cleanup**: It properly closes the connection to the server with `server.quit()`.

-   **`show_results(self)`**:
    -   After the sending process is complete, this method prints a final report showing the total, sent, and failed counts, along with a calculated success rate.

### `run(self)`

This is the main orchestrator method.
-   It calls all the `get_*` methods in sequence to gather the necessary data from the user.
-   It prints a summary of the pending operation (recipient count, subject, etc.) and asks for a final `y/n` confirmation. This is a safeguard against accidental sends.
-   If confirmed, it calls `send_emails()` to start the process.
-   The entire method is wrapped in a `try...except KeyboardInterrupt` block, allowing the user to gracefully exit the program at any time by pressing `Ctrl+C`.

---

## `main()` Function

This is the entry point of the script.

```python
def main() :
    sender=EmailSender()
    sender.run()

main()
```

It performs two simple actions:
1.  Creates an instance of the `EmailSender` class.
2.  Calls the `run()` method on that instance to start the application.

This structure ensures that the script only runs when executed directly.