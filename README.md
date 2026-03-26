# PDP Junior — Yangilangan Django Loyiha

## Loyiha tuzilmasi

```
pdp_junior_new/
├── app/
│   ├── migrations/        # DB migratsiyalari
│   ├── static/
│   │   ├── css/
│   │   │   ├── main.css   # Asosiy stillar
│   │   │   └── extra.css  # Qo'shimcha stillar
│   │   └── js/
│   │       └── main.js    # JavaScript
│   ├── templates/
│   │   ├── base.html      # Asosiy template
│   │   ├── index.html     # Bosh sahifa
│   │   ├── courses.html   # Kurslar ro'yxati
│   │   ├── course_detail.html  # Kurs tafsiloti
│   │   ├── mentors.html   # Mentorlar
│   │   ├── portfolio.html # Portfolio
│   │   ├── team.html      # Jamoa
│   │   └── contact.html   # Bog'lanish
│   ├── admin.py           # Admin panel
│   ├── apps.py
│   ├── forms.py           # Django forms
│   ├── models.py          # DB modellari
│   └── views.py           # View-lar
├── root/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
└── README.md
```

## O'rnatish va ishga tushirish

### 1. Virtual muhit yarating
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# yoki
venv\Scripts\activate     # Windows
```

### 2. Kutubxonalarni o'rnating
```bash
pip install -r requirements.txt
```

### 3. Migratsiyalarni bajaring
```bash
python manage.py migrate
```

### 4. Superuser yarating
```bash
python manage.py createsuperuser
```

### 5. Static fayllarni to'plang
```bash
python manage.py collectstatic
```

### 6. Serverni ishga tushiring
```bash
python manage.py runserver
```

## URL-lar

| URL | Sahifa |
|-----|--------|
| `/` | Bosh sahifa |
| `/courses/` | Kurslar ro'yxati |
| `/courses/<slug>/` | Kurs tafsiloti |
| `/mentors/` | Mentorlar |
| `/portfolio/` | Portfolio |
| `/team/` | Jamoa |
| `/contact/` | Bog'lanish formasi |
| `/admin/` | Admin panel |

## Admin panelda ma'lumot kiritish

1. `/admin/` ga kiring
2. **Courses** bo'limida kurslarni qo'shing
3. **Mentors** bo'limida mentorlarni qo'shing
4. **Team Members** bo'limida jamoa a'zolarini qo'shing
5. **Students** bo'limida portfolio loyihalarini qo'shing
6. **Reviews** bo'limida fikrlarni qo'shing

## Eski loyihadan farqlari

| Eski | Yangi |
|------|-------|
| 1 model (Contact) | 6 model |
| Hardcoded HTML | Dynamic DB content |
| TemplateView | ListView, DetailView, FormView |
| Yo'q | Admin panel (full) |
| Yo'q | Filter by course (portfolio) |
| Yo'q | Slug-based URLs |
| Yo'q | Messages framework |
| Sodda CSS | Zamonaviy dizayn + animatsiyalar |
| Yo'q | Mobile responsive |
| Yo'q | FAQ accordion |
| Yo'q | SEO meta tags |
