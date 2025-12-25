from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
from db import cursor

scheduler = BackgroundScheduler()
scheduler.start()

def send_reminder(bot, user_id, text):
    bot.send_message(user_id, f"⏰ Bugun uchrashuvingiz bor:\n{text}")

def load_jobs(bot):
    rows = cursor.execute(
        "SELECT id, user_id, text, remind_time FROM reminders"
    ).fetchall()

    for r in rows:
        scheduler.add_job(
            send_reminder,
            "date",
            run_date=datetime.fromisoformat(r[3]),
            args=[bot, r[1], r[2]],
            id=str(r[0])
        )
