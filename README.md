# Smart Reply AI — MVP 1

مساعد تجريبي يقترح ردودًا على رسائل العملاء ويصنفها إلى:
- رد متكرر منخفض المخاطر (مؤهل للأتمتة بعد الربط)
- موضوع يحتاج مراجعة بشرية

## التشغيل محليًا

```bash
python -m venv .venv
```

Windows:
```powershell
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Linux / macOS:
```bash
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

ثم افتح رابط Gradio المحلي الذي يظهر في الطرفية.

## النطاق الحالي

هذه نسخة واجهة أولية فقط. لا تتصل بحسابات Facebook أو WhatsApp ولا ترسل رسائل حقيقية. التصنيف يعتمد على قواعد تجريبية، وليس نموذج ذكاء اصطناعي مدرّبًا.

## خارطة الطريق

1. تحسين تصنيف الرسائل والردود وإضافة نموذج لغوي من Hugging Face.
2. إضافة إعدادات النشاط التجاري والأسعار وسياسات التوصيل والاسترجاع.
3. بناء سجل للمحادثات وحالات الموافقة.
4. ربط Facebook Pages عبر Meta Graph API وWebhooks.
5. ربط WhatsApp Business Platform عبر Cloud API وWebhooks.
6. إضافة صلاحيات، حماية أسرار API، وتسجيل عمليات الإرسال.
7. نشر النسخة المناسبة على Hugging Face Spaces.

## قاعدة أمان أساسية

الأسعار غير المؤكدة، الشكاوى، الاسترجاع، الدفع، الطلبات الشخصية، وأي رسالة ملتبسة يجب أن تبقى للمراجعة البشرية. لا تخزن كلمات المرور أو بيانات الدفع.
