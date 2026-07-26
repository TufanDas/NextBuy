from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail, BadHeaderError
from django.shortcuts import render, redirect

from ..forms import ContactForm


from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail, BadHeaderError
from django.shortcuts import render, redirect

from ..forms import ContactForm


def contact_view(request):
    """
    Handles the Contact Us page.
    GET  -> renders an empty form.
    POST -> validates input, saves it, emails a notification, then
            redirects (Post/Redirect/Get) so a page refresh doesn't
            resubmit the form.
    """
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            contact_message = form.save()

            # Notify the store owner by email. Wrapped in try/except so a
            # misconfigured email backend never breaks the user's experience —
            # the message is already saved in the database either way.
            try:
                send_mail(
                    subject=f"New contact form message: {contact_message.subject or 'No subject'}",
                    message=(
                        f"Name: {contact_message.name}\n"
                        f"Email: {contact_message.email}\n"
                        f"Phone: {contact_message.phone or '-'}\n\n"
                        f"{contact_message.message}"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.CONTACT_FORM_RECEIVER_EMAIL],
                    fail_silently=True,
                )
            except BadHeaderError:
                pass

            messages.success(request, "Thanks for reaching out! We'll get back to you within 24 hours.")
            return redirect("contact")

        messages.error(request, "Please fix the errors below and try again.")
    else:
        form = ContactForm()

    return render(request, "accounts/contact.html", {"form": form})



