# 🚀 دليل النشر على PythonAnywhere

## 📋 المتطلبات
- حساب على [PythonAnywhere](https://www.pythonanywhere.com) (مجاني)
- جميع ملفات المشروع

---

## 📦 الخطوة 1: رفع الملفات

### الملفات المطلوبة:
```
coffee_shop/
├── app.py
├── wsgi.py          ⭐ (جديد - مهم جداً!)
├── init_products.py
├── requirements.txt
├── static/
│   ├── css/
│   └── js/
└── templates/
    ├── admin.html
    ├── admin_login.html
    ├── cart.html
    ├── index.html
    ├── invoice.html
    ├── menu.html
    └── order.html
```

### طريقة الرفع:
1. اذهب إلى **Files** tab في PythonAnywhere
2. أنشئ مجلد جديد باسم `coffee_shop`
3. ارفع جميع الملفات والمجلدات المذكورة أعلاه

---

## 🔧 الخطوة 2: تثبيت المكتبات

1. افتح **Bash console** في PythonAnywhere
2. نفذ الأوامر التالية:

```bash
cd ~/coffee_shop
pip3.10 install --user -r requirements.txt
```

---

## 🗄️ الخطوة 3: تهيئة قاعدة البيانات

في نفس Bash console:

```bash
python3.10 init_products.py
```

هذا سينشئ قاعدة البيانات ويضيف المنتجات الأساسية.

---

## ⚙️ الخطوة 4: تحديث ملف wsgi.py

1. افتح ملف `wsgi.py` في PythonAnywhere
2. ابحث عن السطر:
   ```python
   path = '/home/yourusername/coffee_shop'
   ```
3. استبدل `yourusername` باسم المستخدم الخاص بك

**مثال:**
- إذا كان اسم المستخدم: `mohamed123`
- غيّر إلى: `path = '/home/mohamed123/coffee_shop'`

---

## 🌐 الخطوة 5: إعداد Web App

1. اذهب إلى **Web** tab في PythonAnywhere
2. اضغط على **"Add a new web app"**
3. اختر:
   - ✅ **Flask**
   - ✅ **Python 3.10**
4. في حقل **"WSGI configuration file"**:
   - اكتب: `/home/YOURUSERNAME/coffee_shop/wsgi.py`
   - (استبدل YOURUSERNAME باسم المستخدم)
5. احفظ

---

## 📝 الخطوة 6: تحديث WSGI Configuration

1. في **Web** tab، اضغط على **"WSGI configuration file"**
2. تأكد من أن الملف يحتوي على:
   ```python
   from app import app as application
   ```
3. إذا كان مختلفاً، استبدله بالكود الصحيح
4. احفظ الملف

---

## 🔄 الخطوة 7: إعادة تحميل التطبيق

1. في **Web** tab
2. اضغط على زر **"Reload"** الأخضر
3. انتظر حتى يظهر ✅

---

## ✅ الخطوة 8: الوصول للتطبيق

### للعملاء:
```
https://YOURUSERNAME.pythonanywhere.com
```

### للأدمن:
```
https://YOURUSERNAME.pythonanywhere.com/admin/login
```
- **اسم المستخدم:** `admin`
- **كلمة المرور:** `admin123`

---

## 🔒 تحسين الأمان (اختياري)

### تغيير Secret Key:

1. افتح `app.py`
2. استبدل:
   ```python
   app.secret_key = 'your-secret-key-change-this-in-production'
   ```
3. بـ:
   ```python
   import secrets
   app.secret_key = secrets.token_hex(32)
   ```

---

## 🐛 استكشاف الأخطاء

### المشكلة: التطبيق لا يعمل
✅ **الحل:**
- تحقق من أن جميع الملفات موجودة
- تحقق من مسار `wsgi.py` صحيح
- تحقق من أن المكتبات مثبتة
- راجع Error log في Web tab

### المشكلة: قاعدة البيانات فارغة
✅ **الحل:**
- نفذ `python3.10 init_products.py` مرة أخرى

### المشكلة: الصفحات لا تظهر بشكل صحيح
✅ **الحل:**
- تأكد من رفع مجلد `static/` كاملاً
- تأكد من رفع مجلد `templates/` كاملاً

### المشكلة: خطأ في WSGI
✅ **الحل:**
- تحقق من المسار في `wsgi.py`
- تأكد من أن `application = app` موجود

---

## 📝 ملاحظات مهمة

1. **قاعدة البيانات:** SQLite ستُحفظ في مجلد المشروع
2. **الملفات الثابتة:** تأكد من رفع `static/` و `templates/` كاملة
3. **التحديثات:** عند تحديث الملفات، اضغط **Reload** في Web tab
4. **النسخ الاحتياطي:** احفظ نسخة من قاعدة البيانات بانتظام

---

## 🎉 مبروك!

التطبيق الآن متاح على الإنترنت! 🚀

---

## 📞 الدعم

إذا واجهت مشاكل، راجع:
- [PythonAnywhere Documentation](https://help.pythonanywhere.com/)
- ملف `pythonanywhere_setup.md` للمزيد من التفاصيل

