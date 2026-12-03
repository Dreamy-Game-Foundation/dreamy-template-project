# Audio, feedback và pooling

### Audio

Bootstrap đăng ký audio service của Dreamy; GameInit phát nhạc key `core/music.main` sau khi scene được tải. Cấu hình Audio Library, key và mixer/profile theo game; dùng key cho music/SFX thay vì rải reference AudioClip trong gameplay. Settings nối preference vào audio service. Kiểm tra key thiếu, âm lượng, mute và hành vi pause/resume.

### Feedback

GameInstaller cần `FeedbackHost` prefab, tạo rig và đăng ký các service được host cung cấp. Trigger feedback sau kết quả thành công/thất bại từ service; feedback không quyết định có được mua/cấp thưởng hay không. Các sample Basic Feedback và DOTween Feedback nằm trong `_Feature/Dreamy Feedback/0.4.0`.

### Pooling

[LeanPoolService](../Assets/_Project/Scripts/Pooling/LeanPoolService.cs) là adapter của project cho contract pool. Dùng cho object tạo/hủy thường xuyên như item danh sách, floating text, VFX và projectile.

Object spawn bằng pool phải despawn bằng cùng pool. Reset text/icon/trạng thái khi reuse; gỡ event và dừng async/tween của lần dùng cũ. Không gọi Destroy cho object vẫn thuộc pool. Asset nguồn do Addressables tải phải sống đủ lâu cho các instance trong pool; chỉ release khi owner đã dọn pool.

[← Mục lục](../README.md)
