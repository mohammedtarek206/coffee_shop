@echo off
chcp 65001 >nul
cls
echo ========================================
echo   نظام إدارة الكوفي شوب - القنصل
echo ========================================
echo.

REM التحقق من وجود Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python غير مثبت!
    echo يرجى تثبيت Python من https://www.python.org/downloads/
    pause
    exit /b
)

echo ✅ Python موجود
echo.

REM التحقق من تثبيت المكتبات
echo 📥 التحقق من المكتبات...
pip show flask >nul 2>&1
if errorlevel 1 (
    echo 📦 تثبيت المكتبات المطلوبة...
    pip install -r requirements.txt
    echo.
) else (
    echo ✅ المكتبات مثبتة
    echo.
)

REM التحقق من وجود قاعدة البيانات والمنتجات
if not exist "coffee_shop.db" (
    echo 📦 إنشاء قاعدة البيانات وإضافة المنتجات...
    python init_products.py
    echo.
) else (
    python -c "import sqlite3; conn = sqlite3.connect('coffee_shop.db'); cursor = conn.cursor(); cursor.execute('SELECT COUNT(*) FROM products'); count = cursor.fetchone()[0]; conn.close(); print(f'✅ قاعدة البيانات موجودة ({count} منتج)')" 2>nul
    if errorlevel 1 (
        echo 📦 تهيئة قاعدة البيانات...
        python init_products.py
    )
    echo.
)

echo ========================================
echo 🚀 تشغيل السيرفر...
echo ========================================
echo.
echo 📱 للعملاء: http://localhost:5000
echo 🔐 للأدمن: http://localhost:5000/admin/login
echo    (admin / admin123)
echo.
echo اضغط Ctrl+C لإيقاف السيرفر
echo ========================================
echo.

python app.py

pause

