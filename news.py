
import logging
import feedparser

from datetime import datetime, timezone

from config import RSS_FEEDS, TZ

logger = logging.getLogger(__name__)


def fetch_news():

    news_items = []
    seen_links = set()

    today = datetime.now(TZ).date()

    for feed_url in RSS_FEEDS:

        try:
            logger.info(f"Fetching RSS feed: {feed_url}")

            feed = feedparser.parse(
                feed_url,
                request_headers={
                    "User-Agent": "SFLOP/1.0"
                }
            )

            if feed.bozo and not feed.entries:
                logger.warning(f"Invalid RSS feed: {feed_url}")
                continue

            source = feed.feed.get("title", feed_url)

            for entry in feed.entries:

                link = entry.get("link", "")
                title = entry.get("title", "")

                if not link or not title:
                    continue

                if link in seen_links:
                    continue

                published = (
                    entry.get("published_parsed")
                    or entry.get("updated_parsed")
                )

                # Skip entries without a publication date
                if not published:
                    continue

                published_at = datetime(
                    *published[:6],
                    tzinfo=timezone.utc
                ).astimezone(TZ)

                # Only collect today's news
                if published_at.date() != today:
                    continue

                seen_links.add(link)

                news_items.append({
                    "source": source,
                    "title": title,
                    "description": entry.get("summary", ""),
                    "link": link,
                    "published_at": published_at.isoformat()
                })

        except Exception:
            logger.exception(
                f"Failed to process RSS feed: {feed_url}"
            )

    # Sort newest first
    news_items.sort(
        key=lambda item: item["published_at"],
        reverse=True
    )

    logger.info(f"Collected {len(news_items)} news items.")

    return news_items[:60]
