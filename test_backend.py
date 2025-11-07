"""
ملف اختبار سريع للباك إند
"""
import sqlite3
import sys

def test_database():
    """اختبار قاعدة البيانات"""
    try:
        conn = sqlite3.connect('coffee_shop.db')
        cursor = conn.cursor()
        
        # اختبار الجداول
        tables = ['products', 'orders', 'order_items', 'admin']
        for table in tables:
            cursor.execute(f'SELECT COUNT(*) FROM {table}')
            count = cursor.fetchone()[0]
            print(f"✅ جدول {table}: {count} سجل")
        
        # اختبار المنتجات
        cursor.execute('SELECT COUNT(*) FROM products WHERE available = 1')
        available_products = cursor.fetchone()[0]
        print(f"✅ المنتجات المتاحة: {available_products}")
        
        # اختبار الأدمن
        cursor.execute('SELECT username FROM admin LIMIT 1')
        admin = cursor.fetchone()
        if admin:
            print(f"✅ حساب الأدمن موجود: {admin[0]}")
        
        conn.close()
        print("\n✅ قاعدة البيانات جاهزة تماماً!")
        return True
        
    except Exception as e:
        print(f"❌ خطأ في قاعدة البيانات: {e}")
        return False

def test_imports():
    """اختبار استيراد المكتبات"""
    try:
        import flask
        print(f"✅ Flask مثبت: {flask.__version__}")
        return True
    except ImportError:
        print("❌ Flask غير مثبت!")
        print("   قم بتشغيل: pip install -r requirements.txt")
        return False

if __name__ == '__main__':
    print("=" * 50)
    print("اختبار الباك إند")
    print("=" * 50)
    print()
    
    # اختبار الاستيراد
    if not test_imports():
        sys.exit(1)
    
    print()
    
    # اختبار قاعدة البيانات
    if not test_database():
        sys.exit(1)
    
    print()
    print("=" * 50)
    print("✅ كل شيء جاهز! يمكنك تشغيل السيرفر الآن")
    print("=" * 50)

