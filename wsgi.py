"""
ملف WSGI للنشر على PythonAnywhere

⚠️ مهم جداً: استبدل 'yourusername' باسم المستخدم الخاص بك!
"""
import sys
import os

# ============================================================
# ⚠️ غيّر هذا السطر! استبدل 'yourusername' باسم المستخدم
# ============================================================
path = '/home/yourusername/coffee_shop'
# ============================================================

# إضافة المسار إلى Python path
if path not in sys.path:
    sys.path.insert(0, path)

# تغيير المجلد الحالي
os.chdir(path)

# استيراد التطبيق وتهيئة قاعدة البيانات
from app import app, init_db

# تهيئة قاعدة البيانات عند التحميل
try:
    init_db()
except Exception as e:
    print(f"ملاحظة: {e}")

# تعيين التطبيق (مطلوب من PythonAnywhere)
application = app
