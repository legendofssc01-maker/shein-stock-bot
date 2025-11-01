# SHEIN Stock Monitor Telegram Bot

A Telegram bot that monitors SHEIN India's men's and women's clothing stock and sends real-time notifications about stock changes.

## Features

- 📊 Real-time stock monitoring for men's and women's clothing
- 🔄 Automatic scans every 1 minute
- 🚨 Instant notifications on stock changes
- 👕 Men's clothing inventory tracking
- 👗 Women's clothing inventory tracking
- 📱 Beautiful formatted messages with animations

## Bot Commands

- `/start` - Welcome message and initial stock scan
- `/status` - Manual stock check
- `/test` - Test API connection
- `/help` - Display help guide

## Dependencies

All required packages are listed in `requirements.txt`:

```
python-telegram-bot==13.15
requests>=2.32.3
pytz>=2024.1
```

## Installation & Local Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up your bot token as an environment variable:
```bash
export BOT_TOKEN="your_telegram_bot_token_here"
```

3. Run the bot:
```bash
python main.py
```

## Deployment to Railway.app

### Prerequisites
- A Railway.app account (sign up at https://railway.app)
- Your Telegram bot token from [@BotFather](https://t.me/BotFather)

### Step-by-Step Deployment Guide

#### 1. Prepare Your Repository
Your project already includes the necessary files:
- `requirements.txt` - Python dependencies
- `Procfile` - Tells Railway how to run your bot
- `runtime.txt` - Specifies Python version

#### 2. Push Code to GitHub
```bash
# Initialize git if not already done
git init
git add .
git commit -m "Initial commit - SHEIN Stock Monitor Bot"

# Create a new repository on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

#### 3. Deploy on Railway

1. **Go to Railway.app**
   - Visit https://railway.app
   - Click "Start a New Project"

2. **Deploy from GitHub**
   - Click "Deploy from GitHub repo"
   - Select your repository
   - Railway will automatically detect it's a Python project

3. **Configure Environment Variables**
   - In your Railway project dashboard, go to "Variables"
   - Add a new variable:
     - Key: `BOT_TOKEN`
     - Value: Your Telegram bot token (get it from @BotFather)

4. **Deploy**
   - Railway will automatically deploy your bot
   - The bot will start running using the `Procfile` configuration
   - Monitor the deployment logs to ensure it starts successfully

#### 4. Verify Deployment

1. Check the Railway logs for the startup message:
   ```
   🚀 === YOUR BEAUTIFUL SHEIN STOCK BOT ===
   🌟 Your beautiful bot is LIVE!
   ```

2. Open Telegram and start a chat with your bot
3. Send `/start` to test the bot

### Alternative: Deploy without GitHub

1. **Install Railway CLI**
   ```bash
   npm install -g @railway/cli
   ```

2. **Login to Railway**
   ```bash
   railway login
   ```

3. **Initialize and Deploy**
   ```bash
   railway init
   railway up
   ```

4. **Set Environment Variable**
   ```bash
   railway variables --set BOT_TOKEN=your_telegram_bot_token_here
   ```

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `BOT_TOKEN` | Your Telegram bot token from @BotFather | Yes |

## How It Works

1. The bot fetches product data from SHEIN India's API
2. It monitors both men's and women's clothing categories
3. Every 60 seconds, it checks for stock changes
4. When changes are detected, it sends notifications to all subscribed users
5. Users can manually check status or test API connection anytime

## API Endpoints Monitored

- **Men's Clothing**: SHEIN India Men's Category
- **Women's Clothing**: SHEIN India Women's Category

## Troubleshooting

### Bot not responding
- Check that your `BOT_TOKEN` environment variable is set correctly
- Verify the bot is running in Railway logs
- Ensure your bot token is valid in @BotFather

### Deployment fails on Railway
- Check Railway logs for error messages
- Ensure `requirements.txt` is in the root directory
- Verify Python version in `runtime.txt` is supported

### Stock updates not working
- Check Railway logs for API connection errors
- The bot scans every 60 seconds, be patient for updates
- Use `/test` command to verify API connectivity

## Project Structure

```
.
├── main.py              # Main bot application
├── requirements.txt     # Python dependencies
├── Procfile            # Railway deployment configuration
├── runtime.txt         # Python version specification
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## Support

For issues or questions:
1. Check the Railway deployment logs
2. Test API connectivity using `/test` command
3. Review the bot logs for error messages

## License

This project is for educational and personal use.
