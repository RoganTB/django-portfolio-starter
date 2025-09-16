from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import EmailMessage
from django.utils import timezone
from django.conf import settings
import os

from .models import WorkExperience, Education, Project, Skill, Message
from .forms import ContactForm


def _rate_limit_ok(request, limit_per_hour=3):
    """Jednoduchý rate-limit přes session: max N odeslání za poslední hodinu."""
    key = "contact_sent_at"
    now = int(timezone.now().timestamp())
    window = 60 * 60

    times = request.session.get(key, [])
    times = [t for t in times if now - t < window]  # only last hour
    ok = len(times) < limit_per_hour

    if ok:
        times.append(now)
        request.session[key] = times
        request.session.modified = True
    return ok


def home(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # rate-limit
            if not _rate_limit_ok(request):
                messages.error(request, "Zkuste to prosím později (příliš mnoho odeslání).")
                return redirect("/#contact")

            # uložení do DB
            msg = Message.objects.create(
                name=form.cleaned_data["name"],
                email=form.cleaned_data["email"],
                message=form.cleaned_data["message"],
            )

            # příjemce bere z ENV (CONTACT_RECIPIENT), jinak DEFAULT_FROM_EMAIL
            recipient = os.getenv("CONTACT_RECIPIENT", settings.DEFAULT_FROM_EMAIL)

            subject = f"Portfolio – zpráva od {msg.name}"
            body = (
                f"Jméno: {msg.name}\n"
                f"E-mail: {msg.email}\n\n"
                f"Zpráva:\n{msg.message}\n"
            )

            email = EmailMessage(
                subject=subject,
                body=body,
                from_email=settings.DEFAULT_FROM_EMAIL,  # explicitně
                to=[recipient],
                reply_to=[msg.email],  # odpověď půjde odesílateli
            )
            email.send(fail_silently=False)

            messages.success(request, "Díky! Zpráva byla odeslána.")
            return redirect("/#contact")
    else:
        form = ContactForm()

    ctx = {
        "experiences": WorkExperience.objects.all().order_by("-start_year", "-end_year"),
        "education": Education.objects.all().order_by("-start_year", "-end_year"),
        "projects": Project.objects.all().order_by("title"),
        "skills": Skill.objects.all().order_by("category", "name"),
        "form": form,
    }
    return render(request, "website/index.html", ctx)