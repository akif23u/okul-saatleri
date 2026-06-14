@echo off
chcp 65001 > nul
title İBMTAL Ders Çizelgesi Sunucusu
cls

echo =======================================================
echo          İBMTAL DERS ÇİZELGESİ VE ZİL SİSTEMİ
echo =======================================================
echo.
echo Sistem gereksinimleri kontrol ediliyor...
echo.

:: 1. Adım: python çalışıyor mu kontrol et
set PY_CMD=python
python -c "import sys; print('OK')" >nul 2>&1
if %errorlevel% equ 0 goto python_ok

:: 2. Adım: py çalışıyor mu kontrol et
set PY_CMD=py
py -c "import sys; print('OK')" >nul 2>&1
if %errorlevel% equ 0 goto python_ok

:: Hata: Python bulunamadı
echo [HATA] Bilgisayarınızda çalışan bir Python kurulumu bulunamadı!
echo.
echo Lütfen Python'ı indirip kurun:
echo 1. https://www.python.org/downloads/ adresine gidin.
echo 2. Kurulumu başlatırken en alttaki "Add Python.exe to PATH"
echo    (Python'ı PATH'e ekle) seçeneğini MUTLAKA işaretleyin.
echo 3. Kurulum bittikten sonra bu dosyayı kapatıp tekrar açın.
echo.
pause
exit /b

:python_ok
echo Python ortamı: Aktif (%PY_CMD%)
echo.

:: 3. Adım: Gerekli Python kütüphaneleri (Flask, pywebview, Pillow) yüklü mü kontrol et
echo Gerekli kütüphaneler kontrol ediliyor...
set NEED_INSTALL=0

%PY_CMD% -c "import flask" >nul 2>&1
if %errorlevel% neq 0 set NEED_INSTALL=1

%PY_CMD% -c "import webview" >nul 2>&1
if %errorlevel% neq 0 set NEED_INSTALL=1

%PY_CMD% -c "from PIL import Image" >nul 2>&1
if %errorlevel% neq 0 set NEED_INSTALL=1

if %NEED_INSTALL% equ 0 goto libs_ok

echo.
echo Gerekli kütüphaneler (Flask, pywebview, Pillow) eksik veya yüklenmemiş.
echo İlk kurulum gerçekleştiriliyor. Kütüphaneler internetten indiriliyor, lütfen bekleyin...
echo.
%PY_CMD% -m pip install --upgrade pip
%PY_CMD% -m pip install flask pywebview Pillow
if %errorlevel% equ 0 goto libs_ok

echo.
echo [HATA] Gerekli kütüphaneler yüklenemedi!
echo Lütfen internet bağlantınızı kontrol edip tekrar deneyin.
echo.
pause
exit /b

:libs_ok
echo Tüm kütüphaneler: Aktif (Hazır)
echo.
echo Sunucu ve Masaüstü Uygulaması başlatılıyor...
echo.

%PY_CMD% gui.py
if %errorlevel% neq 0 (
    echo.
    echo [HATA] Uygulama beklenmedik bir şekilde durdu (Hata Kodu: %errorlevel%).
    echo Lütfen yukarıdaki hata mesajlarını inceleyin.
    echo.
)

pause
