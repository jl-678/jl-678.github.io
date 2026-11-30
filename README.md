# jl-678.github.io
Personal Website

## Contact form

The homepage's contact links open `contact.html`, which offers a direct email
link and a form. Both use **jay@jlivens.com**. Form submissions are processed
by [FormSubmit](https://formsubmit.co/documentation); no SMTP credentials,
secret config file, or server-side code are needed.

### One-time activation

1. Publish the changes to GitHub Pages using the normal commit/push workflow.
2. Open `https://jlivens.com/contact.html` and submit a test message.
3. Check **jay@jlivens.com** (including spam) for FormSubmit's activation email
   and click its confirmation link.
4. Submit another test message and verify that it arrives with the sender's
   name, email, subject, and message. Reply-To uses the visitor's email address.
5. Verify that the button shows "Sending…", followed by a "Message sent" popup
   and inline confirmation after FormSubmit accepts the request.

The form uses native browser validation and a hidden honeypot field. JavaScript
posts to FormSubmit's AJAX endpoint and checks both the HTTP status and its
`success` field (which may be a boolean or string). A failure, activation error,
or 20-second timeout displays an error and preserves the message. The button is
disabled while sending to prevent duplicate clicks. Acceptance by FormSubmit
does not independently confirm delivery to the inbox.

Without JavaScript, the native POST form still works with FormSubmit's default
spam check and redirects to `https://jlivens.com/thanks.html` after submission.
The email address remains visible and copyable for
visitors who cannot open `mailto:` links or use the form service. Submissions
are handled by a third party, disclosed next to the submit button.

If the site's domain changes, update the fallback form's absolute `_next` URL in
`contact.html`. Delivery depends on FormSubmit and requires activation; local
HTML checks alone cannot verify inbox delivery. Preview over HTTP rather than
opening the HTML as a `file://` URL, for example with `python3 -m http.server`.

GitHub Pages serves static files and cannot securely run SMTP code. Never put
SMTP credentials in HTML, JavaScript, or any published file. Using your own SMTP
in the future requires a separately hosted backend and secrets stored there.
