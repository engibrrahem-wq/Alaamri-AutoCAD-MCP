# Alaamri AutoCAD MCP

خادم MCP محلي باسم العامري للتعامل مع AutoCAD عبر COM.

راجع [دليل التثبيت](INSTALLATION.md) و[قائمة الخصائص](FEATURES.md).

## التثبيت

```powershell
python -m pip install -r requirements.txt
codex mcp add alaamri-autocad -- python "C:\path\to\Alaamri-AutoCAD-MCP\server.py"
```

يجب تشغيل AutoCAD وفتح رسم قبل اختبار الاتصال.

## الأدوات

- `alaamri_autocad_status`
- `alaamri_autocad_layers`
- `alaamri_autocad_draw_line`
- `alaamri_autocad_export_entities`
