"""
Script để test RSS feed trực tiếp từ YouTube
"""
import asyncio
import httpx
import xmltodict
from datetime import datetime

async def check_youtube_feed():
    """Kiểm tra RSS feed của kênh YouTube"""
    channel_id = "UCgCiOqWAGy6DdyZlCOqKvJA"
    feed_url = f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}"
    
    print(f"🔍 Kiểm tra RSS feed: {feed_url}")
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(feed_url)
            print(f"📡 Response status: {response.status_code}")
            
            if response.status_code == 200:
                # Parse XML
                data = xmltodict.parse(response.text)
                feed = data.get('feed', {})
                
                print(f"📺 Kênh: {feed.get('title', 'N/A')}")
                print(f"🔄 Cập nhật: {feed.get('updated', 'N/A')}")
                
                # Lấy entries (videos)
                entries = feed.get('entry', [])
                if not isinstance(entries, list):
                    entries = [entries] if entries else []
                
                print(f"\n📹 Có {len(entries)} video gần đây:")
                
                for i, entry in enumerate(entries[:5], 1):  # Chỉ hiện 5 video đầu
                    title = entry.get('title', 'N/A')
                    video_id = entry.get('yt:videoId', 'N/A')
                    published = entry.get('published', 'N/A')
                    updated = entry.get('updated', 'N/A')
                    
                    print(f"\n{i}. 🎬 {title}")
                    print(f"   📺 Video ID: {video_id}")
                    print(f"   📅 Đăng: {published}")
                    print(f"   🔄 Sửa: {updated}")
                    print(f"   🔗 Link: https://youtube.com/watch?v={video_id}")
                    
                    # Kiểm tra xem đây có phải Shorts không
                    if video_id != 'N/A':
                        shorts_url = f"https://youtube.com/shorts/{video_id}"
                        print(f"   🩳 Shorts link: {shorts_url}")
                
            else:
                print(f"❌ Lỗi: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Exception: {e}")

if __name__ == "__main__":
    asyncio.run(check_youtube_feed())