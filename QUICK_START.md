# ⚡ دليل النشر السريع - PythonAnywhere

## 📦 الخطوة 1: رفع الملفات

ارفع هذه الملفات والمجلدات إلى `~/coffee_shop/`:

```
coffee_shop/
├── app.py
├── wsgi.py ⭐
├── init_products.py
├── requirements.txt
├── check_files.py
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       ├── admin.js
│       ├── cart.js
│       ├── main.js
│       ├── menu.js
│       └── order.js
└── templates/
    ├── admin.html
    ├── admin_login.html
    ├── cart.html
    ├── index.html
    ├── invoice.html
    ├── menu.html
    └── order.html
```

## 🚀 الخطوة 2: الأوامر (انسخها كلها)

افتح **Bash Console** في PythonAnywhere وانسخ:

```bash
cd ~/coffee_shop && \
python3.10 check_files.py && \
pip3.10 install --user -r requirements.txt && \
python3.10 init_products.py && \
echo "✅ تم! الآن حدّث wsgi.py"
```

## ⚙️ الخطوة 3: تحديث wsgi.py

1. افتح `wsgi.py`
2. غيّر: `path = '/home/yourusername/coffee_shop'`
3. إلى: `path = '/home/YOURUSERNAME/coffee_shop'` (اسم المستخدم الحقيقي)

## 🌐 الخطوة 4: Web App

1. **Web tab** → **Add a new web app**
2. اختر: **Flask** + **Python 3.10**
3. WSGI file: `/home/YOURUSERNAME/coffee_shop/wsgi.py`
4. **Reload**

## ✅ جاهز!

- العملاء: `https://YOURUSERNAME.pythonanywhere.com`
- الأدمن: `https://YOURUSERNAME.pythonanywhere.com/admin/login`
  - `admin` / `admin123`

---

**ملاحظة:** استبدل `YOURUSERNAME` في جميع الأماكن باسم المستخدم الخاص بك!

