# دليل التثبيت

## المتطلبات

- Windows.
- Autodesk AutoCAD مفتوح مع رسم نشط.
- Python 3.10 أو أحدث.
- Codex CLI أو عميل MCP يدعم خوادم `stdio`.

## التثبيت

افتح PowerShell داخل مجلد المشروع ونفّذ:

```powershell
python -m pip install -r requirements.txt
codex mcp add alaamri-autocad -- python "C:\path\to\Alaamri-AutoCAD-MCP\server.py"
```

استبدل المسار بالمسار الفعلي للمجلد.

## التشغيل والاختبار

1. افتح AutoCAD وملف DWG.
2. افتح جلسة Codex جديدة.
3. نفّذ أداة `alaamri_autocad_status`.
4. يجب أن تظهر حالة الاتصال واسم الرسم النشط.

## حل المشكلات

- إذا ظهر خطأ عدم الاتصال، شغّل AutoCAD بصلاحيات المستخدم نفسه الذي يشغّل Python.
- تأكد من فتح رسم DWG قبل استدعاء الأدوات.
- إذا لم يتعرف Python على `win32com`، أعد تنفيذ أمر تثبيت المتطلبات.

## التشغيل السحابي / عن بُعد

التشغيل السحابي يوفّر واجهة HTTP، لكن AutoCAD يجب أن يبقى مفتوحًا على جهاز
Windows الذي يشغّل هذا الخادم.

```powershell
$env:MCP_TRANSPORT = "streamable-http"
$env:MCP_HOST = "0.0.0.0"
$env:MCP_PORT = "8000"
python server.py
```

استخدم عنوان HTTPS آمنًا مثل `https://your-domain.example/mcp`، ولا تعرض
المنفذ مباشرة على الإنترنت. يجب استخدام reverse proxy مع HTTPS ومصادقة.
