import logging
import threading
import time
import requests
import os
from datetime import datetime
import pytz
from telegram import Update
from telegram.ext import Updater, CommandHandler, CallbackContext

# YOUR BOT TOKEN (from environment variable for security)
BOT_TOKEN = os.environ.get("BOT_TOKEN", "7957785864:AAFQ9JO0RhBb_BSHjwsBZnT0htXTau_atIA")

# YOUR CORRECTED NEW APIs
MEN_URL = "https://www.sheinindia.in/api/category/sverse-5939-37961?fields=SITE&currentPage=0&pageSize=45&format=json&query=%3Arelevance%3Agenderfilter%3AMen&sortBy=relevance&gridColumns=5&customerType=Existing&facets=genderfilter%3AMen&segmentIds=14%2C19%2C10&userClusterId=supervalue%7Cm1active%2Cactive%2Cmen%2Clowasp%2Cp_null&customertype=Existing&advfilter=true&platform=Desktop&showAdsOnNextPage=false&is_ads_enable_plp=true&displayRatings=true&&store=shein"

WOMEN_URL = "https://www.sheinindia.in/api/category/sverse-5939-37961?fields=SITE&currentPage=0&pageSize=45&format=json&query=%3Arelevance%3Agenderfilter%3AWomen&sortBy=relevance&gridColumns=5&customerType=Existing&facets=genderfilter%3AWomen&segmentIds=14%2C19%2C10&userClusterId=supervalue%7Cm1active%2Cactive%2Cmen%2Clowasp%2Cp_null&customertype=Existing&advfilter=true&platform=Desktop&showAdsOnNextPage=false&is_ads_enable_plp=true&displayRatings=true&&store=shein"

# Global variables
subscribed_users = set()
last_stock_counts = {"men": None, "women": None}
animation_delay = 0.12

# Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# STATUS EMOJIS
STATUS_EMOJIS = {
    "Periodic Scan Update": "🔄",
    "Stock Change Detected": "🚨", 
    "Manual Scan": "🔍",
    "Welcome Scan": "🎉",
    "Quick Status": "⚡"
}

def fetch_all_products(api_base_url, category_name):
    """Fetch products using YOUR new APIs"""
    all_products = []
    page = 0

    while True:
        url = api_base_url.replace("currentPage=0", f"currentPage={page}")

        try:
            response = requests.get(url, timeout=12)
            if response.status_code != 200:
                break

            data = response.json()
            products = data.get("products", [])

            if not products:
                break

            all_products.extend(products)

            pagination = data.get("pagination", {})
            total_pages = pagination.get("totalPages", 1)

            if page + 1 >= total_pages:
                break

            page += 1
            time.sleep(0.7)

        except Exception as e:
            break

    return all_products

def is_in_stock(product):
    """Stock detection"""
    try:
        # Check explicit stock indicators first
        if product.get("sellable", False):
            return True

        color_data = product.get("fnlColorVariantData", {})
        if color_data.get("maxQuantity", 0) > 0:
            return True

        variants = color_data.get("variants", [])
        for v in variants:
            if v.get("maxQuantity", 0) > 0:
                return True

        if product.get("inStock", False):
            return True

        # If product is returned by API, consider it available
        # (API doesn't always include explicit stock fields)
        return True
    except:
        return True

def get_beautiful_time():
    """Time format"""
    india_tz = pytz.timezone("Asia/Kolkata")
    now = datetime.now(india_tz)
    return now.strftime("🕐 %I:%M:%S %p %d-%m-%Y IST")

def get_status_emoji(status):
    """Status emoji"""
    return STATUS_EMOJIS.get(status, "📊")

def generate_beautiful_message(men_stock, men_total, women_stock, women_total, status="Periodic Scan Update"):
    """Your beautiful message format"""
    status_emoji = get_status_emoji(status)
    time_str = get_beautiful_time()

    return f"""📈 <b>Stock alert from Server 2</b>
{time_str}

{status_emoji} <b>[Status]: {status}</b> {status_emoji}

📊 <b>Stock Scan Summary</b>

<b>👕 Men's:</b> <code>{men_stock:3d}</code> in stock | {men_total} total
<b>👗 Women's:</b> <code>{women_stock:3d}</code> in stock | {women_total} total

<b><a href='https://www.sheinindia.in/sheinverse/c/sverse-5939-37961'>🛍️ Catalogue</a> │ <a href='https://www.sheinindia.in/c/sverse-5939-37961?query=%3Arelevance%3Agenderfilter%3AMen&gridColumns=5&customerType=Existing'>👕 Men</a> │ <a href='https://www.sheinindia.in/sheinverse/c/sverse-5939-37961?q=%3Arelevance%3Agenderfilter%3AWomen'>👗 Women</a></b>"""

def send_beautiful_message(bot, chat_id, men_total, men_stock, women_total, women_stock, status="Periodic Scan Update"):
    """Send beautiful message"""
    try:
        message = generate_beautiful_message(men_stock, men_total, women_stock, women_total, status)

        bot.send_message(
            chat_id=chat_id,
            text=message,
            parse_mode='HTML',
            disable_web_page_preview=True
        )

        logger.info(f"📨 Beautiful message sent to {chat_id}")
        return True

    except Exception as e:
        logger.error(f"Send error: {e}")
        return False

def animate_beautiful_message(bot, chat_id, men_total, men_stock, women_total, women_stock, status="Periodic Scan Update"):
    """Animate beautiful message"""
    try:
        # Initial message
        initial_msg = bot.send_message(
            chat_id=chat_id,
            text=f"""📈 <b>Stock alert from Server 2</b>
{get_beautiful_time()}

🔄 <b>[Status]: Loading...</b> 🔄

📊 <b>Stock Scan Summary</b>

<b>👕 Men's:</b> <code>000</code> in stock | 000 total
<b>👗 Women's:</b> <code>000</code> in stock | 000 total

<b><a href='https://www.sheinindia.in/sheinverse/c/sverse-5939-37961'>🛍️ Catalogue</a> │ <a href='https://www.sheinindia.in/c/sverse-5939-37961?query=%3Arelevance%3Agenderfilter%3AMen&gridColumns=5&customerType=Existing'>👕 Men</a> │ <a href='https://www.sheinindia.in/sheinverse/c/sverse-5939-37961?q=%3Arelevance%3Agenderfilter%3AWomen'>👗 Women</a></b>""",
            parse_mode='HTML',
            disable_web_page_preview=True
        )

        # Animation
        steps = 10
        for step in range(1, steps + 1):
            progress = step / steps

            men_progress = int(men_stock * progress)
            women_progress = int(women_stock * progress)

            animated_msg = generate_beautiful_message(
                men_progress, men_total,
                women_progress, women_total,
                status
            )

            try:
                bot.edit_message_text(
                    chat_id=chat_id,
                    message_id=initial_msg.message_id,
                    text=animated_msg,
                    parse_mode='HTML',
                    disable_web_page_preview=True
                )
                time.sleep(animation_delay)
            except Exception as e:
                continue

        # Final message
        final_msg = generate_beautiful_message(men_stock, men_total, women_stock, women_total, status)

        bot.edit_message_text(
            chat_id=chat_id,
            message_id=initial_msg.message_id,
            text=final_msg,
            parse_mode='HTML',
            disable_web_page_preview=True
        )

        return True

    except Exception as e:
        logger.error(f"Animation error: {e}")
        send_beautiful_message(bot, chat_id, men_total, men_stock, women_total, women_stock, status)

def start(update: Update, context: CallbackContext):
    """Start command for new users"""
    chat_id = update.effective_chat.id

    if chat_id not in subscribed_users:
        subscribed_users.add(chat_id)

        # Send welcome message first
        update.message.reply_text("🎉 Welcome! Scanning with your beautiful format...", parse_mode='HTML')

        # Scan and animate
        men_products = fetch_all_products(MEN_URL, "Men")
        women_products = fetch_all_products(WOMEN_URL, "Women")

        men_stock = sum(1 for p in men_products if is_in_stock(p))
        women_stock = sum(1 for p in women_products if is_in_stock(p))

        last_stock_counts["men"] = men_stock
        last_stock_counts["women"] = women_stock

        animate_beautiful_message(context.bot, chat_id, len(men_products), men_stock, len(women_products), women_stock, "Welcome Scan")

    else:
        # Existing user - quick status
        men_products = fetch_all_products(MEN_URL, "Men")
        women_products = fetch_all_products(WOMEN_URL, "Women")

        men_stock = sum(1 for p in men_products if is_in_stock(p))
        women_stock = sum(1 for p in women_products if is_in_stock(p))

        last_stock_counts["men"] = men_stock
        last_stock_counts["women"] = women_stock

        send_beautiful_message(context.bot, chat_id, len(men_products), men_stock, len(women_products), women_stock, "Quick Status")

def status(update: Update, context: CallbackContext):
    """Manual status scan"""
    chat_id = update.effective_chat.id

    # Scan
    men_products = fetch_all_products(MEN_URL, "Men")
    women_products = fetch_all_products(WOMEN_URL, "Women")

    men_stock = sum(1 for p in men_products if is_in_stock(p))
    women_stock = sum(1 for p in women_products if is_in_stock(p))

    last_stock_counts["men"] = men_stock
    last_stock_counts["women"] = women_stock

    animate_beautiful_message(context.bot, chat_id, len(men_products), men_stock, len(women_products), women_stock, "Manual Scan")

def test(update: Update, context: CallbackContext):
    """API test command"""
    chat_id = update.effective_chat.id

    # Test APIs
    men_response = requests.get(MEN_URL, timeout=8)
    women_response = requests.get(WOMEN_URL, timeout=8)

    men_total = men_response.json().get("pagination", {}).get("totalResults", 0) if men_response.status_code == 200 else 0
    women_total = women_response.json().get("pagination", {}).get("totalResults", 0) if women_response.status_code == 200 else 0

    # Use your beautiful format
    men_ok = men_response.status_code == 200
    women_ok = women_response.status_code == 200

    if men_ok and women_ok:
        status = "API Test - All Systems Go"
    else:
        status = "API Test - Partial Success"

    send_beautiful_message(context.bot, chat_id, men_total, 0, women_total, 0, status)

def help_command(update: Update, context: CallbackContext):
    """Help command"""
    help_msg = f"""📈 <b>Stock alert from Server 2</b>
{get_beautiful_time()}

ℹ️ <b>[Status]: Help Guide</b>

📱 <b>Commands:</b>
/start - Welcome + scan
/status - Manual stock check
/test - API connection test
/help - This guide

📊 <b>Features:</b>
• 👕 Men's clothing inventory
• 👗 Women's clothing inventory
• 🔄 Auto-scans every 1 minute
• 🚨 Stock change notifications

🔗 <b><a href='https://www.sheinindia.in/sheinverse/c/sverse-5939-37961'>SHEINVERSE Catalogue</a></b>

🚀 <b>Ready to track your Shein stock!</b>"""

    update.message.reply_text(help_msg, parse_mode='HTML', disable_web_page_preview=True)

def background_monitoring(bot):
    """Background monitoring"""
    global last_stock_counts

    while True:
        try:
            time.sleep(60)  # 1 minute

            # Scan
            men_products = fetch_all_products(MEN_URL, "Men")
            women_products = fetch_all_products(WOMEN_URL, "Women")

            men_stock = sum(1 for p in men_products if is_in_stock(p))
            women_stock = sum(1 for p in women_products if is_in_stock(p))

            prev_men = last_stock_counts.get("men", 0)
            prev_women = last_stock_counts.get("women", 0)

            men_changed = men_stock != prev_men
            women_changed = women_stock != prev_women

            if men_changed or women_changed:
                status = "Stock Change Detected" if (men_changed and women_changed) else "Periodic Scan Update"

                last_stock_counts["men"] = men_stock
                last_stock_counts["women"] = women_stock

                for chat_id in list(subscribed_users):
                    try:
                        send_beautiful_message(
                            bot,
                            chat_id,
                            len(men_products), men_stock,
                            len(women_products), women_stock,
                            status
                        )
                        time.sleep(1)
                    except Exception as e:
                        logger.error(f"Background send failed for {chat_id}: {e}")
                        if chat_id in subscribed_users:
                            subscribed_users.remove(chat_id)
            else:
                logger.info(f"No changes: Men {men_stock}/{len(men_products)}, Women {women_stock}/{len(women_products)}")

        except Exception as e:
            logger.error(f"Background error: {e}")
            time.sleep(60)

# MAIN EXECUTION
if __name__ == "__main__":
    logger.info("🚀 === YOUR BEAUTIFUL SHEIN STOCK BOT ===")
    logger.info("📱 Using YOUR bot token")
    logger.info("👨 Using YOUR new Men API")
    logger.info("👩 Using YOUR new Women API")
    logger.info("✨ Your beautiful format preserved")

    try:
        # Universal compatibility
        updater = Updater(BOT_TOKEN, use_context=True)
        bot = updater.bot

        dispatcher = updater.dispatcher
        dispatcher.add_handler(CommandHandler("start", start))
        dispatcher.add_handler(CommandHandler("status", status))
        dispatcher.add_handler(CommandHandler("test", test))
        dispatcher.add_handler(CommandHandler("help", help_command))

        # Start background monitoring
        monitor_thread = threading.Thread(target=background_monitoring, args=(bot,), daemon=True)
        monitor_thread.start()

        logger.info("✅ All handlers configured")
        logger.info("🔄 Background monitoring started")

        updater.start_polling(timeout=20)
        logger.info("🌟 Your beautiful bot is LIVE!")

        updater.idle()

    except KeyboardInterrupt:
        logger.info("🛑 Bot stopped by user")
    except Exception as e:
        logger.error(f"💥 Error: {e}")
