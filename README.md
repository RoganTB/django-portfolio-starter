# Django Portfolio Starter

Lehká šablona osobního portfolia v **Django 5**.  
Obsahuje responzivní layout, dark/light přepínač, jednoduchý JS (smooth-scroll, lightbox), kontaktní formulář s ochranou (honeypot + rate-limit) a čistou strukturu šablon/static.

![screenshot](website/static/website/images/screenshot.png)

---

## Vlastnosti
- 🚀 Django 5, SQLite (out-of-the-box)
- 🎨 Moderní CSS, žádné velké JS frameworky
- 🌓 Dark / light režim (lokální uložení, sledování systému)
- 🖼️ Lehký **lightbox** (čistý JS)
- ✉️ **Kontakt**: honeypot + jednoduchý **rate-limit**, v devu posílá do **konzole**
- 🔧 Konfigurace přes `.env` (python-dotenv)
- 📁 Čitelné rozdělení: `website/templates`, `website/static`, `website/forms`, …

---

## Požadavky
- Python 3.11+ (doporučeno)
- pip / venv

## Rychlý start (Windows / PowerShell)
```powershell
# 1) vytvoř a aktivuj venv
py -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2) závislosti
python -m pip install -r requirements.txt

# 3) .env
Copy-Item .env.example .env
# -> otevři .env a doplň DJANGO_SECRET_KEY (vygeneruj:)
python -c "import secrets; print(secrets.token_urlsafe(50))"

# 4) migrace + (volitelně) admin účet
python manage.py migrate
python manage.py createsuperuser  # Enter přijme výchozí uživatelské jméno

# 5) spuštění
python manage.py runserver 8001