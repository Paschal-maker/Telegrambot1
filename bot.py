# import os
# import logging
# import json
# import random
# from datetime import datetime, timedelta
# from typing import Dict, List, Optional, Any
# from dataclasses import dataclass, asdict
# from enum import Enum
# import asyncio
# from dotenv import load_dotenv
# from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
# from telegram.ext import (
#     ApplicationBuilder,
#     CommandHandler,
#     CallbackQueryHandler,
#     MessageHandler,
#     ContextTypes,
#     filters,
#     ConversationHandler
# )
# from telegram.constants import ParseMode
# from telegram.error import TelegramError

# # Configure logging
# logging.basicConfig(
#     format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
#     level=logging.INFO,
#     handlers=[
#         logging.FileHandler('bot.log'),
#         logging.StreamHandler()
#     ]
# )
# logger = logging.getLogger(__name__)

# # Load environment variables
# load_dotenv()

# @dataclass
# class Config:
#     token: str
#     blog_url: str
#     signals_channel: str
#     bots_info: str
#     community_group: str
#     youtube_channel: str

#     @classmethod
#     def from_env(cls):
#         required = ['TELEGRAM_TOKEN']
#         for key in required:
#             if not os.getenv(key):
#                 raise ValueError(f"Missing required env var: {key}")
        
#         return cls(
#             token=os.getenv("TELEGRAM_TOKEN"),
#             blog_url=os.getenv("BLOG_URL", "https://yourblog.com"),
#             signals_channel=os.getenv("SIGNALS_CHANNEL", "https://t.me/yoursignalschannel"),
#             bots_info=os.getenv("BOTS_INFO", "https://yourwebsite.com/trading-bots"),
#             community_group=os.getenv("COMMUNITY_GROUP", "https://t.me/smartmoneyeng_community"),
#             youtube_channel=os.getenv("YOUTUBE_CHANNEL", "https://youtube.com/@smartmoneyeng")
#         )

# config = Config.from_env()

# class UserLevel(Enum):
#     BEGINNER = "🥚 Beginner"
#     INTERMEDIATE = "🐣 Intermediate"
#     ADVANCED = "🦅 Advanced"
#     WHALE = "🐋 Whale"

# @dataclass
# class UserProfile:
#     user_id: int
#     first_name: str
#     username: Optional[str] = None
#     first_seen: datetime = None
#     experience: Optional[str] = None
#     points: int = 100
#     badges: List[str] = None
#     last_bonus: Optional[datetime.date] = None
#     completed_actions: List[str] = None

#     def __post_init__(self):
#         if self.badges is None:
#             self.badges = ["🆕 Newbie"]
#         if self.completed_actions is None:
#             self.completed_actions = []
#         if self.first_seen is None:
#             self.first_seen = datetime.now()

# class TradingBot:
#     def __init__(self):
#         self.trading_tips = [
#             {"tip": "📊 **The 1% Rule**", "content": "Never risk more than 1% of your account on a single trade."},
#             {"tip": "📈 **Trend is Your Friend**", "content": "Always trade in the direction of the higher timeframe trend."},
#             {"tip": "🎯 **Risk-Reward Ratio**", "content": "Look for trades with at least 1:2 risk-reward ratio."}
#         ]
        
#         self.quiz_questions = [
#             {
#                 "question": "What does 'HODL' mean in crypto?",
#                 "options": ["Hold On for Dear Life", "High Octane Digital Ledger", "Hold or Die Later", "Hyper Optimized Digital Lending"],
#                 "correct": 0,
#                 "explanation": "HODL originated from a typo in a Bitcoin forum post and means holding your crypto long-term!"
#             },
#             {
#                 "question": "What is a 'whale' in crypto trading?",
#                 "options": ["A large holder of cryptocurrency", "A type of token", "A trading bot", "A scammer"],
#                 "correct": 0,
#                 "explanation": "Whales are individuals or entities that hold large amounts of cryptocurrency."
#             }
#         ]
        
#         self.bots = {
#             'scalping': {
#                 'name': '⚡ SCALPING PRO',
#                 'description': 'High-frequency trading bot for rapid profits',
#                 'performance': '+156% this month',
#                 'win_rate': '82%',
#                 'min_capital': '$100'
#             },
#             'swing': {
#                 'name': '📊 SWING MASTER',
#                 'description': 'Captures medium-term market movements',
#                 'performance': '+89% this month',
#                 'win_rate': '76%',
#                 'min_capital': '$500'
#             }
#         }

# class BotManager:
#     def __init__(self):
#         self.trading_bot = TradingBot()
#         self.user_profiles: Dict[int, UserProfile] = {}
#         self.user_sessions: Dict[int, Dict[str, Any]] = {}

#     def get_or_create_user(self, user_id: int, first_name: str, username: Optional[str] = None) -> UserProfile:
#         """Get existing user profile or create new one"""
#         if user_id not in self.user_profiles:
#             self.user_profiles[user_id] = UserProfile(
#                 user_id=user_id,
#                 first_name=first_name,
#                 username=username
#             )
#         return self.user_profiles[user_id]

#     def calculate_level(self, points: int) -> str:
#         """Calculate user level based on points"""
#         if points < 500:
#             return UserLevel.BEGINNER.value
#         elif points < 2000:
#             return UserLevel.INTERMEDIATE.value
#         elif points < 5000:
#             return UserLevel.ADVANCED.value
#         return UserLevel.WHALE.value

#     def generate_signal(self) -> Dict[str, str]:
#         """Generate a realistic trading signal"""
#         pairs = ["BTC/USDT", "ETH/USDT", "BNB/USDT"]
#         return {
#             "time": datetime.now().strftime("%H:%M UTC"),
#             "pair": random.choice(pairs),
#             "type": random.choice(["LONG 📈", "SHORT 📉"]),
#             "entry": f"${random.randint(42000, 45000)}",
#             "tp1": f"${random.randint(45000, 47000)}",
#             "sl": f"${random.randint(41000, 42000)}",
#             "confidence": f"{random.randint(75, 95)}%"
#         }

# bot_manager = BotManager()

# # Keyboard factories
# def create_main_menu_keyboard(user_profile: UserProfile) -> InlineKeyboardMarkup:
#     return InlineKeyboardMarkup([
#         [InlineKeyboardButton("📊 LIVE SIGNALS", callback_data="signals_main")],
#         [InlineKeyboardButton("🤖 TRADING BOTS", callback_data="bots_main")],
#         [InlineKeyboardButton("📚 LEARN & EARN", callback_data="learn_main")],
#         [InlineKeyboardButton("🎮 QUIZ & REWARDS", callback_data="quiz_main")],
#         [InlineKeyboardButton("💰 MY BALANCE", callback_data="balance")]
#     ])

# def create_first_time_keyboard() -> InlineKeyboardMarkup:
#     return InlineKeyboardMarkup([
#         [InlineKeyboardButton("Yes ✅", callback_data='first_time')],
#         [InlineKeyboardButton("No 🔥", callback_data='returning')]
#     ])

# # Handlers
# async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     """Start command handler"""
#     user = update.effective_user
#     profile = bot_manager.get_or_create_user(user.id, user.first_name, user.username)
    
#     welcome_text = f"""
# 👋 **Welcome to SmartMoneyEngBot, {user.first_name}!**

# ✨ **What I can do:**
# • 📊 Real-time Trading Signals
# • 🤖 Automated Trading Bots  
# • 📚 Educational Content
# • 🎮 Quizzes & Rewards

# **Is this your first time trading?**
#     """
    
#     await update.message.reply_text(
#         welcome_text,
#         reply_markup=create_first_time_keyboard(),
#         parse_mode=ParseMode.MARKDOWN
#     )

# async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     """Main callback query handler"""
#     query = update.callback_query
#     await query.answer()
    
#     data = query.data
#     user = query.from_user
#     profile = bot_manager.get_or_create_user(user.id, user.first_name, user.username)
    
#     try:
#         if data == 'first_time':
#             profile.experience = 'beginner'
#             profile.points += 50
#             profile.badges.append("📘 Beginner")
#             await show_beginner_menu(query, profile)
            
#         elif data == 'returning':
#             profile.experience = 'experienced'
#             profile.badges.append("🔥 Experienced")
#             await show_experienced_menu(query, profile)
            
#         elif data == 'main_menu':
#             await show_main_menu(query, profile)
            
#         elif data == 'signals_main':
#             signal = bot_manager.generate_signal()
#             await show_signal(query, signal, profile)
            
#         elif data == 'bots_main':
#             await show_bots_menu(query, profile)
            
#         elif data.startswith('bot_'):
#             bot_type = data.replace('bot_', '')
#             await show_bot_details(query, bot_type, profile)
            
#         elif data == 'quiz_main':
#             await start_quiz(query, profile)
            
#         elif data.startswith('quiz_answer_'):
#             await handle_quiz_answer(query, profile, data)
            
#         elif data == 'balance':
#             await show_balance(query, profile)
            
#         elif data == 'daily_bonus':
#             await handle_daily_bonus(query, profile)
            
#         else:
#             await show_main_menu(query, profile)
            
#     except Exception as e:
#         logger.error(f"Error in button_callback: {e}")
#         await query.edit_message_text("Something went wrong. Please try again.")

# async def show_main_menu(query, profile: UserProfile):
#     """Show main menu"""
#     text = f"""
# 🏠 **MAIN MENU**

# 👤 **{profile.first_name}**
# 💎 **Points:** {profile.points}
# 🏆 **{bot_manager.calculate_level(profile.points)}**

# 📌 **Quick Commands:**
# /signal - Get signal
# /bots - View bots  
# /quiz - Take quiz
#     """
    
#     await query.edit_message_text(
#         text,
#         reply_markup=create_main_menu_keyboard(profile),
#         parse_mode=ParseMode.MARKDOWN
#     )

# async def show_beginner_menu(query, profile: UserProfile):
#     """Show beginner menu"""
#     text = f"""
# 📈 **Welcome Beginner!**

# 🎁 **+50 points bonus!**

# **Next Steps:**
# 1️⃣ Learn basics → [Blog]({config.blog_url})
# 2️⃣ Practice signals → /signal
# 3️⃣ Join community → [Group]({config.community_group})

# What would you like to do?
#     """
    
#     keyboard = InlineKeyboardMarkup([
#         [InlineKeyboardButton("📊 Signals", callback_data="signals_main")],
#         [InlineKeyboardButton("🤖 Bots", callback_data="bots_main")],
#         [InlineKeyboardButton("🏠 Menu", callback_data="main_menu")]
#     ])
    
#     await query.edit_message_text(
#         text,
#         reply_markup=keyboard,
#         parse_mode=ParseMode.MARKDOWN,
#         disable_web_page_preview=True
#     )

# async def show_experienced_menu(query, profile: UserProfile):
#     """Show experienced trader menu"""
#     text = f"""
# 🔥 **Welcome Back!**

# **Advanced Features:**
# • Live signals (80%+ winrate)
# • Trading bots (+150% monthly)
# • VIP strategies

# Ready to trade?
#     """
    
#     keyboard = InlineKeyboardMarkup([
#         [InlineKeyboardButton("📊 Signals", callback_data="signals_main")],
#         [InlineKeyboardButton("🤖 Bots", callback_data="bots_main")],
#         [InlineKeyboardButton("🏠 Menu", callback_data="main_menu")]
#     ])
    
#     await query.edit_message_text(
#         text,
#         reply_markup=keyboard,
#         parse_mode=ParseMode.MARKDOWN
#     )

# async def show_signal(query, signal: Dict, profile: UserProfile):
#     """Show trading signal"""
#     text = f"""
# 📊 **LIVE SIGNAL**

# **{signal['pair']}** {signal['type']}
# ⏰ {signal['time']}

# **Entry:** {signal['entry']}
# **TP1:** {signal['tp1']}
# **Stop Loss:** {signal['sl']}
# **Confidence:** {signal['confidence']}

# [Join Signals →]({config.signals_channel})
#     """
    
#     keyboard = InlineKeyboardMarkup([
#         [InlineKeyboardButton("🔄 New Signal", callback_data="signals_main")],
#         [InlineKeyboardButton("📚 Blog", url=config.blog_url)],
#         [InlineKeyboardButton("🏠 Menu", callback_data="main_menu")]
#     ])
    
#     await query.edit_message_text(
#         text,
#         reply_markup=keyboard,
#         parse_mode=ParseMode.MARKDOWN,
#         disable_web_page_preview=True
#     )

# async def show_bots_menu(query, profile: UserProfile):
#     """Show trading bots menu"""
#     text = f"""
# 🤖 **TRADING BOTS**

# **Available Bots:**
# ⚡ Scalping Pro - +156% monthly
# 📊 Swing Master - +89% monthly

# [Full Details →]({config.bots_info})
#     """
    
#     keyboard = InlineKeyboardMarkup([
#         [InlineKeyboardButton("⚡ Scalping", callback_data="bot_scalping")],
#         [InlineKeyboardButton("📊 Swing", callback_data="bot_swing")],
#         [InlineKeyboardButton("🌐 Website", url=config.bots_info)],
#         [InlineKeyboardButton("🏠 Menu", callback_data="main_menu")]
#     ])
    
#     await query.edit_message_text(
#         text,
#         reply_markup=keyboard,
#         parse_mode=ParseMode.MARKDOWN,
#         disable_web_page_preview=True
#     )

# async def show_bot_details(query, bot_type: str, profile: UserProfile):
#     """Show specific bot details"""
#     bot = bot_manager.trading_bot.bots.get(bot_type, bot_manager.trading_bot.bots['scalping'])
    
#     text = f"""
# {bot['name']}

# {bot['description']}
# 💰 {bot['performance']}
# ✅ {bot['win_rate']} win rate
# 💵 Min: {bot['min_capital']}

# [Deploy Now →]({config.bots_info})
#     """
    
#     keyboard = InlineKeyboardMarkup([
#         [InlineKeyboardButton("🚀 Deploy", url=config.bots_info)],
#         [InlineKeyboardButton("📊 Bots Menu", callback_data="bots_main")],
#         [InlineKeyboardButton("🏠 Menu", callback_data="main_menu")]
#     ])
    
#     await query.edit_message_text(
#         text,
#         reply_markup=keyboard,
#         parse_mode=ParseMode.MARKDOWN,
#         disable_web_page_preview=True
#     )

# async def start_quiz(query, profile: UserProfile):
#     """Start a quiz"""
#     quiz = random.choice(bot_manager.trading_bot.quiz_questions)
#     bot_manager.user_sessions[profile.user_id] = {'current_quiz': quiz}
    
#     text = f"""
# 🎮 **QUIZ TIME**
# 💰 **Reward: 100 points**

# **Q: {quiz['question']}**

# Choose answer:
#     """
    
#     keyboard = []
#     for i, option in enumerate(quiz['options']):
#         keyboard.append([InlineKeyboardButton(f"{chr(65+i)}) {option}", callback_data=f"quiz_answer_{i}")])
#     keyboard.append([InlineKeyboardButton("🏠 Menu", callback_data="main_menu")])
    
#     await query.edit_message_text(
#         text,
#         reply_markup=InlineKeyboardMarkup(keyboard),
#         parse_mode=ParseMode.MARKDOWN
#     )

# async def handle_quiz_answer(query, profile: UserProfile, data: str):
#     """Handle quiz answer"""
#     answer_idx = int(data.split('_')[-1])
#     quiz = bot_manager.user_sessions.get(profile.user_id, {}).get('current_quiz')
    
#     if not quiz:
#         await query.edit_message_text("Quiz expired! Start new one.")
#         return
    
#     if answer_idx == quiz['correct']:
#         profile.points += 100
#         text = f"""
# ✅ **CORRECT!** 🎉

# +100 points!
# **Total:** {profile.points}

# {quiz['explanation']}
#         """
#     else:
#         text = f"""
# ❌ **Wrong!**

# **Correct:** {quiz['options'][quiz['correct']]}

# {quiz['explanation']}
#         """
    
#     keyboard = InlineKeyboardMarkup([
#         [InlineKeyboardButton("🎲 New Quiz", callback_data="quiz_main")],
#         [InlineKeyboardButton("🏠 Menu", callback_data="main_menu")]
#     ])
    
#     await query.edit_message_text(
#         text,
#         reply_markup=keyboard,
#         parse_mode=ParseMode.MARKDOWN
#     )

# async def show_balance(query, profile: UserProfile):
#     """Show user balance"""
#     today = datetime.now().date()
#     can_claim_bonus = profile.last_bonus != today if profile.last_bonus else True
    
#     text = f"""
# 💰 **YOUR BALANCE**

# 💎 **Points:** {profile.points}
# 🏆 **{bot_manager.calculate_level(profile.points)}**
# 🏅 **{', '.join(profile.badges)}**

# 🎁 Daily bonus available: {'✅' if can_claim_bonus else '❌'}
#     """
    
#     keyboard = InlineKeyboardMarkup([
#         [InlineKeyboardButton("🎁 Daily Bonus", callback_data="daily_bonus")],
#         [InlineKeyboardButton("🎮 Quiz", callback_data="quiz_main")],
#         [InlineKeyboardButton("🏠 Menu", callback_data="main_menu")]
#     ])
    
#     await query.edit_message_text(
#         text,
#         reply_markup=keyboard,
#         parse_mode=ParseMode.MARKDOWN
#     )

# async def handle_daily_bonus(query, profile: UserProfile):
#     """Handle daily bonus claim"""
#     today = datetime.now().date()
    
#     if profile.last_bonus == today:
#         text = "❌ **Already claimed today!**\nCome back tomorrow!"
#     else:
#         bonus = random.randint(50, 150)
#         profile.points += bonus
#         profile.last_bonus = today
#         text = f"🎉 **DAILY BONUS!**\n\n+{bonus} points!\n**Total:** {profile.points}"
    
#     keyboard = InlineKeyboardMarkup([
#         [InlineKeyboardButton("🏠 Menu", callback_data="main_menu")]
#     ])
    
#     await query.edit_message_text(
#         text,
#         reply_markup=keyboard,
#         parse_mode=ParseMode.MARKDOWN
#     )

# # Command handlers
# async def signal_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     """Quick signal command"""
#     signal = bot_manager.generate_signal()
#     await update.message.reply_text(
#         f"📊 **QUICK SIGNAL**\n\n{json.dumps(signal, indent=2)}",
#         parse_mode=ParseMode.MARKDOWN
#     )

# async def balance_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     """Balance command"""
#     user = update.effective_user
#     profile = bot_manager.get_or_create_user(user.id, user.first_name, user.username)
#     await show_balance_query(update.callback_query if update.callback_query else None, profile)

# # Message handler
# async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     """Handle text messages"""
#     text = update.message.text.lower()
#     responses = {
#         'hello': '👋 Hi! Use /start to begin trading!',
#         'help': 'ℹ️ Use /start, /signal, /bots, /quiz, /balance',
#         'menu': '🏠 Main menu: /start'
#     }
    
#     for key, response in responses.items():
#         if key in text:
#             await update.message.reply_text(response)
#             return

# # Error handler
# async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     """Global error handler"""
#     logger.error(f"Exception: {context.error}")
#     if update and update.effective_message:
#         try:
#             await update.effective_message.reply_text("😵 Something went wrong. Try /start")
#         except:
#             pass

# def main():
#     """Main function"""
#     # Create application
#     app = ApplicationBuilder().token(config.token).build()
    
#     # Add handlers
#     app.add_handler(CommandHandler("start", start))
#     app.add_handler(CommandHandler("signal", signal_command))
#     app.add_handler(CommandHandler("balance", balance_command))
#     app.add_handler(CommandHandler("menu", start))
    
#     # Callback handler (handles ALL buttons)
#     app.add_handler(CallbackQueryHandler(button_callback))
    
#     # Message handler
#     app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
#     # Error handler
#     app.add_error_handler(error_handler)
    
#     # Start bot
#     logger.info("🚀 SmartMoneyEngBot starting...")
#     logger.info(f"📊 Blog: {config.blog_url}")
#     logger.info(f"📢 Signals: {config.signals_channel}")
    
#     app.run_polling(drop_pending_updates=True)

# if __name__ == '__main__':
#     main()

import os
import logging
import json
import random
from datetime import datetime, timedelta
from typing import Dict, List
import asyncio
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import (
    ApplicationBuilder, 
    CommandHandler, 
    CallbackQueryHandler, 
    ContextTypes,
    MessageHandler,
    filters,
    ConversationHandler
)
from telegram.constants import ParseMode

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Load token from .env
load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")

if not TOKEN:
    raise ValueError("No TELEGRAM_TOKEN found in .env file")

# Resources - UPDATE THESE WITH YOUR ACTUAL LINKS
BLOG_URL = "https://yourblog.com"  # Replace with your blog URL
SIGNALS_CHANNEL = "https://t.me/yoursignalschannel"  # Replace with your signals channel
BOTS_INFO = "https://yourwebsite.com/trading-bots"  # Replace with your bots info
COMMUNITY_GROUP = "https://t.me/smartmoneyeng_community"  # Replace with your community
YOUTUBE_CHANNEL = "https://youtube.com/@smartmoneyeng"  # Replace with your YouTube

# User database simulation (replace with real DB in production)
user_profiles = {}
user_sessions = {}

# Interactive features database
class InteractiveContent:
    trading_tips = [
        {
            "tip": "📊 **The 1% Rule**",
            "content": "Never risk more than 1% of your account on a single trade. This ensures you can survive 20+ losing trades in a row!"
        },
        {
            "tip": "📈 **Trend is Your Friend**",
            "content": "Always trade in the direction of the higher timeframe trend. It increases your win rate by up to 60%!"
        },
        {
            "tip": "🎯 **Risk-Reward Ratio**",
            "content": "Look for trades with at least 1:2 risk-reward ratio. Even with 50% win rate, you'll be profitable!"
        }
    ]
    
    market_updates = [
        "🔥 **Bitcoin** is showing strength above $50k",
        "📊 **Ethereum** gas fees at 6-month low",
        "🚀 **DeFi** TVL reaches $100B",
        "💎 **NFT** market volume up 300% this week"
    ]
    
    quiz_questions = [
        {
            "question": "What does 'HODL' mean in crypto?",
            "options": ["Hold On for Dear Life", "High Octane Digital Ledger", "Hold or Die Later", "Hyper Optimized Digital Lending"],
            "correct": 0,
            "explanation": "HODL originated from a typo in a Bitcoin forum post and means holding your crypto long-term!"
        },
        {
            "question": "What is a 'whale' in crypto trading?",
            "options": ["A large holder of cryptocurrency", "A type of token", "A trading bot", "A scammer"],
            "correct": 0,
            "explanation": "Whales are individuals or entities that hold large amounts of cryptocurrency and can influence market prices."
        }
    ]

# Start command - FIXED to handle your original buttons
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_id = user.id
    
    # Initialize user profile
    if user_id not in user_profiles:
        user_profiles[user_id] = {
            "first_seen": datetime.now(),
            "name": user.first_name,
            "username": user.username,
            "experience": None,
            "risk_level": None,
            "points": 100,
            "badges": ["🆕 Newbie"],
            "completed_actions": []
        }
    
    # Your original keyboard
    keyboard = [
        [InlineKeyboardButton("Yes ✅", callback_data='first_time')],
        [InlineKeyboardButton("No 🔥", callback_data='not_first_time')],
        [InlineKeyboardButton("📚 Read Blog First", url=BLOG_URL)]
    ]
    
    welcome_text = f"""
👋 **Welcome to SmartMoneyEngBot, {user.first_name}!** 

I'm your personal trading assistant. Let me help you navigate the markets:

✨ **What I can do for you:**
• 📊 **Real-time Trading Signals** - Get entry/exit points
• 🤖 **Automated Trading Bots** - Let AI trade for you
• 📚 **Educational Blog** - Learn trading strategies
• 💰 **Profit Calculator** - Plan your trades
• 🎮 **Quiz & Rewards** - Earn points while learning

**Is this your first time trading?**
"""
    
    await update.message.reply_text(
        welcome_text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown'
    )

# Handle first_time callback
async def handle_first_time(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id
    
    # Update user profile
    user_profiles[user_id]['experience'] = 'beginner'
    user_profiles[user_id]['badges'].append("📘 Beginner")
    user_profiles[user_id]['points'] += 50  # Bonus for honesty
    
    message = """
📈 **Welcome to Your Trading Journey!**

Since you're new, I'll guide you step by step:

📘 **Step 1: Learn the Basics**
Visit our blog for beginner guides
→ [Click here to read]({blog_url})

📊 **Step 2: Start with Free Signals**
Practice with our free signals (paper trade first!)
→ Click the button below

🤖 **Step 3: Explore Trading Bots**
See how automation can help you
→ Check out our bots section

💡 **Pro Tips for Beginners:**
• Start with a demo account
• Never invest what you can't afford to lose
• Learn one strategy at a time
• Keep a trading journal

🎁 **Welcome Bonus:** +50 💎 added to your account!

What would you like to explore first?
    """.format(blog_url=BLOG_URL)
    
    keyboard = [
        [InlineKeyboardButton("📊 View Signals", callback_data="signals_main"),
         InlineKeyboardButton("🤖 Check Bots", callback_data="bots_main")],
        [InlineKeyboardButton("📚 Learning Center", callback_data="learn_main"),
         InlineKeyboardButton("💰 My Balance", callback_data="check_balance")],
        [InlineKeyboardButton("🏠 Main Menu", callback_data="main_menu")]
    ]
    
    await query.edit_message_text(
        message,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown',
        disable_web_page_preview=True
    )

# Handle not_first_time callback
async def handle_not_first_time(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id
    
    # Update user profile
    user_profiles[user_id]['experience'] = 'experienced'
    user_profiles[user_id]['badges'].append("🔥 Experienced")
    
    message = """
🔥 **Welcome Back, Experienced Trader!**

Great to have you here! Check out our advanced tools:

🚀 **Live Trading Signals**
Real-time entry/exit with high win rate
→ Get signals now

⚡ **High-Performance Bots**
Our most profitable automated strategies
→ Deploy in minutes

📈 **Premium Strategies**
Exclusive algorithms used by top traders
→ Boost your profits

💎 **VIP Features:**
• Early access to signals
• Advanced bot strategies
• 24/7 priority support
• Monthly strategy calls

What interests you most?
    """
    
    keyboard = [
        [InlineKeyboardButton("📊 Live Signals", callback_data="signals_main"),
         InlineKeyboardButton("🤖 Deploy Bots", callback_data="bots_main")],
        [InlineKeyboardButton("💎 VIP Access", callback_data="vip_signals"),
         InlineKeyboardButton("📊 Market Insights", callback_data="market_insights")],
        [InlineKeyboardButton("🏠 Main Menu", callback_data="main_menu")]
    ]
    
    await query.edit_message_text(
        message,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown'
    )

# Main menu
async def show_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    
    # Determine which message to edit
    if update.callback_query:
        message_func = update.callback_query.edit_message_text
        user = update.callback_query.from_user
    else:
        message_func = update.message.reply_text
        user = update.effective_user
    
    menu_text = f"""
╔══════════════════════════════╗
║        🏠 **MAIN MENU**       ║
╚══════════════════════════════╝

👤 **Trader:** {user.first_name}
💎 **Points:** {user_profiles.get(user_id, {}).get('points', 0)}
📊 **Level:** {calculate_level(user_profiles.get(user_id, {}).get('points', 0))}

━━━━━━━━━━━━━━━━━━━━━━━━━
📌 **Quick Commands:**
• /signal - Get instant signal
• /bots - View trading bots
• /learn - Educational content
• /quiz - Test your knowledge
• /price [coin] - Check price

━━━━━━━━━━━━━━━━━━━━━━━━━
👇 **Select a category:**
"""
    
    keyboard = [
        [InlineKeyboardButton("📊 LIVE SIGNALS", callback_data="signals_main"),
         InlineKeyboardButton("🤖 TRADING BOTS", callback_data="bots_main")],
        [InlineKeyboardButton("📚 LEARN & EARN", callback_data="learn_main"),
         InlineKeyboardButton("💰 PROFIT CALC", callback_data="calculator")],
        [InlineKeyboardButton("🎮 QUIZ & REWARDS", callback_data="quiz_main"),
         InlineKeyboardButton("👥 COMMUNITY", callback_data="community_main")],
        [InlineKeyboardButton("📈 MARKET INSIGHTS", callback_data="market_insights"),
         InlineKeyboardButton("🎁 DAILY BONUS", callback_data="daily_bonus")],
        [InlineKeyboardButton("🏆 LEADERBOARD", callback_data="leaderboard"),
         InlineKeyboardButton("ℹ️ HELP", callback_data="help")]
    ]
    
    await message_func(
        menu_text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown'
    )

# Signals main
async def signals_main(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    
    # Generate a live signal
    signal = generate_live_signal()
    
    signal_text = f"""
╔══════════════════════════════╗
║      📊 **LIVE SIGNALS**      ║
╚══════════════════════════════╝

🔴 **ACTIVE SIGNAL - {signal['time']}**

**Pair:** {signal['pair']}
**Type:** {signal['type']}
**Entry Zone:** {signal['entry']}
**Take Profit 1:** {signal['tp1']} ✅
**Take Profit 2:** {signal['tp2']} 🎯
**Stop Loss:** {signal['sl']} 🛡️

📊 **Confidence:** {signal['confidence']}%
📈 **Risk/Reward:** 1:{signal['rr']}

━━━━━━━━━━━━━━━━━━━━━━━━━
📌 **Analysis:**
{signal['analysis']}

📊 **Today's Performance:**
• Wins: 8 | Losses: 2 | Win Rate: 80%
• Total Profit: +$2,350

🔗 **Connect to your blog:** [Read Analysis]({BLOG_URL})
📢 **Join Signals Channel:** [Click Here]({SIGNALS_CHANNEL})
"""
    
    keyboard = [
        [InlineKeyboardButton("🔄 New Signal", callback_data="signals_main"),
         InlineKeyboardButton("💎 VIP Signals", callback_data="vip_signals")],
        [InlineKeyboardButton("📚 Blog Analysis", url=BLOG_URL),
         InlineKeyboardButton("📢 Free Channel", url=SIGNALS_CHANNEL)],
        [InlineKeyboardButton("◀️ Back to Menu", callback_data="main_menu")]
    ]
    
    await query.edit_message_text(
        signal_text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown',
        disable_web_page_preview=True
    )

# Bots main
async def bots_main(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    
    bots_text = f"""
╔══════════════════════════════╗
║      🤖 **TRADING BOTS**      ║
╚══════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━
📊 **AVAILABLE BOTS**
━━━━━━━━━━━━━━━━━━━━━━━━━

1️⃣ **SCALPING PRO ⚡**
   • Profit: +156% this month
   • Win Rate: 82%
   • Min Capital: $100
   • Risk: Medium

2️⃣ **SWING MASTER 📊**
   • Profit: +89% this month
   • Win Rate: 76%
   • Min Capital: $500
   • Risk: Low-Medium

3️⃣ **GRID GENIUS 🔄**
   • Profit: +45% this month
   • Win Rate: 91%
   • Min Capital: $200
   • Risk: Low

4️⃣ **AI TRADER 🤖**
   • Profit: +212% this month
   • Win Rate: 79%
   • Min Capital: $1000
   • Risk: Medium-High

━━━━━━━━━━━━━━━━━━━━━━━━━
🔗 **Detailed Bot Info:** [Visit Website]({BOTS_INFO})
"""
    
    keyboard = [
        [InlineKeyboardButton("⚡ Scalping Pro", callback_data="bot_scalping"),
         InlineKeyboardButton("📊 Swing Master", callback_data="bot_swing")],
        [InlineKeyboardButton("🔄 Grid Genius", callback_data="bot_grid"),
         InlineKeyboardButton("🤖 AI Trader", callback_data="bot_ai")],
        [InlineKeyboardButton("📊 Compare All", url=BOTS_INFO),
         InlineKeyboardButton("🚀 Deploy Bot", callback_data="deploy_bot")],
        [InlineKeyboardButton("◀️ Back to Menu", callback_data="main_menu")]
    ]
    
    await query.edit_message_text(
        bots_text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown',
        disable_web_page_preview=True
    )

# Bot details
async def bot_details(update: Update, context: ContextTypes.DEFAULT_TYPE, bot_type: str):
    query = update.callback_query
    
    bots = {
        'scalping': {
            'name': '⚡ SCALPING PRO',
            'description': 'High-frequency trading bot for rapid profits',
            'performance': '+156% this month',
            'win_rate': '82%',
            'trades': '5,678 this month',
            'drawdown': '3.2%',
            'min_capital': '$100',
            'features': [
                '20-30 trades per day',
                '0.5-1.5% profit per trade',
                'AI-powered entry detection',
                'Multi-exchange support'
            ]
        },
        'swing': {
            'name': '📊 SWING MASTER',
            'description': 'Captures medium-term market movements',
            'performance': '+89% this month',
            'win_rate': '76%',
            'trades': '456 this month',
            'drawdown': '5.1%',
            'min_capital': '$500',
            'features': [
                '3-7 trades per week',
                '5-15% profit per trade',
                'Trend following algorithm',
                'News sentiment analysis'
            ]
        },
        'grid': {
            'name': '🔄 GRID GENIUS',
            'description': '24/7 automated grid trading',
            'performance': '+45% this month',
            'win_rate': '91%',
            'trades': '12,456 this month',
            'drawdown': '2.1%',
            'min_capital': '$200',
            'features': [
                'Works in any market condition',
                'Automatic grid adjustment',
                'Low risk, steady returns',
                'Set and forget'
            ]
        },
        'ai': {
            'name': '🤖 AI TRADER',
            'description': 'Advanced AI-powered trading',
            'performance': '+212% this month',
            'win_rate': '79%',
            'trades': '892 this month',
            'drawdown': '8.7%',
            'min_capital': '$1000',
            'features': [
                'Machine learning algorithms',
                'Adapts to market conditions',
                'Institutional-grade strategies',
                'Real-time optimization'
            ]
        }
    }
    
    bot = bots.get(bot_type, bots['scalping'])
    
    features_text = '\n'.join([f"✅ {f}" for f in bot['features']])
    
    details_text = f"""
╔══════════════════════════════╗
║      {bot['name']}            ║
╚══════════════════════════════╝

📝 **Description:**
{bot['description']}

📊 **Performance Metrics:**
• Monthly Return: {bot['performance']}
• Win Rate: {bot['win_rate']}
• Monthly Trades: {bot['trades']}
• Max Drawdown: {bot['drawdown']}
• Min Capital: {bot['min_capital']}

━━━━━━━━━━━━━━━━━━━━━━━━━
✨ **Key Features:**
{features_text}

━━━━━━━━━━━━━━━━━━━━━━━━━
🔗 **Full Details:** [Visit Website]({BOTS_INFO})
"""
    
    keyboard = [
        [InlineKeyboardButton("🚀 Deploy This Bot", callback_data=f"deploy_{bot_type}")],
        [InlineKeyboardButton("📊 See Live Performance", url=BOTS_INFO)],
        [InlineKeyboardButton("◀️ Back to Bots", callback_data="bots_main")]
    ]
    
    await query.edit_message_text(
        details_text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown',
        disable_web_page_preview=True
    )

# Learn main
async def learn_main(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    
    learn_text = f"""
╔══════════════════════════════╗
║      📚 **LEARN & EARN**      ║
╚══════════════════════════════╝

🎓 **Educational Resources:**

📘 **Beginner Section:**
• Crypto Basics Guide
• How to Read Charts
• First Trade Tutorial
• Risk Management 101

📗 **Intermediate:**
• Technical Analysis
• Trading Psychology
• Strategy Development
• Market Analysis

📙 **Advanced:**
• Algorithmic Trading
• Options Strategies
• Institutional Tactics
• Portfolio Management

━━━━━━━━━━━━━━━━━━━━━━━━━
📌 **Daily Trading Tip:**
{random.choice(InteractiveContent.trading_tips)['content']}

🔗 **Read Full Blog:** [Visit Website]({BLOG_URL})
📺 **Video Tutorials:** [YouTube Channel]({YOUTUBE_CHANNEL})
"""
    
    keyboard = [
        [InlineKeyboardButton("📘 Beginner Guide", url=f"{BLOG_URL}/beginner"),
         InlineKeyboardButton("📗 Intermediate", url=f"{BLOG_URL}/intermediate")],
        [InlineKeyboardButton("📙 Advanced", url=f"{BLOG_URL}/advanced"),
         InlineKeyboardButton("🎥 Watch Videos", url=YOUTUBE_CHANNEL)],
        [InlineKeyboardButton("📝 Take Quiz", callback_data="quiz_main"),
         InlineKeyboardButton("📊 Trading Glossary", callback_data="glossary")],
        [InlineKeyboardButton("◀️ Back to Menu", callback_data="main_menu")]
    ]
    
    await query.edit_message_text(
        learn_text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown',
        disable_web_page_preview=True
    )

# Quiz main
async def quiz_main(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id
    
    quiz = random.choice(InteractiveContent.quiz_questions)
    context.user_data['current_quiz'] = quiz
    
    quiz_text = f"""
╔══════════════════════════════╗
║      🎮 **TRADING QUIZ**      ║
╚══════════════════════════════╝

💰 **Your Points:** {user_profiles.get(user_id, {}).get('points', 100)} 💎

📝 **Question:**
{quiz['question']}

🎁 **Reward:** 100 💎 for correct answer

Choose your answer:
"""
    
    keyboard = []
    for i, option in enumerate(quiz['options']):
        keyboard.append([InlineKeyboardButton(f"{chr(65+i)}) {option}", callback_data=f"quiz_answer_{i}")])
    
    keyboard.append([InlineKeyboardButton("◀️ Back to Menu", callback_data="main_menu")])
    
    await query.edit_message_text(
        quiz_text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown'
    )

# Handle quiz answers
async def handle_quiz_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id
    answer_idx = int(query.data.split('_')[2])
    
    quiz = context.user_data.get('current_quiz')
    if not quiz:
        await query.edit_message_text("Quiz expired! Start a new one.")
        return
    
    if answer_idx == quiz['correct']:
        user_profiles[user_id]['points'] = user_profiles.get(user_id, {}).get('points', 100) + 100
        result_text = f"""
✅ **CORRECT!** 🎉

**Answer:** {quiz['options'][quiz['correct']]}

📚 **Explanation:**
{quiz['explanation']}

💰 **Reward:** +100 💎
📊 **New Balance:** {user_profiles[user_id]['points']} 💎
"""
    else:
        result_text = f"""
❌ **Not quite right!**

**Correct answer:** {quiz['options'][quiz['correct']]}

📚 **Explanation:**
{quiz['explanation']}

💡 **Tip:** Read our blog to learn more!
🔗 [Visit Blog]({BLOG_URL})
"""
    
    keyboard = [
        [InlineKeyboardButton("🎲 Next Question", callback_data="quiz_main")],
        [InlineKeyboardButton("📚 Read Blog", url=BLOG_URL)],
        [InlineKeyboardButton("◀️ Back to Menu", callback_data="main_menu")]
    ]
    
    await query.edit_message_text(
        result_text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown',
        disable_web_page_preview=True
    )

# Market insights
async def market_insights(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    
    insights = generate_market_insights()
    
    insights_text = f"""
╔══════════════════════════════╗
║    📈 **MARKET INSIGHTS**     ║
╚══════════════════════════════╝

📊 **Current Market Status:**
• BTC/USD: {insights['btc']}
• ETH/USD: {insights['eth']}
• BNB/USD: {insights['bnb']}

━━━━━━━━━━━━━━━━━━━━━━━━━
🎯 **Today's Top Picks:**
{insights['top_picks']}

━━━━━━━━━━━━━━━━━━━━━━━━━
📊 **Fear & Greed Index:**
{insights['fear_greed']} - {insights['fear_emoji']}

📅 **Economic Calendar:**
• 08:30 AM - CPI Data
• 10:00 AM - FOMC Speech
• 02:30 PM - Oil Inventories

🔗 **Full Analysis:** [Read on Blog]({BLOG_URL}/market-analysis)
"""
    
    keyboard = [
        [InlineKeyboardButton("🔄 Refresh", callback_data="market_insights")],
        [InlineKeyboardButton("📰 Crypto News", url=BLOG_URL),
         InlineKeyboardButton("📊 Technical Analysis", url=f"{BLOG_URL}/technical")],
        [InlineKeyboardButton("◀️ Back to Menu", callback_data="main_menu")]
    ]
    
    await query.edit_message_text(
        insights_text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown',
        disable_web_page_preview=True
    )

# Check balance
async def check_balance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    
    if update.callback_query:
        query = update.callback_query
        message_func = query.edit_message_text
    else:
        message_func = update.message.reply_text
    
    balance_text = f"""
╔══════════════════════════════╗
║      💰 **YOUR BALANCE**      ║
╚══════════════════════════════╝

📊 **Current Points:** {user_profiles.get(user_id, {}).get('points', 100)} 💎
🏆 **Level:** {calculate_level(user_profiles.get(user_id, {}).get('points', 100))}
🔥 **Badges:** {', '.join(user_profiles.get(user_id, {}).get('badges', ['🆕 Newbie']))}

━━━━━━━━━━━━━━━━━━━━━━━━━
🎯 **Ways to Earn:**
• Daily Bonus: +50-200 💎
• Quiz: +100 💎 per correct
• Invite Friends: +500 💎
• Read Blog: +50 💎 per article

━━━━━━━━━━━━━━━━━━━━━━━━━
🔗 **Visit our blog to earn more!**
[BLOG]({BLOG_URL})
"""
    
    keyboard = [
        [InlineKeyboardButton("🎮 Take Quiz", callback_data="quiz_main"),
         InlineKeyboardButton("🎁 Daily Bonus", callback_data="daily_bonus")],
        [InlineKeyboardButton("📚 Read Blog", url=BLOG_URL)],
        [InlineKeyboardButton("◀️ Back to Menu", callback_data="main_menu")]
    ]
    
    if update.callback_query:
        await message_func(
            balance_text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode='Markdown',
            disable_web_page_preview=True
        )
    else:
        await message_func(
            balance_text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode='Markdown',
            disable_web_page_preview=True
        )

# Helper functions
def calculate_level(points: int) -> str:
    if points < 500:
        return "🥚 Beginner"
    elif points < 2000:
        return "🐣 Intermediate"
    elif points < 5000:
        return "🦅 Advanced"
    else:
        return "🐋 Whale"

def generate_live_signal() -> Dict:
    pairs = ["BTC/USDT", "ETH/USDT", "BNB/USDT", "SOL/USDT", "ADA/USDT"]
    types = ["LONG 📈", "SHORT 📉"]
    analyses = [
        "Strong support with bullish divergence on RSI. Volume increasing.",
        "Breakout above resistance with high volume. Momentum strong.",
        "Oversold conditions with bullish divergence. Reversal expected.",
        "Consolidation ending. Watch for breakout with volume confirmation."
    ]
    
    return {
        "time": datetime.now().strftime("%H:%M UTC"),
        "pair": random.choice(pairs),
        "type": random.choice(types),
        "entry": f"${random.randint(42000, 45000)} - ${random.randint(45100, 47000)}",
        "tp1": f"${random.randint(47100, 48000)}",
        "tp2": f"${random.randint(48100, 50000)}",
        "sl": f"${random.randint(41000, 41900)}",
        "confidence": random.randint(75, 95),
        "rr": round(random.uniform(1.5, 3.0), 1),
        "analysis": random.choice(analyses)
    }

def generate_market_insights() -> Dict:
    btc_status = random.choice(["Bullish 🟢", "Neutral 🟡", "Bearish 🔴"])
    eth_status = random.choice(["Bullish 🟢", "Neutral 🟡", "Bearish 🔴"])
    bnb_status = random.choice(["Bullish 🟢", "Neutral 🟡", "Bearish 🔴"])
    
    picks = [
        "• **BTC** - Accumulation at $45k",
        "• **ETH** - Breakout above $3k imminent",
        "• **SOL** - Strong support at $100",
        "• **MATIC** - Bullish pattern forming"
    ]
    
    fear_greed = random.randint(25, 75)
    if fear_greed < 30:
        fear_emoji = "😨 Extreme Fear"
    elif fear_greed < 45:
        fear_emoji = "😐 Fear"
    elif fear_greed < 55:
        fear_emoji = "😶 Neutral"
    elif fear_greed < 75:
        fear_emoji = "😊 Greed"
    else:
        fear_emoji = "🤑 Extreme Greed"
    
    return {
        "btc": btc_status,
        "eth": eth_status,
        "bnb": bnb_status,
        "top_picks": '\n'.join(random.sample(picks, 3)),
        "fear_greed": fear_greed,
        "fear_emoji": fear_emoji
    }

# Main button handler
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data
    
    await query.answer()
    
    # Route to appropriate handler
    if data == 'first_time':
        await handle_first_time(update, context)
    elif data == 'not_first_time':
        await handle_not_first_time(update, context)
    elif data == "main_menu":
        await show_main_menu(update, context)
    elif data == "signals_main":
        await signals_main(update, context)
    elif data == "bots_main":
        await bots_main(update, context)
    elif data.startswith("bot_"):
        bot_type = data.replace("bot_", "")
        await bot_details(update, context, bot_type)
    elif data == "learn_main":
        await learn_main(update, context)
    elif data == "quiz_main":
        await quiz_main(update, context)
    elif data.startswith("quiz_answer_"):
        await handle_quiz_answer(update, context)
    elif data == "market_insights":
        await market_insights(update, context)
    elif data == "check_balance":
        await check_balance(update, context)
    elif data == "vip_signals":
        await query.edit_message_text(
            f"💎 **VIP SIGNALS**\n\n"
            f"Get access to premium signals with 80%+ win rate!\n\n"
            f"👉 [Join VIP Channel]({SIGNALS_CHANNEL})\n"
            f"📚 [Read About Our Strategy]({BLOG_URL}/vip-signals)",
            parse_mode='Markdown',
            reply_markup=InlineKeyboardMarkup([[
                InlineKeyboardButton("◀️ Back", callback_data="signals_main")
            ]]),
            disable_web_page_preview=True
        )
    elif data == "daily_bonus":
        await handle_daily_bonus(update, context)
    elif data == "leaderboard":
        await show_leaderboard(update, context)
    elif data == "help":
        await show_help(update, context)

# Daily bonus handler
async def handle_daily_bonus(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id
    
    today = datetime.now().date()
    last_bonus = user_profiles[user_id].get('last_bonus')
    
    if last_bonus == today:
        await query.edit_message_text(
            "🎁 **Daily Bonus**\n\n"
            "❌ You've already claimed today's bonus!\n\n"
            "Come back tomorrow for more rewards!",
            reply_markup=InlineKeyboardMarkup([[
                InlineKeyboardButton("◀️ Back", callback_data="main_menu")
            ]]),
            parse_mode='Markdown'
        )
    else:
        bonus = random.randint(50, 200)
        user_profiles[user_id]['points'] = user_profiles[user_id].get('points', 100) + bonus
        user_profiles[user_id]['last_bonus'] = today
        
        await query.edit_message_text(
            f"🎁 **Daily Bonus**\n\n"
            f"✅ You claimed: +{bonus} 💎\n"
            f"💰 New Balance: {user_profiles[user_id]['points']} 💎\n\n"
            f"Come back tomorrow for more!",
            reply_markup=InlineKeyboardMarkup([[
                InlineKeyboardButton("◀️ Back", callback_data="main_menu")
            ]]),
            parse_mode='Markdown'
        )

# Leaderboard
async def show_leaderboard(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    
    sorted_users = sorted(user_profiles.items(), key=lambda x: x[1].get('points', 0), reverse=True)[:10]
    
    text = "🏆 **LEADERBOARD**\n\n"
    text += "Top 10 Traders:\n\n"
    
    for i, (uid, profile) in enumerate(sorted_users, 1):
        medal = {1: "🥇", 2: "🥈", 3: "🥉"}.get(i, f"{i}.")
        text += f"{medal} {profile['name']} - {profile.get('points', 0)} 💎\n"
    
    text += f"\n🔗 [Visit our blog]({BLOG_URL}) for more!"
    
    await query.edit_message_text(
        text,
        reply_markup=InlineKeyboardMarkup([[
            InlineKeyboardButton("◀️ Back", callback_data="main_menu")
        ]]),
        parse_mode='Markdown',
        disable_web_page_preview=True
    )

# Help
async def show_help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    
    help_text = f"""
ℹ️ **HELP & SUPPORT**

**Available Commands:**
• /start - Start the bot
• /menu - Show main menu
• /signal - Get trading signal
• /bots - View trading bots
• /learn - Educational content
• /quiz - Take a quiz
• /price [coin] - Check price
• /balance - Check your points

**Quick Links:**
• 📚 [Blog]({BLOG_URL})
• 📢 [Signals Channel]({SIGNALS_CHANNEL})
• 🤖 [Trading Bots]({BOTS_INFO})
• 👥 [Community]({COMMUNITY_GROUP})

**Need more help?**
Contact @SmartMoneyEng_Support
"""
    
    await query.edit_message_text(
        help_text,
        reply_markup=InlineKeyboardMarkup([[
            InlineKeyboardButton("◀️ Back", callback_data="main_menu")
        ]]),
        parse_mode='Markdown',
        disable_web_page_preview=True
    )

# Signal command
async def signal_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    signal = generate_live_signal()
    await update.message.reply_text(
        f"📊 **LIVE SIGNAL**\n\n"
        f"**Pair:** {signal['pair']}\n"
        f"**Type:** {signal['type']}\n"
        f"**Entry:** {signal['entry']}\n"
        f"**TP1:** {signal['tp1']}\n"
        f"**TP2:** {signal['tp2']}\n"
        f"**SL:** {signal['sl']}\n"
        f"**Confidence:** {signal['confidence']}%\n\n"
        f"📢 [Join Signals Channel]({SIGNALS_CHANNEL})",
        parse_mode='Markdown',
        disable_web_page_preview=True
    )

# Bots command
async def bots_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"🤖 **Trading Bots**\n\n"
        f"Check out our automated trading solutions:\n"
        f"• Scalping Bot - Fast profits\n"
        f"• Swing Bot - Medium-term\n"
        f"• Grid Bot - Steady returns\n"
        f"• AI Bot - Advanced trading\n\n"
        f"🔗 [View All Bots]({BOTS_INFO})",
        parse_mode='Markdown',
        reply_markup=InlineKeyboardMarkup([[
            InlineKeyboardButton("📊 View Details", callback_data="bots_main")
        ]]),
        disable_web_page_preview=True
    )

# Price command
async def price_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    coin = context.args[0].upper() if context.args else "BTC"
    
    prices = {
        "BTC": 45678,
        "ETH": 3234,
        "BNB": 412,
        "SOL": 105,
        "ADA": 0.45,
    }
    
    price = prices.get(coin, prices["BTC"])
    change = random.uniform(-5, 5)
    emoji = "📈" if change > 0 else "📉"
    
    await update.message.reply_text(
        f"💱 **{coin}/USDT**\n\n"
        f"Price: `${price:,.2f}`\n"
        f"24h: {change:+.2f}% {emoji}\n\n"
        f"📊 [Full Analysis]({BLOG_URL}/price/{coin.lower()})",
        parse_mode='Markdown',
        disable_web_page_preview=True
    )

# Learn command
async def learn_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    tip = random.choice(InteractiveContent.trading_tips)
    await update.message.reply_text(
        f"📚 **Trading Education**\n\n"
        f"{tip['tip']}\n"
        f"{tip['content']}\n\n"
        f"🔗 [Read More]({BLOG_URL})",
        parse_mode='Markdown',
        reply_markup=InlineKeyboardMarkup([[
            InlineKeyboardButton("📚 Full Blog", url=BLOG_URL),
            InlineKeyboardButton("📝 Take Quiz", callback_data="quiz_main")
        ]]),
        disable_web_page_preview=True
    )

# Quiz command
async def quiz_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Create a callback query-like response
    quiz = random.choice(InteractiveContent.quiz_questions)
    context.user_data['current_quiz'] = quiz
    
    keyboard = []
    for i, option in enumerate(quiz['options']):
        keyboard.append([InlineKeyboardButton(f"{chr(65+i)}) {option}", callback_data=f"quiz_answer_{i}")])
    
    await update.message.reply_text(
        f"🎮 **Trading Quiz**\n\n"
        f"**Question:** {quiz['question']}\n\n"
        f"**Reward:** 100 💎 for correct answer",
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown'
    )

# Handle text messages
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    user = update.effective_user
    
    responses = {
        'hello': f"Hello {user.first_name}! 👋 Use /start to begin!",
        'hi': f"Hi {user.first_name}! 🚀 Ready to trade?",
        'signal': "📊 Get signals with /signal",
        'bot': "🤖 Check bots with /bots",
        'price': "💰 Check price with /price [coin]",
        'learn': "📚 Learn with /learn",
        'blog': f"📖 Visit our blog: {BLOG_URL}",
    }
    
    for key, response in responses.items():
        if key in text:
            await update.message.reply_text(response)
            return
    
    await update.message.reply_text(
        f"Hi {user.first_name}! 👋\n"
        f"Use /start to see what I can do!"
    )

# Error handler
async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.error(f"Update {update} caused error {context.error}")
    try:
        if update and update.effective_message:
            await update.effective_message.reply_text(
                "😵 Oops! Something went wrong.\n"
                "Please try again or contact support."
            )
    except:
        pass

# Main function
def main():
    # Build application
    app = ApplicationBuilder().token(TOKEN).build()
    
    # Add handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("menu", show_main_menu))
    app.add_handler(CommandHandler("signal", signal_command))
    app.add_handler(CommandHandler("bots", bots_command))
    app.add_handler(CommandHandler("learn", learn_command))
    app.add_handler(CommandHandler("quiz", quiz_command))
    app.add_handler(CommandHandler("price", price_command))
    app.add_handler(CommandHandler("balance", check_balance))
    
    # Callback handler
    app.add_handler(CallbackQueryHandler(button_handler))
    
    # Message handler
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Error handler
    app.add_error_handler(error_handler)
    
    # Start bot
    print("╔══════════════════════════════╗")
    print("║   🚀 SMART MONEY ENGINE      ║")
    print("║      BOT IS RUNNING!         ║")
    print("╚══════════════════════════════╝")
    print(f"\n🤖 Bot started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("\n📊 Connected to blog:", BLOG_URL)
    print("📢 Connected to signals:", SIGNALS_CHANNEL)
    print("🤖 Connected to bots:", BOTS_INFO)
    print("\n⚡ Waiting for users...\n")
    
    app.run_polling(drop_pending_updates=True)

if __name__ == '__main__':
    main()