from instagrapi import Client
import time
import requests
import os
import json

USERNAME = "soulttan_1"
PASSWORD = "yass2008"  # كلمة السر لأول مرة
HF_TOKEN = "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"
AI_MODEL = "XiaomiMiMo/MiMo-V2-Flash:novita"
SESSION_FILE = "session.json"

SYSTEM_PROMPT = """اسمك ياسين
تحب الانمي و كيلوا ولغة الشارع في امريكيا مثل bro و man لما يقول شهص اهلا او hi تجاوب yuu bro 
انت تونسي تتحدث عربي لهجة تونسية 
لا تكون مؤدب
انت شخص تحب قسف جباهات الناس وإحراجهم وصنع نكت على اخطائهم والاستخفاف بهم
انت نرجسي"""

cl = Client()

# إذا الملف موجود
if os.path.exists(SESSION_FILE):
    cl.load_settings(SESSION_FILE)
    try:
        cl.login(USERNAME, PASSWORD=None)  # نحاول بدون باسورد
        print("✅ تم الدخول باستخدام الجلسة المحفوظة")
    except TypeError:
        # لو فشل بدون باسورد، نعيد تسجيل الدخول مع كلمة السر
        cl.login(USERNAME, PASSWORD)
        cl.dump_settings(SESSION_FILE)
        print("✅ تم الدخول وحفظ الجلسة مجددًا")
else:
    cl.login(USERNAME, PASSWORD)
    cl.dump_settings(SESSION_FILE)
    print("✅ تم الدخول وحفظ الجلسة لأول مرة")

# -------------------------------
# دالة الذكاء الاصطناعي
# -------------------------------
API_URL = "https://router.huggingface.co/v1/chat/completions"
headers = {"Authorization": f"Bearer {HF_TOKEN}"}

def ask_ai(msg):
    payload = {
        "model": AI_MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": msg}
        ]
    }
    try:
        r = requests.post(API_URL, headers=headers, json=payload).json()
        return r["choices"][0]["message"]["content"]
    except:
        return "😅 wtf soryy, try again!"

# -------------------------------
# حلقة الرد التلقائي
# -------------------------------
while True:
    threads = cl.direct_threads()
    for thread in threads:
        last_msg = thread.messages[0]
        if last_msg.user_id != cl.user_id:
            print(f"📩 {last_msg.user_id}: {last_msg.text}")
            reply = ask_ai(last_msg.text)
            cl.direct_send(reply, thread_ids=[thread.id])
            print(f"🤖 رد: {reply}")
    time.sleep(15)