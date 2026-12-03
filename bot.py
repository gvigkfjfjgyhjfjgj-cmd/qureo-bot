import os
import json
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes

# البوت هيقرا التوكن من إعدادات Render
TOKEN = os.environ.get("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("ابدأ حل حسابك 📚", callback_data='solve')],
        [InlineKeyboardButton("إحصائياتي 📊", callback_data='stats')],
        [InlineKeyboardButton("الدعوات 🎁", callback_data='invite'), InlineKeyboardButton("الاشتراك 💎", callback_data='subscribe')],
        [InlineKeyboardButton("المساعدة 💆‍♀️", callback_data='help')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    text = "📊 **إحصائياتك — المنصة والبوت**\n\n🔗 حسابات مربوطة: 0\n💎 مرات الحل: 0\n📚 فصول متحلولة: 0\n\nاختر من القائمة بالأسفل:"
    await update.message.reply_text(text, reply_markup=reply_markup, parse_mode='Markdown')

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == 'solve':
        await query.edit_message_text("أرسل لي رقم الطالب وكود الدخول الآن (مثال: 1983225 25KmcYIG)")
    elif query.data == 'stats':
        await query.edit_message_text("📊 إحصائياتك:\nلا توجد بيانات حتى الآن.")
    elif query.data == 'invite':
        await query.edit_message_text("🎁 رابط الدعوة الخاص بك:\nhttps://t.me/YourBot?start=ref123")
    elif query.data == 'subscribe':
        await query.edit_message_text("💎 للاشتراك في البوت، تواصل مع المطور.")
    elif query.data == 'help':
        await query.edit_message_text("💆‍♀️ للمساعدة، تواصل مع الدعم.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    if len(text.split()) == 2:
        await update.message.reply_text("✅ تم استلام البيانات بنجاح!\n⏳ جاري معالجة الحساب...")
    else:
        await update.message.reply_text("❌ أرسل البيانات بالشكل الصحيح:\nرقم الطالب\nكود الدخول")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("البوت يعمل الآن...")
    app.run_polling()

if __name__ == "__main__":
    main()
