import re
import gradio as gr

APP_TITLE = "Smart Reply AI"

def detect_intent(message: str):
    text = (message or "").strip().lower()

    # High-risk or human-sensitive topics always require review.
    manual_patterns = {
        "شكوى أو غضب": ["شكوى", "سيئ", "سيئة", "زعلان", "غاضب", "تأخير", "ما وصل", "لم يصل", "نصب", "احتيال"],
        "استرجاع أو إلغاء": ["استرجاع", "استرداد", "ارجاع", "إرجاع", "إلغاء", "الغاء", "تعويض"],
        "دفع أو مشكلة مالية": ["دفعت", "الدفع", "تحويل", "حوالة", "خصم", "فلوس", "مبلغ", "فاتورة"],
        "طلب يحتاج تحققًا": ["طلبي", "رقم الطلب", "بياناتي", "عنواني", "رقمي", "حسابي"],
        "استفسار غير واضح": []
    }
    for intent, words in manual_patterns.items():
        if words and any(word in text for word in words):
            return intent, "مراجعة بشرية", "تحتاج هذه الرسالة إلى مراجعة صاحب الحساب قبل الرد."

    if any(word in text for word in ["السعر", "بكم", "كم سعر", "التكلفة"]):
        return "السعر", "رد تلقائي مقترح", "سؤال متكرر منخفض المخاطر؛ تأكد من صحة السعر في معلومات النشاط."
    if any(word in text for word in ["توصيل", "شحن", "تشحن", "إب", "صنعاء", "عدن"]):
        return "التوصيل", "رد تلقائي مقترح", "سؤال متكرر منخفض المخاطر؛ تأكد من مناطق التوصيل المسجلة."
    if any(word in text for word in ["دوام", "مفتوح", "متى تفتح", "ساعات العمل", "موقعكم", "العنوان"]):
        return "معلومات النشاط", "رد تلقائي مقترح", "يمكن الرد تلقائيًا إذا كانت معلومات النشاط مكتملة."
    return "استفسار غير واضح", "مراجعة بشرية", "لم أتمكن من تحديد سؤال متكرر بأمان؛ الأفضل مراجعة الرد."

def make_reply(message, platform, style, business_info):
    message = (message or "").strip()
    if not message:
        return "", "—", "—", "اكتب رسالة العميل أولًا."

    intent, handling, reason = detect_intent(message)
    info = (business_info or "").strip()

    if intent == "السعر":
        reply = "أهلًا بك 🌷 يسعدنا اهتمامك. " + (f"هذه معلومات الأسعار المسجلة لدينا: {info}" if info else "فضلاً حدّد المنتج المطلوب لنرسل لك السعر الصحيح.")
    elif intent == "التوصيل":
        reply = "أهلًا وسهلًا بك 🌷 " + (f"معلومات التوصيل: {info}" if info else "يرجى تحديد المنطقة والمنتج للتأكد من توفر التوصيل والتكلفة.")
    elif intent == "معلومات النشاط":
        reply = "مرحبًا بك 🌷 " + (f"معلومات النشاط: {info}" if info else "يرجى مراجعة معلومات النشاط وإضافتها في إعدادات المشروع قبل إرسال إجابة دقيقة.")
    elif intent == "شكوى أو غضب":
        reply = "نعتذر لك عن التجربة غير المرضية، ونقدّر تنبيهك لنا. سنراجع المشكلة ونتواصل معك لمعالجتها في أسرع وقت. نرجو تزويدنا بتفاصيل الطلب عبر الخاص."
    elif intent == "استرجاع أو إلغاء":
        reply = "نقدّر تواصلك. طلبات الإلغاء أو الاسترجاع تحتاج مراجعة شروط الطلب والتحقق من تفاصيله، وسيتابع معك أحد ممثلي الخدمة."
    elif intent == "دفع أو مشكلة مالية":
        reply = "شكرًا لتواصلك. حفاظًا على خصوصيتك، لن نطلب بياناتك المالية هنا. سنحوّل الموضوع للمراجعة، ويرجى عدم مشاركة أرقام البطاقات أو كلمات المرور."
    elif intent == "طلب يحتاج تحققًا":
        reply = "يسعدنا مساعدتك. حفاظًا على خصوصيتك، يرجى عدم نشر بياناتك الشخصية في التعليقات. أرسل تفاصيلك عبر قناة التواصل الخاصة والآمنة."
    else:
        reply = "أهلًا بك، شكرًا لتواصلك معنا. حتى نساعدك بشكل صحيح، هل يمكنك توضيح طلبك أو سؤالك بمزيد من التفاصيل؟"

    if style == "العربية الفصحى":
        reply = reply.replace("أهلًا وسهلًا بك 🌷", "مرحبًا بك،").replace("أهلًا بك 🌷", "مرحبًا بك،")
        reply = reply.replace("يسعدنا اهتمامك", "نشكرك على اهتمامك").replace("يرجى", "نرجو")
    elif style == "مختصر وودّي":
        reply = reply.replace("نقدّر تواصلك.", "شكرًا لتواصلك.").replace("في أسرع وقت", "قريبًا")

    status = "يتطلب موافقتك" if handling == "مراجعة بشرية" else "مؤهل للرد التلقائي بعد ربط القناة"
    return reply, intent, handling, f"{status}. {reason}"

def approve_reply(draft):
    if not (draft or "").strip():
        return "لا يوجد رد للموافقة عليه."
    return "تمت الموافقة على النص في النسخة التجريبية. لم يُرسل إلى Facebook أو WhatsApp."

def reject_reply(draft):
    if not (draft or "").strip():
        return "لا يوجد رد لرفضه."
    return "تم رفض الرد المقترح. لم يتم إرسال أي شيء."

with gr.Blocks(title=APP_TITLE, theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        # 🤖 Smart Reply AI
        **مساعد ذكي يقترح ردودًا على رسائل وتعليقات العملاء، ويترك قرار الإرسال لصاحب الحساب.**

        > النسخة الأولى تجريبية: لا تتصل بحسابات Facebook أو WhatsApp ولا ترسل رسائل حقيقية.
        """
    )
    with gr.Row():
        platform = gr.Dropdown(
            ["Facebook", "WhatsApp"], value="Facebook",
            label="مصدر الرسالة"
        )
        style = gr.Dropdown(
            ["حسب لغة العميل (تجريبي)", "اللهجة اليمنية", "العربية الفصحى", "مختصر وودّي"],
            value="حسب لغة العميل (تجريبي)", label="أسلوب الرد"
        )
    message = gr.Textbox(
        label="رسالة أو تعليق العميل",
        placeholder="مثال: السلام عليكم، هل يوجد توصيل إلى إب؟",
        lines=4
    )
    business_info = gr.Textbox(
        label="معلومات النشاط التجاري (اختياري)",
        placeholder="مثال: التوصيل إلى إب وصنعاء متاح، ورسوم التوصيل تُحدد حسب المنطقة.",
        lines=2
    )
    generate = gr.Button("✨ إنشاء رد مقترح", variant="primary")
    with gr.Group():
        draft = gr.Textbox(label="الرد المقترح — يمكنك تعديله", lines=4)
        with gr.Row():
            intent = gr.Textbox(label="نوع الرسالة", interactive=False)
            handling = gr.Textbox(label="سياسة التعامل", interactive=False)
        note = gr.Textbox(label="سبب القرار", interactive=False)
        with gr.Row():
            approve = gr.Button("موافقة", variant="primary")
            reject = gr.Button("رفض", variant="stop")
        decision = gr.Textbox(label="حالة الموافقة", interactive=False)

    generate.click(
        make_reply,
        inputs=[message, platform, style, business_info],
        outputs=[draft, intent, handling, note]
    )
    approve.click(approve_reply, inputs=[draft], outputs=[decision])
    reject.click(reject_reply, inputs=[draft], outputs=[decision])

    gr.Markdown(
        """
        ### حدود النسخة الأولى
        - تصنيف أولي قائم على قواعد بسيطة، وليس نموذجًا لغويًا مدرّبًا.
        - لا تُرسل الردود تلقائيًا؛ أزرار الموافقة والرفض تسجل قرارًا تجريبيًا داخل الواجهة فقط.
        - قبل الربط الحقيقي، سنضيف نموذج Hugging Face، وإعدادات النشاط، ثم واجهات Meta الرسمية وطبقة موافقات آمنة.
        """
    )

if __name__ == "__main__":
    demo.launch()
