from speech import voice_to_text
from parser import parse_datetime
from db import cursor, conn
from datetime import timedelta

def voice_handler(update, context):
    file = context.bot.get_file(update.message.voice.file_id)
    file.download("voice.ogg")

    text = voice_to_text("voice.ogg")
    meeting_time = parse_datetime(text)

    if not meeting_time:
        update.message.reply_text(
            "❌ Tushunmadim.\n"
            "Masalan:\n"
            "Ertaga soat 3 da uchrashuv\n"
            "29 dekabr soat 15 da uchrashuv"
        )
        return

    remind_time = meeting_time - timedelta(hours=1)

    cursor.execute("""
        INSERT INTO reminders (user_id, text, meeting_time, remind_time)
        VALUES (?, ?, ?, ?)
    """, (
        update.effective_user.id,
        text,
        meeting_time.isoformat(),
        remind_time.isoformat()
    ))
    conn.commit()

    update.message.reply_text("✅ Eslatma saqlandi")

def list_cmd(update, context):
    rows = cursor.execute(
        "SELECT id, text, meeting_time FROM reminders WHERE user_id = ?",
        (update.effective_user.id,)
    ).fetchall()

    if not rows:
        update.message.reply_text("📭 Eslatmalar yo‘q")
        return

    msg = "📌 Eslatmalar:\n\n"
    for r in rows:
        msg += f"{r[0]}. {r[2]} — {r[1]}\n"

    update.message.reply_text(msg)

def delete_cmd(update, context):
    if not context.args:
        update.message.reply_text("❗ /delete ID")
        return

    rid = context.args[0]
    cursor.execute("DELETE FROM reminders WHERE id = ?", (rid,))
    conn.commit()

    update.message.reply_text("🗑 O‘chirildi")
