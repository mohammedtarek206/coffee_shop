@echo off
chcp 65001 >nul
title القنصل - نظام إدارة الكوفي شوب
color 0A

echo.
echo   ╔══════════════════════════════════════════╗
echo   ║   نظام إدارة الكوفي شوب - القنصل       ║
echo   ╚══════════════════════════════════════════╝
echo.

REM التحقق من Python
python --version >nul 2>&1
if errorlevel 1 (
    color 0C
    echo   ❌ Python غير مثبت!
    echo   يرجى تثبيت Python أولاً
    echo.
    pause
    exit /b
)

REM تثبيت المكتبات
echo   📥 التحقق من المكتبات...
pip show flask >nul 2>&1
if errorlevel 1 (
    echo   📦 جاري تثبيت المكتبات...
    pip install -r requirements.txt --quiet
)

REM تهيئة قاعدة البيانات
if not exist "coffee_shop.db" (
    echo   📦 تهيئة قاعدة البيانات...
    python init_products.py
)

echo.
echo   ╔══════════════════════════════════════════╗
echo   ║   ✅ كل شيء جاهز!                       ║
echo   ╚══════════════════════════════════════════╝
echo.
echo   🚀 جاري تشغيل السيرفر...
echo.
timeout /t 2 /nobreak >nul

start http://localhost:5000
python app.py

