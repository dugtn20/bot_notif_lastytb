"""
Test với đường dẫn tuyệt đối tới file .env
"""
import os
from dotenv import load_dotenv

# Load với đường dẫn tuyệt đối
env_path = r'G:\Tool_Check_YTB\ytnoti\.env'
print(f"📄 Loading .env from: {env_path}")
print(f"📄 File exists: {os.path.exists(env_path)}")

# Load environment variables với đường dẫn tuyệt đối
load_dotenv(env_path)

print("\n🔍 Kiểm tra biến môi trường sau khi load:")
print(f"TELEGRAM_BOT_TOKEN: '{os.getenv('TELEGRAM_BOT_TOKEN')}'")
print(f"TELEGRAM_CHAT_ID: '{os.getenv('TELEGRAM_CHAT_ID')}'")
print(f"NGROK_AUTH_TOKEN: '{os.getenv('NGROK_AUTH_TOKEN')}'")
print(f"YOUTUBE_CHANNEL_IDS: '{os.getenv('YOUTUBE_CHANNEL_IDS')}'")

# Thử với force reload
print("\n🔄 Force reload...")
load_dotenv(env_path, override=True)

print("\n🔍 Kiểm tra lại sau force reload:")
print(f"TELEGRAM_BOT_TOKEN: '{os.getenv('TELEGRAM_BOT_TOKEN')}'")
print(f"TELEGRAM_CHAT_ID: '{os.getenv('TELEGRAM_CHAT_ID')}'")
print(f"NGROK_AUTH_TOKEN: '{os.getenv('NGROK_AUTH_TOKEN')}'")
print(f"YOUTUBE_CHANNEL_IDS: '{os.getenv('YOUTUBE_CHANNEL_IDS')}'")