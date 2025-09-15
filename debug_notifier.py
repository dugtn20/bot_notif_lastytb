"""
Bot debug với logging chi tiết để track YouTube notifications
"""
import asyncio
import logging
import os
import pathlib
from datetime import datetime

from dotenv import load_dotenv
from pyngrok import ngrok

from ytnoti import AsyncYouTubeNotifier, Video

# Load environment variables
env_path = pathlib.Path(__file__).parent / '.env'
load_dotenv(env_path)

# Configuration
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID") 
NGROK_AUTH_TOKEN = os.getenv("NGROK_AUTH_TOKEN")
YOUTUBE_CHANNEL_IDS = os.getenv("YOUTUBE_CHANNEL_IDS", "").split(",")
SERVER_HOST = os.getenv("SERVER_HOST", "0.0.0.0")
SERVER_PORT = int(os.getenv("SERVER_PORT", "8000"))

# Setup detailed logging
logging.basicConfig(
    level=logging.DEBUG,  # Chi tiết hơn
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

class DebugYouTubeNotifier:
    def __init__(self):
        """Initialize debug notifier."""
        ngrok.set_auth_token(NGROK_AUTH_TOKEN)
        
        self.notifier = AsyncYouTubeNotifier()
        self.channel_ids = [cid.strip() for cid in YOUTUBE_CHANNEL_IDS if cid.strip()]
        
        # Setup listeners với logging chi tiết
        @self.notifier.upload()
        async def on_video_upload(video: Video):
            logger.info(f"🎬 UPLOAD DETECTED: {video.title}")
            logger.info(f"📺 Channel: {video.channel.name}")
            logger.info(f"🆔 Video ID: {video.id}")
            logger.info(f"🔗 URL: {video.url}")
            logger.info(f"📅 Published: {video.timestamp.published}")
            logger.info(f"🔄 Updated: {video.timestamp.updated}")
            print(f"\n🎉 NEW VIDEO UPLOAD: {video.title}")
            print(f"🔗 URL: {video.url}")
        
        @self.notifier.edit()
        async def on_video_edit(video: Video):
            logger.info(f"✏️ EDIT DETECTED: {video.title}")
            logger.info(f"📺 Channel: {video.channel.name}")
            logger.info(f"🆔 Video ID: {video.id}")
            logger.info(f"📅 Published: {video.timestamp.published}")
            logger.info(f"🔄 Updated: {video.timestamp.updated}")
            print(f"\n✏️ VIDEO EDIT: {video.title}")
            print(f"🔗 URL: {video.url}")

        @self.notifier.any()
        async def on_any_notification(video: Video):
            logger.info(f"📡 ANY NOTIFICATION: {video.title}")
            print(f"\n📡 ANY NOTIFICATION: {video.title}")

    async def start(self):
        """Start debug notifier."""
        try:
            logger.info("🚀 Starting debug YouTube notifier...")
            print("🚀 Debug mode - sẽ log chi tiết mọi thông báo từ YouTube")
            print("📺 Đang theo dõi kênh:", self.channel_ids)
            
            # Subscribe to channels
            for channel_id in self.channel_ids:
                await self.notifier.subscribe(channel_id)
                logger.info(f"✅ Subscribed to: {channel_id}")
                print(f"✅ Đã đăng ký theo dõi: {channel_id}")
            
            print(f"🌐 Server sẽ chạy trên {SERVER_HOST}:{SERVER_PORT}")
            print("📡 Chờ thông báo từ YouTube... (Ctrl+C để dừng)")
            
            # Start server
            await self.notifier.run(host=SERVER_HOST, port=SERVER_PORT)
            
        except KeyboardInterrupt:
            logger.info("🔴 Dừng bởi người dùng")
            print("\n🔴 Đã dừng debug notifier")
        except Exception as e:
            logger.error(f"❌ Lỗi: {e}")
            print(f"❌ Lỗi: {e}")

async def main():
    """Main function."""
    debug_notifier = DebugYouTubeNotifier()
    await debug_notifier.start()

if __name__ == "__main__":
    asyncio.run(main())