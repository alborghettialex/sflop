# SFLOP 🐰

**Your personalized AI-powered daily news briefing. Completely free to use.**

SFLOP collects news from your favorite RSS feeds, uses Google Gemini AI to analyze and summarize articles, and delivers a personalized daily briefing directly to your Telegram chat.

**No subscription. No server. No local installation.** SFLOP runs automatically through GitHub Actions.

## ✨ Features

- **Free & Open Source** — Fork it, customize it and run your own instance.
- **Custom RSS Feeds** — Choose the news sources and topics you care about.
- **Custom AI Prompts** — Edit `gemini.py` to personalize Gemini's instructions, tone, priorities and summaries.
- **AI-Powered Summarization** — Turn multiple articles into concise, structured briefings.
- **Telegram Delivery** — Receive your daily briefing directly in Telegram.
- **Automated Scheduling** — Uses [cron-job.org](https://cron-job.org/) to trigger GitHub Actions automatically on your preferred schedule. No server or manual execution required.
- **Serverless** — No infrastructure to maintain.

## 🚀 Get Started

Set up your own personalized news briefing in a few minutes.

### 1. Fork the repository

Click **Fork** at the top of this page to create your own SFLOP instance.

### 2. Configure your news sources

Open the RSS configuration and add or replace the feeds you want to follow.

Choose any topics you are interested in: technology, finance, politics, science, business, sports or anything else.

### 3. Customize your AI prompt

Open `gemini.py` and edit the Gemini prompt to define how your briefing should work.

Customize:
- Topics to prioritize.
- Editorial tone and writing style.
- Summary length and level of detail.
- How news should be grouped and presented.

**Your feeds determine what news is collected. Your prompt determines how Gemini analyzes and presents it.**

### 2. Configure GitHub Secrets

SFLOP uses GitHub Actions Secrets to securely store your API credentials, Telegram configuration and RSS feeds.

In your forked repository, navigate to:

**Settings → Secrets and variables → Actions → New repository secret**

Create the following four repository secrets:

| Secret name | Description |
|---|---|
| `GEMINI_API_KEY` | Your Google Gemini API key, used to analyze and summarize news articles. Get one from [Google AI Studio](https://aistudio.google.com/apikey). |
| `GEMINI_MODEL` | The Gemini model identifier you want to use for news analysis and summarization. |
| `TELEGRAM_BOT_TOKEN` | Your Telegram bot authentication token. Create a bot and obtain its token through [@BotFather](https://t.me/BotFather). |
| `TELEGRAM_CHAT_ID` | The ID of the Telegram chat where you want to receive your daily briefing. |
| `RSS_FEEDS` | A list of RSS feed URLs you want SFLOP to monitor, separated by semicolons (`;`). |

**Example `RSS_FEEDS` value:**

```text
https://feeds.bbci.co.uk/news/rss.xml;https://techcrunch.com/feed/;https://www.theverge.com/rss/index.xml
```

You can add as many RSS sources as you like. Choose the websites and topics that match your interests.

**How to get your Telegram Chat ID:**

1. Open Telegram and start a conversation with your newly created bot.
2. Send it a message.
3. Retrieve the updates using the Telegram Bot API `getUpdates` method.
4. Find the `chat.id` value in the response. This is your `TELEGRAM_CHAT_ID`.

Make sure all four secrets are configured correctly before running the workflow.

**Important:** GitHub Secrets are encrypted and made available to your GitHub Actions workflows at runtime. Never publish your API keys or bot token in your source code or commit them to the repository.

### 5. Enable GitHub Actions

Go to the **Actions** tab and enable workflows.

**That's it!** Your personalized news briefing will automatically arrive on Telegram.

### 6. Schedule Automatic Briefings with cron-job.org

SFLOP uses [cron-job.org](https://cron-job.org/) to automatically trigger its GitHub Actions workflow at your preferred times.

#### Setup

1. Create a free account at [cron-job.org](https://console.cron-job.org/signup).
2. Generate a GitHub Personal Access Token (Fine-grained) with **Actions: Read and write** permission for your forked repository.
3. In cron-job.org, click **Create Cronjob**.
4. Configure the following:

**URL:**
```text
https://api.github.com/repos/YOUR_USERNAME/sflop/actions/workflows/YOUR_WORKFLOW.yml/dispatches
```

Replace `YOUR_USERNAME` with your GitHub username and `YOUR_WORKFLOW.yml` with the actual workflow filename inside `.github/workflows/`.

**Request method:** `POST`

**Headers:**

| Key | Value |
|---|---|
| `Accept` | `application/vnd.github+json` |
| `Authorization` | `Bearer YOUR_GITHUB_TOKEN` |
| `Content-Type` | `application/json` |
| `X-GitHub-Api-Version` | `2022-11-28` |

**Request body:**
```json
{
  "ref": "your-main-branch"
}
```

5. Choose your preferred execution schedule and timezone.
6. Save the Cron Job and use **Test Run** to verify the configuration.

That's it! cron-job.org will trigger your GitHub Actions workflow automatically, and SFLOP will deliver your personalized news briefing to Telegram.

**Tip:** Keep your GitHub token private. Give it access only to the repository and permissions required to trigger the workflow.

## 🛠️ Tech Stack

- **Python 3.12+** — Core application
- **Google Gemini API** — AI-powered news analysis
- **RSS** — News aggregation
- **Telegram Bot API** — Briefing delivery
- **GitHub Actions** — Workflow automation
- **cron-job.org** — Scheduled execution
- **uv** — Dependency management

## 💸 Is it really free?

Yes! SFLOP is free and open source.

You can fork the repository, customize your feeds and prompts, and run your own instance without paying for SFLOP itself.

The underlying services have their own usage limits and pricing policies:
- **GitHub Actions** — Free usage quotas apply, depending on your GitHub plan.
- **Google Gemini API** — Free-tier availability and usage limits depend on Google's current policies.
- **RSS** — No API subscription is generally required for publicly available feeds.
- **Telegram Bot API** — Free to use for standard bot messaging.

No SFLOP subscription or paid hosting is required.

## 🔐 Security

- Store credentials exclusively in GitHub Actions Secrets.
- Never commit API keys or bot tokens.
- Treat external RSS content as untrusted input.
- Always verify AI-generated summaries against original sources.

## ⚖️ Intended Use & Legal Disclaimer

SFLOP is an open-source project developed primarily for personal, non-commercial use.

It is designed to help individuals collect, organize and summarize news from publicly available RSS feeds for their own private reading and informational purposes.

**Please note:**

- SFLOP does not host, publish or redistribute original news articles.
- AI-generated summaries are intended for personal informational use and should not replace consultation of the original articles.
- All news sources remain the property of their respective publishers and copyright holders.
- Users are responsible for ensuring that their use of RSS feeds and generated content complies with applicable copyright laws, publishers' terms of service and other relevant regulations.
- Always retain source attribution and links to the original publications.
- SFLOP does not grant any license or authorization to reproduce, distribute or commercially exploit third-party copyrighted content.

SFLOP is provided as open-source software under the MIT License.
