"""
Bot Telegram thông báo video YouTube mới sử dụng ytnoti
OPTIMIZED VERSION - Tối ưu hóa tốc độ và múi giờ Việt Nam
"""
import asyncio
import logging
import os
import pathlib
from datetime import datetime, timezone, timedelta

import httpx
from dotenv import load_dotenv
from pyngrok import ngrok
from telegram import Bot

# Import optimized version
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

# Import optimized notifier with VN timezone support
from ytnoti.__init___optimized import AsyncYouTubeNotifier, Video
from bot_config import (
    BotOptimization, 
    TimezoneConfig, 
    TelegramConfig, 
    print_optimization_info
)

# Load environment variables
import pathlib
env_path = pathlib.Path(__file__).parent / '.env'
load_dotenv(env_path)

# Configuration
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
NGROK_AUTH_TOKEN = os.getenv("NGROK_AUTH_TOKEN")
YOUTUBE_CHANNEL_IDS = os.getenv("YOUTUBE_CHANNEL_IDS", "").split(",")
SERVER_HOST = os.getenv("SERVER_HOST", "0.0.0.0")
SERVER_PORT = int(os.getenv("SERVER_PORT", "8000"))

# Vietnam timezone
VN_TIMEZONE = timezone(timedelta(hours=TimezoneConfig.VN_TIMEZONE_OFFSET))

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


class YouTubeTelegramBot:
    def __init__(self):
        """Initialize the YouTube Telegram bot."""
        if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
            raise ValueError("TELEGRAM_BOT_TOKEN và TELEGRAM_CHAT_ID phải được đặt trong file .env")
        
        if not NGROK_AUTH_TOKEN:
            raise ValueError("NGROK_AUTH_TOKEN phải được đặt trong file .env")
            
        if not YOUTUBE_CHANNEL_IDS or YOUTUBE_CHANNEL_IDS == [""]:
            raise ValueError("YOUTUBE_CHANNEL_IDS phải được đặt trong file .env")
        
        self.telegram_bot = Bot(token=TELEGRAM_BOT_TOKEN)
        self.chat_id = TELEGRAM_CHAT_ID
        self.channel_ids = [cid.strip() for cid in YOUTUBE_CHANNEL_IDS if cid.strip()]
        
        # Setup ngrok
        ngrok.set_auth_token(NGROK_AUTH_TOKEN)
        
        # Initialize optimized YouTube notifier with VN timezone support
        # OPTIMIZATION: Use config values for better performance
        self.notifier = AsyncYouTubeNotifier(
            reregister_interval=BotOptimization.REREGISTER_INTERVAL,
            http_timeout=BotOptimization.HTTP_TIMEOUT,
        )
        self._setup_listeners()
        
        logger.info(f"Bot initialized. Sẽ theo dõi {len(self.channel_ids)} kênh YouTube")
        
        # Print optimization info
        print_optimization_info()

    def _setup_listeners(self):
        """Setup các listener cho YouTube notifications."""
        
        @self.notifier.upload()
        async def on_video_upload(video: Video):
            """Được gọi khi có video mới được upload."""
            await self._send_upload_notification(video)
        
        # Loại bỏ listener cho video edit để chỉ thông báo video mới đăng
        # @self.notifier.edit()
        # async def on_video_edit(video: Video):
        #     """Được gọi khi video được chỉnh sửa."""
        #     await self._send_edit_notification(video)

    async def _send_upload_notification(self, video: Video):
        """Gửi thông báo video upload mới qua Telegram."""
        try:
            logger.info(f"📹 PROCESSING UPLOAD: {video.title} (ID: {video.id})")
            
            # Escape special characters for Markdown
            def escape_markdown(text):
                """Escape special Markdown characters."""
                special_chars = ['_', '*', '[', ']', '(', ')', '~', '`', '>', '#', '+', '-', '=', '|', '{', '}', '.', '!']
                for char in special_chars:
                    text = text.replace(char, f'\\{char}')
                return text
            
            # Format message with escaped text
            safe_title = escape_markdown(video.title)
            safe_channel_name = escape_markdown(video.channel.name)
            safe_url = escape_markdown(video.url)
            
            message = f"""
🎬 *VIDEO MỚI ĐƯỢC ĐĂNG TẢI\\!*

📺 *Kênh:* {safe_channel_name}
🎭 *Tiêu đề:* {safe_title}
🔗 *Link:* {safe_url}
                📅 *Thời gian:* {video.timestamp.published.strftime(TimezoneConfig.DATE_FORMAT)} \\({TimezoneConfig.TIMEZONE_LABEL}\\)👆 Click vào link để xem ngay\\!
            """.strip()
            
            await self.telegram_bot.send_message(
                chat_id=self.chat_id,
                text=message,
                parse_mode='MarkdownV2',
                disable_web_page_preview=False
            )
            
            logger.info(f"✅ Đã gửi thông báo upload: {video.title}")
            
        except Exception as e:
            logger.error(f"❌ Lỗi khi gửi thông báo upload: {e}")
            # Fallback: gửi tin nhắn đơn giản không có Markdown
            try:
                simple_message = f"""
🎬 VIDEO MỚI ĐƯỢC ĐĂNG TẢI!

📺 Kênh: {video.channel.name}
🎭 Tiêu đề: {video.title}
🔗 Link: {video.url}
📅 Thời gian: {video.timestamp.published.strftime(TimezoneConfig.DATE_FORMAT)} ({TimezoneConfig.TIMEZONE_LABEL})

👆 Click vào link để xem ngay!
                """.strip()
                
                await self.telegram_bot.send_message(
                    chat_id=self.chat_id,
                    text=simple_message,
                    disable_web_page_preview=False
                )
                
                logger.info(f"✅ Đã gửi thông báo upload (fallback): {video.title}")
                
            except Exception as fallback_error:
                logger.error(f"❌ Lỗi khi gửi thông báo fallback: {fallback_error}")

    async def _send_startup_message(self):
        """Gửi thông báo bot đã khởi động."""
        try:
            channel_list = "\n".join([f"• {cid}" for cid in self.channel_ids])
            message = f"""
🤖 **YOUTUBE TELEGRAM BOT ĐÃ KHỞI ĐỘNG**

🔔 Đang theo dõi {len(self.channel_ids)} kênh:
{channel_list}

📡 Bot sẽ thông báo ngay khi:
• Có video mới được đăng tải

⚡ **TÍNH NĂNG MỚI:**
• ⏱️ Tối ưu hóa tốc độ check (1 giờ thay vì 24 giờ)
• 🌏 Múi giờ Việt Nam (UTC+7)
• 🚀 HTTP timeout 3s cho phản hồi nhanh hơn
• 🎯 Chỉ thông báo video mới đăng, không thông báo video sửa

⏰ Thời gian khởi động: {datetime.now(VN_TIMEZONE).strftime(TimezoneConfig.DATE_FORMAT)} ({TimezoneConfig.TIMEZONE_LABEL})
            """.strip()
            
            await self.telegram_bot.send_message(
                chat_id=self.chat_id,
                text=message,
                parse_mode='Markdown'
            )
            
            logger.info("✅ Đã gửi thông báo khởi động bot")
            
        except Exception as e:
            logger.error(f"❌ Lỗi khi gửi thông báo khởi động: {e}")

    async def start(self):
        """Khởi động bot."""
        try:
            # Test Telegram connection
            bot_info = await self.telegram_bot.get_me()
            logger.info(f"🤖 Kết nối Telegram thành công: @{bot_info.username}")
            
            # Send startup notification
            await self._send_startup_message()
            
            # Subscribe to YouTube channels
            for channel_id in self.channel_ids:
                try:
                    await self.notifier.subscribe(channel_id)
                    logger.info(f"✅ Đã đăng ký theo dõi kênh: {channel_id}")
                except Exception as e:
                    logger.error(f"❌ Lỗi khi đăng ký kênh {channel_id}: {e}")
            
            # Start the notifier server
            logger.info(f"🚀 Khởi động server trên {SERVER_HOST}:{SERVER_PORT}")
            await self.notifier.run(host=SERVER_HOST, port=SERVER_PORT)
            
        except Exception as e:
            logger.error(f"❌ Lỗi khởi động bot: {e}")
            raise

    async def stop(self):
        """Dừng bot."""
        try:
            await self.telegram_bot.send_message(
                chat_id=self.chat_id,
                text="🛑 YouTube Telegram Bot đã dừng hoạt động."
            )
            logger.info("🛑 Bot đã dừng")
        except:
            pass


async def main():
    """Main function."""
    bot = None
    try:
        # Create and start bot
        bot = YouTubeTelegramBot()
        await bot.start()
        
    except KeyboardInterrupt:
        logger.info("🔴 Nhận tín hiệu dừng từ người dùng")
    except Exception as e:
        logger.error(f"❌ Lỗi nghiêm trọng: {e}")
    finally:
        if bot:
            await bot.stop()


if __name__ == "__main__":
    # Run the bot
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🔴 Đã dừng bot.")