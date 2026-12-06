
import sys
import logging

from apscheduler.schedulers.blocking import BlockingScheduler

from config import (
    GEMINI_API_KEY,
    TELEGRAM_BOT_TOKEN,
    TELEGRAM_CHAT_ID,
    TZ
)

from news import fetch_news
from gemini import generate_briefing
from telegram_bot import send_telegram_message


# ==================================================
# LOGGING
# ==================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

logger = logging.getLogger("SFLOP")


# ==================================================
# DAILY BRIEFING
# ==================================================

def publish_daily_briefing():

    logger.info("Starting SFLOP daily briefing...")

    try:

        # Step 1: Collect news
        news_items = fetch_news()

        logger.info(
            f"Collected {len(news_items)} news items."
        )

        # Step 2: Generate briefing
        briefing_html = generate_briefing(news_items)

        logger.info("Briefing successfully generated.")

        # Step 3: Publish to Telegram
        send_telegram_message(briefing_html)

        logger.info("SFLOP briefing successfully published!")

    except Exception:

        logger.exception(
            "Failed to publish SFLOP daily briefing."
        )


# ==================================================
# CONFIGURATION VALIDATION
# ==================================================

def validate_configuration():

    required_variables = {
        "GEMINI_API_KEY": GEMINI_API_KEY,
        "TELEGRAM_BOT_TOKEN": TELEGRAM_BOT_TOKEN,
        "TELEGRAM_CHAT_ID": TELEGRAM_CHAT_ID
    }

    missing = [
        name
        for name, value in required_variables.items()
        if not value
    ]

    if missing:

        raise ValueError(
            f"Missing environment variables: {', '.join(missing)}"
        )


# ==================================================
# APPLICATION ENTRY POINT
# ==================================================

def main():

    validate_configuration()

    # Run immediately for testing
    if "--now" in sys.argv:

        logger.info("Running SFLOP in test mode.")

        publish_daily_briefing()

        return

    # Start daily scheduler
    scheduler = BlockingScheduler(
        timezone=TZ
    )

    scheduler.add_job(
        publish_daily_briefing,
        trigger="cron",
        hour=18,
        minute=0,
        id="daily_briefing",
        max_instances=1,
        coalesce=True,
        misfire_grace_time=3600
    )

    logger.info(
        "SFLOP is running. Daily briefing scheduled at 18:00."
    )

    try:
        scheduler.start()

    except (KeyboardInterrupt, SystemExit):

        logger.info("SFLOP scheduler stopped.")


if __name__ == "__main__":
    main()
