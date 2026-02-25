#!/usr/bin/env python3
"""
New Light Cargo - Telegram Order Summary Bot
"""

import logging
from datetime import datetime
from telegram import Update, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    ConversationHandler, ContextTypes, filters
)

BOT_TOKEN     = "8742298083:AAE5f67f4FTha-mjHLS5HN8XVBScQu4mhic"
ADMIN_CHAT_ID = 1608020949

(DATE, COUNTRY, WEIGHT, LINE, DELI, PHONE, ADDRESS, NAME, REMARK) = range(9)

logging.basicConfig(level=logging.INFO)

COUNTRY_KEYS = [["Japan 🇯🇵", "South Korea 🇰🇷"], ["UK 🇬🇧", "USA 🇺🇸"], ["Thailand 🇹🇭", "Other 🌍"]]
LINE_KEYS    = [["DHL", "FedEx"], ["EMS", "Air Cargo"], ["Sea Cargo"]]
DELI_KEYS    = [["လိုပါသည် ✅", "မလိုပါ ❌"]]

order_log = []


async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> int:
    await update.message.reply_text(
        "🚌 *New Light Cargo — Order Bot* 🚌\n\n"
        "မင်္ဂလာပါ! Order တင်ရန် အောက်ပါ မေးခွန်းများ ဖြေပါ။\n\n"
        "📅 *သွားယူရမည့်ရက်* ကို ဖြည့်ပါ\n(ဥပမာ: 25.2.26)",
        parse_mode="Markdown"
    )
    return DATE


async def get_date(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> int:
    ctx.user_data["date"] = update.message.text
    await update.message.reply_text(
        "🌍 *ပို့မည့်နိုင်ငံ* ရွေးပါ:",
        reply_markup=ReplyKeyboardMarkup(COUNTRY_KEYS, one_time_keyboard=True, resize_keyboard=True),
        parse_mode="Markdown"
    )
    return COUNTRY


async def get_country(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> int:
    ctx.user_data["country"] = update.message.text
    await update.message.reply_text(
        "⚖️ *ခန့်မှန်း Kg* ဖြည့်ပါ\n(ဥပမာ: 10kg)",
        reply_markup=ReplyKeyboardRemove(),
        parse_mode="Markdown"
    )
    return WEIGHT


async def get_weight(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> int:
    ctx.user_data["weight"] = update.message.text
    await update.message.reply_text(
        "🚚 *ပို့မည့် လိုင်း* ရွေးပါ:",
        reply_markup=ReplyKeyboardMarkup(LINE_KEYS, one_time_keyboard=True, resize_keyboard=True),
        parse_mode="Markdown"
    )
    return LINE


async def get_line(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> int:
    ctx.user_data["line"] = update.message.text
    await update.message.reply_text(
        "🏠 *Deli ခ* လိုပါသလား?",
        reply_markup=ReplyKeyboardMarkup(DELI_KEYS, one_time_keyboard=True, resize_keyboard=True),
        parse_mode="Markdown"
    )
    return DELI


async def get_deli(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> int:
    ctx.user_data["deli"] = update.message.text
    await update.message.reply_text(
        "📱 *ဖုန်းနံပါတ်* ဖြည့်ပါ:",
        reply_markup=ReplyKeyboardRemove(),
        parse_mode="Markdown"
    )
    return PHONE


async def get_phone(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> int:
    ctx.user_data["phone"] = update.message.text
    await update.message.reply_text(
        "🏡 *လိပ်စာ* ဖြည့်ပါ\n(အမည် + လမ်း + ရပ်ကွက် + မြို့နယ်):",
        parse_mode="Markdown"
    )
    return ADDRESS


async def get_address(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> int:
    ctx.user_data["address"] = update.message.text
    await update.message.reply_text(
        "👤 *ပို့သူ အမည်* ဖြည့်ပါ:",
        parse_mode="Markdown"
    )
    return NAME


async def get_name(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> int:
    ctx.user_data["name"] = update.message.text
    await update.message.reply_text(
        "📝 *Remark* ရှိပါသလား?\n(မရှိပါက 'မရှိ' ဟု ရိုက်ပါ)",
        parse_mode="Markdown"
    )
    return REMARK


async def get_remark(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> int:
    ctx.user_data["remark"] = update.message.text
    d = ctx.user_data
    now = datetime.now()

    order_log.append({**d, "submitted_date": now.strftime("%d/%m/%Y"),
                      "user": update.message.from_user.username or update.message.from_user.first_name})

    summary = (
        f"🚌 *Way ကောက်* 🚌\n"
        f"━━━━━━━━━━━━━━━━━━━\n"
        f"1. သွားယူရမည့်ရက် - {d['date']}\n"
        f"2. ပို့မည့်နိုင်ငံ - {d['country']}\n"
        f"3. ခန့်မှန်း Kg - {d['weight']}\n"
        f"4. ဘယ်လိုင်းနဲ့ပို့မယ် - {d['line']}\n"
        f"5. Deli ခ လိုမလို - {d['deli']}\n"
        f"6. ဖုန်းနံပါတ် - {d['phone']}\n"
        f"7. လိပ်စာ - {d['address']}\n"
        f"8. အမည် - {d['name']}\n"
        f"9. Remark - {d['remark']}\n"
        f"━━━━━━━━━━━━━━━━━━━\n"
        f"🕐 {now.strftime('%d/%m/%Y %H:%M')}"
    )

    await update.message.reply_text(
        f"✅ *Order တင်ပြီးပါပြီ!*\n\n{summary}\n\n"
        "New Light Cargo မှ မကြာမီ ဆက်သွယ်ပေးပါမည် 🙏",
        parse_mode="Markdown",
        reply_markup=ReplyKeyboardRemove()
    )

    await ctx.bot.send_message(
        chat_id=ADMIN_CHAT_ID,
        text=f"📦 *New Order!*\n\n{summary}",
        parse_mode="Markdown"
    )

    return ConversationHandler.END


async def cancel(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> int:
    await update.message.reply_text(
        "❌ Order မတင်တော့ပါ။\n/start နှိပ်ပြီး ပြန်စနိုင်ပါသည်။",
        reply_markup=ReplyKeyboardRemove()
    )
    return ConversationHandler.END


async def summary_cmd(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_CHAT_ID:
        await update.message.reply_text("⛔ Admin သာ အသုံးပြုနိုင်ပါသည်။")
        return
    today = datetime.now().strftime("%d/%m/%Y")
    todays = [o for o in order_log if o.get("submitted_date") == today]
    if not todays:
        await update.message.reply_text(f"📋 {today} တွင် Order မရှိသေးပါ။")
        return
    msg = f"📊 *Daily Summary — {today}*\nစုစုပေါင်း {len(todays)} orders\n\n"
    for i, o in enumerate(todays, 1):
        msg += f"{i}. {o['name']} | {o['country']} | {o['weight']} | {o['phone']}\n"
    await update.message.reply_text(msg, parse_mode="Markdown")


def main():
    app = Application.builder().token(BOT_TOKEN).build()
    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            DATE:    [MessageHandler(filters.TEXT & ~filters.COMMAND, get_date)],
            COUNTRY: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_country)],
            WEIGHT:  [MessageHandler(filters.TEXT & ~filters.COMMAND, get_weight)],
            LINE:    [MessageHandler(filters.TEXT & ~filters.COMMAND, get_line)],
            DELI:    [MessageHandler(filters.TEXT & ~filters.COMMAND, get_deli)],
            PHONE:   [MessageHandler(filters.TEXT & ~filters.COMMAND, get_phone)],
            ADDRESS: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_address)],
            NAME:    [MessageHandler(filters.TEXT & ~filters.COMMAND, get_name)],
            REMARK:  [MessageHandler(filters.TEXT & ~filters.COMMAND, get_remark)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )
    app.add_handler(conv)
    app.add_handler(CommandHandler("summary", summary_cmd))
    print("🚀 New Light Cargo Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
