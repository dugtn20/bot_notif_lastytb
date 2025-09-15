"""
Debug script để kiểm tra biến môi trường
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("🔍 Kiểm tra biến môi trường:")
print(f"TELEGRAM_BOT_TOKEN: '{os.getenv('TELEGRAM_BOT_TOKEN')}'")
print(f"TELEGRAM_CHAT_ID: '{os.getenv('TELEGRAM_CHAT_ID')}'")
print(f"NGROK_AUTH_TOKEN: '{os.getenv('NGROK_AUTH_TOKEN')}'")
print(f"YOUTUBE_CHANNEL_IDS: '{os.getenv('YOUTUBE_CHANNEL_IDS')}'")

print("\n📁 Working directory:", os.getcwd())
print("📄 File .env exists:", os.path.exists('.env'))

if os.path.exists('.env'):
    print("\n📖 Nội dung file .env:")
    with open('.env', 'r', encoding='utf-8') as f:
        content = f.read()
        print(content)