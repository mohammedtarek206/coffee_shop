# دليل النشر على PythonAnywhere

## الخطوات المطلوبة:

### 1. إنشاء حساب على PythonAnywhere
- اذهب إلى https://www.pythonanywhere.com
- سجل حساب جديد (مجاني)

### 2. رفع الملفات
- استخدم Files tab في PythonAnywhere
- أنشئ مجلد جديد باسم `coffee_shop`
- ارفع جميع الملفات التالية:
  - `app.py`
  - `wsgi.py`
  - `init_products.py`
  - `requirements.txt`
  - مجلد `static/` (كامل)
  - مجلد `templates/` (كامل)

### 3. تثبيت المكتبات
- افتح Bash console في PythonAnywhere
- نفذ الأوامر التالية:
```bash
cd ~/coffee_shop
pip3.10 install --user -r requirements.txt
```

### 4. تهيئة قاعدة البيانات
- في Bash console:
```bash
cd ~/coffee_shop
python3.10 init_products.py
```

### 5. تحديث ملف wsgi.py
- افتح ملف `wsgi.py`
- استبدل `yourusername` باسم المستخدم الخاص بك في PythonAnywhere
- مثال: إذا كان اسم المستخدم `mohamed123`، استبدل:
  ```python
  path = '/home/mohamed123/coffee_shop'
  ```

### 6. إعداد Web App
- اذهب إلى Web tab في PythonAnywhere
- اضغط على "Add a new web app"
- اختر Flask
- اختر Python 3.10
- في "WSGI configuration file" حدد المسار:
  `/home/yourusername/coffee_shop/wsgi.py`
- احفظ التغييرات

### 7. تحديث WSGI Configuration
- في Web tab، اضغط على "WSGI configuration file"
- تأكد من أن الكود يشير إلى:
  ```python
  from app import app as application
  ```
- احفظ الملف

### 8. إعادة تحميل التطبيق
- في Web tab، اضغط على زر "Reload" الأخضر

### 9. الوصول للتطبيق
- سيكون الرابط: `https://yourusername.pythonanywhere.com`
- للعملاء: `https://yourusername.pythonanywhere.com`
- للأدمن: `https://yourusername.pythonanywhere.com/admin/login`
  - اسم المستخدم: `admin`
  - كلمة المرور: `admin123`

## ملاحظات مهمة:

1. **قاعدة البيانات**: قاعدة البيانات SQLite ستُحفظ في مجلد المشروع
2. **الملفات الثابتة**: تأكد من رفع مجلد `static` كاملاً
3. **القالب**: تأكد من رفع مجلد `templates` كاملاً
4. **Secret Key**: في الإنتاج، غيّر `secret_key` في `app.py` إلى قيمة عشوائية آمنة

## تحديث Secret Key:
افتح `app.py` واستبدل:
```python
app.secret_key = 'your-secret-key-change-this-in-production'
```
بـ:
```python
import secrets
app.secret_key = secrets.token_hex(32)
```

## استكشاف الأخطاء:

- إذا ظهرت أخطاء، تحقق من:
  1. جميع الملفات موجودة في المسار الصحيح
  2. المكتبات مثبتة بشكل صحيح
  3. قاعدة البيانات تم تهيئتها
  4. WSGI configuration صحيح
  5. المسارات في wsgi.py صحيحة

## تحديث التطبيق:
عند تحديث الملفات:
1. ارفع الملفات الجديدة
2. اذهب إلى Web tab
3. اضغط على "Reload"

