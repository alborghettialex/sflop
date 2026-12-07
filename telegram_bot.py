
import logging
import requests

from config import (
    TELEGRAM_BOT_TOKEN,
    TELEGRAM_CHAT_ID,
    TELEGRAM_MAX_LENGTH
)

logger = logging.getLogger(__name__)


def send_telegram_message(message):

    url = (
        f"https://api.telegram.org/"
        f"bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    )

    if len(message) > TELEGRAM_MAX_LENGTH:
        raise ValueError(
            "Telegram message exceeds the configured length."
        )

    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "disable_web_page_preview": True
    }

    for attempt in range(3):

        try:

            response = requests.post(
                url,
                json=payload,
                timeout=30
            )

            logger.error(
                "Telegram HTTP status: %s",
                response.status_code
            )

            logger.error(
                "Telegram response: %s",
                response.text
            )

            response.raise_for_status()

            result = response.json()

            if not result.get("ok"):
                raise RuntimeError(
                    f"Telegram API error: {result}"
                )

            logger.info(
                "Telegram message successfully sent."
            )

            return

        except requests.RequestException:

            logger.exception(
                f"Telegram request failed. "
                f"Attempt {attempt + 1}/3."
            )

            if attempt < 2:
                import time
                time.sleep(2 ** (attempt + 1))

    raise RuntimeError(
        "Failed to send Telegram message."
    )
