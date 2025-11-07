"""
سكريبت مساعد لإعداد المشروع على PythonAnywhere
قم بتشغيل هذا الملف في Bash console بعد رفع الملفات
"""
import os
import sys
import subprocess

def print_step(step_num, description):
    """طباعة خطوة مع تنسيق"""
    print(f"\n{'='*60}")
    print(f"الخطوة {step_num}: {description}")
    print(f"{'='*60}\n")

def run_command(command, description):
    """تنفيذ أمر في terminal"""
    print(f"📌 {description}")
    print(f"   الأمر: {command}\n")
    return command

def main():
    print("="*60)
    print("  إعداد نظام القنصل على PythonAnywhere")
    print("="*60)
    
    # الخطوة 1: التحقق من الموقع
    print_step(1, "التحقق من الموقع الحالي")
    current_dir = os.getcwd()
    print(f"المجلد الحالي: {current_dir}")
    
    if 'coffee_shop' not in current_dir:
        print("⚠️  تحذير: يبدو أنك لست في مجلد coffee_shop")
        print("   انتقل إلى مجلد المشروع أولاً:")
        print("   cd ~/coffee_shop")
        return
    
    # الخطوة 2: تثبيت المكتبات
    print_step(2, "تثبيت المكتبات المطلوبة")
    install_cmd = run_command(
        "pip3.10 install --user -r requirements.txt",
        "تثبيت المكتبات من requirements.txt"
    )
    print("✅ نفذ الأمر أعلاه في terminal")
    
    # الخطوة 3: تهيئة قاعدة البيانات
    print_step(3, "تهيئة قاعدة البيانات")
    init_cmd = run_command(
        "python3.10 init_products.py",
        "إنشاء قاعدة البيانات وإضافة المنتجات"
    )
    print("✅ نفذ الأمر أعلاه في terminal")
    
    # الخطوة 4: التحقق من الملفات
    print_step(4, "التحقق من الملفات المطلوبة")
    required_files = [
        'app.py',
        'wsgi.py',
        'init_products.py',
        'requirements.txt'
    ]
    
    required_dirs = [
        'static',
        'templates'
    ]
    
    print("\nالملفات المطلوبة:")
    for file in required_files:
        exists = os.path.exists(file)
        status = "✅" if exists else "❌"
        print(f"  {status} {file}")
    
    print("\nالمجلدات المطلوبة:")
    for dir in required_dirs:
        exists = os.path.isdir(dir)
        status = "✅" if exists else "❌"
        print(f"  {status} {dir}/")
    
    # الخطوة 5: تحديث wsgi.py
    print_step(5, "تحديث ملف wsgi.py")
    print("⚠️  مهم: افتح ملف wsgi.py وحدّث المسار:")
    print("   استبدل 'yourusername' باسم المستخدم الخاص بك")
    print("   مثال: '/home/mohamed123/coffee_shop'")
    
    # الخطوة 6: إعداد Web App
    print_step(6, "إعداد Web App في PythonAnywhere")
    print("1. اذهب إلى Web tab")
    print("2. اضغط 'Add a new web app'")
    print("3. اختر Flask و Python 3.10")
    print("4. في WSGI configuration file:")
    print("   /home/YOURUSERNAME/coffee_shop/wsgi.py")
    print("5. احفظ")
    print("6. اضغط Reload")
    
    # الخطوة 7: الوصول
    print_step(7, "الوصول للتطبيق")
    print("✅ بعد إكمال الخطوات:")
    print("   للعملاء: https://YOURUSERNAME.pythonanywhere.com")
    print("   للأدمن: https://YOURUSERNAME.pythonanywhere.com/admin/login")
    print("   (admin / admin123)")
    
    print("\n" + "="*60)
    print("✅ اكتمل الإعداد!")
    print("="*60)

if __name__ == "__main__":
    main()

