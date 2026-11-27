IBRAHIM ZARPOSH — DJANGO STORE PROJECT

IMPORTANT:
This is a complete replacement starter project. It does not merge automatically with your old folder/database.
Keep a backup of your old project before using this one. Existing products and old orders will not transfer automatically.

SETUP (Windows PowerShell):
1. Extract this ZIP.
2. Open the extracted folder in VS Code.
3. Open Terminal in the folder containing manage.py.
4. Create/activate a virtual environment if needed:
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   If PowerShell blocks activation, run:
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   then activate again.
5. Install packages:
   py -m pip install -r requirements.txt
6. Create database tables:
   py manage.py migrate
7. Create your admin login:
   py manage.py createsuperuser
8. Start website:
   py manage.py runserver

PAGES:
Website: http://127.0.0.1:8000/
Django Admin: http://127.0.0.1:8000/django-admin/

ADMIN:
- Add categories and products.
- Orders: see customer name, phone, WhatsApp, email, full address, city, postal code, notes, payment method, items, total and status.
- Store settings: set WhatsApp number and upload homepage banner image.
The WhatsApp number is prefilled as 923040403282 (Pakistan format for 03040403282).

HOW TO ADD HOMEPAGE PHOTO:
Django Admin → Store settings → upload Homepage banner → Save.
HOW TO CHANGE WHATSAPP:
Django Admin → Store settings → WhatsApp number → Save.

NOTE:
This is a local development starter, not a finished production deployment. Before launch, configure hosting, HTTPS, secure secrets, production database/media storage, backups, privacy/returns/delivery policies and test checkout. Customer contact details are personal data; only authorized staff should access them.
