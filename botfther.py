from telethon import TelegramClient, events
from telethon.tl.functions.channels import GetParticipantRequest
from telethon.errors import UserNotParticipantError

# --- إعدادات البوت الحقيقية الخاصة بك ---
API_ID = 34717408
API_HASH = 'a552d455e8dc155a86b6379690ccafc7'
BOT_TOKEN = '8747836242:AAFNz-wd5IcagFiLEx2FtMXn_QguoH0HmmU'

# يوزر القروب للفحص
GROUP_USERNAME = 'ygfoote' 

# تشغيل البوت
bot = TelegramClient('force_join_bot', API_ID, API_HASH).start(bot_token=BOT_TOKEN)

# دالة فحص عضوية المستخدم في القروب
async def check_user_in_group(user_id):
    try:
        await bot(GetParticipantRequest(channel=GROUP_USERNAME, participant=user_id))
        return True  # العضو داخل القروب
    except UserNotParticipantError:
        return False  # العضو ليس في القروب
    except Exception as e:
        print(f"حدث خطأ أثناء الفحص: {e}")
        return False

# --- استقبال أمر /start ---
@bot.on(events.NewMessage(pattern='/start'))
async def start_handler(event):
    user_id = event.sender_id
    
    if event.is_private:
        # فحص هل المستخدم دخل القروب أم لا
        is_member = await check_user_in_group(user_id)
        
        if not is_member:
            # ⬇️ الرسالة التي طلبتها تماماً عند عدم الاشتراك
            text_not_member = (
                "عذراً يجب ان تدخل الى المجموعة اولا:\n"
                "https://t.me/ygfoote"
            )
            await event.respond(text_not_member, link_preview=False)
        else:
            # ⬇️ تم إلغاء كل الكلام القديم واستبداله برسالة تفعيل مختصرة جداً
            await event.respond("تم التفعيل بنجاح ✅")

# --- الأوامر الأخرى (تم تنظيف نصوصها أيضاً لتكون مختصرة) ---

@bot.on(events.NewMessage(pattern='/help'))
async def help_handler(event):
    if event.is_private:
        if await check_user_in_group(event.sender_id):
            await event.respond("🛠️ أرسل البيانات ليتم معالجتها.")
        else:
            await event.respond("عذراً يجب ان تدخل الى المجموعة اولا:\nhttps://t.me/ygfoote", link_preview=False)

@bot.on(events.NewMessage(pattern='/about'))
async def about_handler(event):
    if event.is_private and await check_user_in_group(event.sender_id):
        await event.respond("ℹ️ بوت التحقق من الاشتراك الإجباري.")

# بدء تشغيل الملف
print("🤖 البوت شغال الآن وبانتظار المستخدمين...")
bot.run_until_disconnected()