# النسخة المستقلة المحلية

هذه الأداة تعمل على جهاز المستخدم فقط:

- لا تحتاج إلى خادم سحابي.
- لا ترفع ملفات DWG أو بيانات الرسم إلى الإنترنت.
- تتصل بـ AutoCAD المحلي عبر Windows COM.
- يجب تشغيل AutoCAD وفتح رسم قبل استخدام الأدوات.

## التثبيت

افتح PowerShell داخل مجلد الأداة وشغّل:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
./install.ps1
```

بعدها افتح AutoCAD وابدأ جلسة Codex جديدة.
