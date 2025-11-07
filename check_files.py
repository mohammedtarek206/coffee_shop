"""
سكريبت للتحقق من وجود جميع الملفات المطلوبة للنشر
"""
import os

def check_file(filepath, required=True):
    """التحقق من وجود ملف"""
    exists = os.path.exists(filepath)
    status = "✅" if exists else ("❌" if required else "⚠️")
    return exists, status

def check_dir(dirpath, required=True):
    """التحقق من وجود مجلد"""
    exists = os.path.isdir(dirpath)
    status = "✅" if exists else ("❌" if required else "⚠️")
    return exists, status

def main():
    print("="*60)
    print("  فحص ملفات المشروع للنشر على PythonAnywhere")
    print("="*60)
    
    all_ok = True
    
    # الملفات الأساسية
    print("\n📄 الملفات الأساسية:")
    files = [
        ('app.py', True),
        ('wsgi.py', True),
        ('init_products.py', True),
        ('requirements.txt', True),
        ('.gitignore', False),
    ]
    
    for filepath, required in files:
        exists, status = check_file(filepath, required)
        print(f"  {status} {filepath}")
        if required and not exists:
            all_ok = False
    
    # المجلدات
    print("\n📁 المجلدات:")
    dirs = [
        ('static', True),
        ('static/css', True),
        ('static/js', True),
        ('templates', True),
    ]
    
    for dirpath, required in dirs:
        exists, status = check_dir(dirpath, required)
        print(f"  {status} {dirpath}/")
        if required and not exists:
            all_ok = False
    
    # ملفات CSS
    print("\n🎨 ملفات CSS:")
    css_files = [
        'static/css/style.css',
    ]
    
    for filepath in css_files:
        exists, status = check_file(filepath, True)
        print(f"  {status} {filepath}")
        if not exists:
            all_ok = False
    
    # ملفات JavaScript
    print("\n📜 ملفات JavaScript:")
    js_files = [
        'static/js/admin.js',
        'static/js/cart.js',
        'static/js/main.js',
        'static/js/menu.js',
        'static/js/order.js',
    ]
    
    for filepath in js_files:
        exists, status = check_file(filepath, True)
        print(f"  {status} {filepath}")
        if not exists:
            all_ok = False
    
    # ملفات Templates
    print("\n📋 ملفات Templates:")
    template_files = [
        'templates/admin.html',
        'templates/admin_login.html',
        'templates/cart.html',
        'templates/index.html',
        'templates/invoice.html',
        'templates/menu.html',
        'templates/order.html',
    ]
    
    for filepath in template_files:
        exists, status = check_file(filepath, True)
        print(f"  {status} {filepath}")
        if not exists:
            all_ok = False
    
    # النتيجة النهائية
    print("\n" + "="*60)
    if all_ok:
        print("✅ جميع الملفات المطلوبة موجودة!")
        print("✅ المشروع جاهز للنشر على PythonAnywhere")
    else:
        print("❌ بعض الملفات المطلوبة مفقودة!")
        print("⚠️  يرجى التأكد من رفع جميع الملفات")
    print("="*60)
    
    return all_ok

if __name__ == "__main__":
    main()

