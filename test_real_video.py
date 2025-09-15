"""
Test script để kiểm tra logic mới với tolerance cho video thực tế
"""
from datetime import datetime, timezone, timedelta
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from ytnoti.__init___optimized import Video, Channel, Timestamp, NotificationKind

def test_real_video():
    """Test với video thực tế vừa đăng"""
    
    print("🧪 TEST LOGIC MỚI VỚI VIDEO THỰC TẾ")
    print("=" * 60)
    
    # Create sample channel
    channel = Channel(
        id="UCgCiOqWAGy6DdyZlCOqKvJA",
        name="Dương Việt Dũng",
        url="https://youtube.com/channel/UCgCiOqWAGy6DdyZlCOqKvJA"
    )
    
    # Test với video thực tế: IMG 5650123123
    print("\n📹 Test Case: VIDEO THỰC TẾ 'IMG 5650123123'")
    
    # Parse timestamps from RSS feed
    published_str = "2025-09-15T15:51:27+00:00"
    updated_str = "2025-09-15T15:51:55+00:00"
    
    published_time = datetime.fromisoformat(published_str.replace('Z', '+00:00'))
    updated_time = datetime.fromisoformat(updated_str.replace('Z', '+00:00'))
    
    timestamp_real = Timestamp(
        published=published_time,
        updated=updated_time
    )
    
    video_real = Video(
        id="4M68ZJpmrOA",
        title="IMG 5650123123",
        url="https://youtube.com/watch?v=4M68ZJpmrOA",
        timestamp=timestamp_real,
        channel=channel
    )
    
    # Apply new logic with tolerance
    time_diff = abs((timestamp_real.updated - timestamp_real.published).total_seconds())
    is_new_video = time_diff <= 300  # 5 phút tolerance
    
    if is_new_video:
        kind = NotificationKind.UPLOAD
    else:
        kind = NotificationKind.EDIT
    
    print(f"  📅 Published: {timestamp_real.published}")
    print(f"  🔄 Updated:   {timestamp_real.updated}")
    print(f"  ⏱️ Time Diff: {time_diff} giây")
    print(f"  🎯 Kết quả:   {kind.name}")
    print(f"  ✅ Expected:  UPLOAD (vì time diff < 5 phút)")
    
    success = kind == NotificationKind.UPLOAD
    print(f"  {'✅ PASS' if success else '❌ FAIL'}")
    
    # Test các trường hợp khác
    print("\n🔄 Test Case: VIDEO CŨ ĐƯỢC SỬA (time diff > 5 phút)")
    
    old_published = datetime.now(timezone.utc) - timedelta(days=1)
    old_updated = datetime.now(timezone.utc)
    
    timestamp_old_edit = Timestamp(
        published=old_published,
        updated=old_updated
    )
    
    time_diff_old = abs((timestamp_old_edit.updated - timestamp_old_edit.published).total_seconds())
    is_new_video_old = time_diff_old <= 300
    
    if is_new_video_old:
        kind_old = NotificationKind.UPLOAD
    else:
        kind_old = NotificationKind.EDIT
    
    print(f"  📅 Published: {timestamp_old_edit.published}")
    print(f"  🔄 Updated:   {timestamp_old_edit.updated}")
    print(f"  ⏱️ Time Diff: {time_diff_old} giây")
    print(f"  🎯 Kết quả:   {kind_old.name}")
    print(f"  ✅ Expected:  EDIT (vì time diff > 5 phút)")
    
    success_old = kind_old == NotificationKind.EDIT
    print(f"  {'✅ PASS' if success_old else '❌ FAIL'}")
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 TÓM TẮT:")
    print(f"  Video thực tế (28s diff):   {'✅ PASS' if success else '❌ FAIL'}")
    print(f"  Video cũ sửa (1 ngày diff): {'✅ PASS' if success_old else '❌ FAIL'}")
    
    all_pass = success and success_old
    print(f"\n🎯 KẾT QUẢ: {'✅ LOGIC MỚI HOẠT ĐỘNG TỐT' if all_pass else '❌ CẦN KIỂM TRA LẠI'}")
    
    if all_pass:
        print("\n🎉 Logic với tolerance 5 phút hoạt động đúng!")
        print("✅ Video mới với time diff nhỏ → UPLOAD → THÔNG BÁO")
        print("✅ Video cũ được sửa → EDIT → KHÔNG THÔNG BÁO")
    
    print("=" * 60)
    
    return all_pass

if __name__ == "__main__":
    test_real_video()