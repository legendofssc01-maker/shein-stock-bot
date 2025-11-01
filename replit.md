# SHEIN Stock Monitor Telegram Bot

## Project Overview
A Telegram bot that monitors SHEIN India's clothing inventory and sends real-time stock notifications to users. The bot tracks both men's and women's clothing categories, performing automatic scans every minute and notifying subscribers of any stock changes.

## Current State
- **Status**: Fully functional and running
- **Language**: Python 3.11
- **Bot Framework**: python-telegram-bot 13.15
- **Last Updated**: November 1, 2025

## Architecture

### Main Components
1. **Stock Monitoring System** (`main.py`)
   - Fetches product data from SHEIN India API
   - Tracks stock availability for men's and women's categories
   - Background monitoring thread runs every 60 seconds
   - Detects and reports stock changes

2. **Telegram Bot Interface**
   - Command handlers for user interactions
   - Beautiful formatted messages with HTML parsing
   - Animated stock update displays
   - User subscription management

3. **Data Tracking**
   - Global subscribed users set
   - Last known stock counts for change detection
   - Product inventory from SHEIN API

### Key Functions
- `fetch_all_products()`: Retrieves product data from API with pagination
- `is_in_stock()`: Determines product availability status
- `background_monitoring()`: Continuous stock monitoring loop
- `send_beautiful_message()`: Formats and sends stock updates
- `animate_beautiful_message()`: Creates animated stock displays

## Dependencies
- `python-telegram-bot==13.15`: Telegram bot framework
- `requests>=2.32.3`: HTTP library for API calls
- `pytz>=2024.1`: Timezone handling (India/Kolkata)

## Configuration Files
- `requirements.txt`: Python package dependencies
- `Procfile`: Railway deployment configuration (worker process)
- `runtime.txt`: Python version specification
- `pyproject.toml`: Project metadata
- `.gitignore`: Configured for Python projects and Replit

## Environment Variables
- `BOT_TOKEN`: Telegram bot authentication token (required)

## Bot Commands
- `/start`: Initialize bot and perform welcome scan
- `/status`: Manual stock check
- `/test`: API connectivity test
- `/help`: Display help guide

## Deployment Options

### Railway.app (Primary)
- Worker dyno configuration via Procfile
- Automatic dependency installation
- Environment variable management
- See README.md for detailed deployment steps

### Replit (Development)
- Workflow configured: `telegram-bot` running `python main.py`
- Console output type for log monitoring
- Automatic restart on file changes

## API Integration
- **SHEIN India Men's API**: Product category endpoint with filtering
- **SHEIN India Women's API**: Similar endpoint for women's products
- Both APIs use pagination (45 products per page)
- Request timeout: 12 seconds
- Rate limiting: 0.7s delay between paginated requests

## User Preferences
None documented yet.

## Recent Changes
- November 1, 2025:
  - Fixed dependency from `telegram` to `python-telegram-bot==13.15`
  - Created `requirements.txt` for proper dependency management
  - Added `Procfile` and `runtime.txt` for Railway deployment
  - Updated `.gitignore` to include Replit-specific files
  - Created comprehensive README.md with deployment guide
  - Configured workflow for bot execution

## Development Notes
- Bot token is hardcoded in main.py but can be overridden via environment variable
- Background monitoring runs in daemon thread
- Stock counts are stored in global dictionary
- Subscribed users are tracked in a global set (data is not persistent across restarts)
- Time display uses India timezone (Asia/Kolkata)

## Known Issues/Limitations
- User subscriptions are lost on bot restart (no database persistence)
- Stock counts reset to None on startup
- API endpoints are hardcoded in main.py
- No error recovery for extended API outages

## Future Improvements
- Add database for persistent user subscriptions
- Implement configurable scan intervals
- Add more detailed product information in notifications
- Create admin commands for bot management
- Add support for multiple product categories
- Implement rate limiting protection
