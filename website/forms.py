from django import forms
from django.utils import timezone

class ContactForm(forms.Form):
    name = forms.CharField(label="Jméno", max_length=120)
    email = forms.EmailField(label="E-mail")
    message = forms.CharField(label="Zpráva", widget=forms.Textarea(attrs={"rows": 5}))

    # Anti-bot: honeypot + čas
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={"autocomplete": "off", "tabindex": "-1", "aria-hidden": "true"})
    )
    started = forms.IntegerField(widget=forms.HiddenInput)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # předvyplň čas startu (unix timestamp, sekundy)
        if "started" not in self.initial:
            self.initial["started"] = int(timezone.now().timestamp())
        self.fields["started"].initial = self.initial["started"]
        # přidej třídy pro hezčí vzhled (nechávám minimalisticky)
        for name in ("name", "email", "message"):
            self.fields[name].widget.attrs.setdefault("class", "input")

    def clean_website(self):
        # honeypot musí zůstat prázdný
        val = self.cleaned_data.get("website", "")
        if val:
            raise forms.ValidationError("Neplatná hodnota.")
        return val

    def clean_started(self):
        # formulář nesmí být odeslán "instantně" ani moc pozdě
        started = self.cleaned_data.get("started") or 0
        now = int(timezone.now().timestamp())
        delta = now - int(started)
        if delta < 3:            # méně než 3 s => bot
            raise forms.ValidationError("Odesláno příliš rychle.")
        if delta > 60 * 30:      # víc než 30 minut => neplatné
            raise forms.ValidationError("Formulář vypršel, zkuste to znovu.")
        return started