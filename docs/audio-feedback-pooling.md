# Audio, feedback và pooling

### Audio

Bootstrap đăng ký audio service của Dreamy; GameInit phát nhạc key `core/music.main` sau khi scene được tải. Cấu hình Audio Library, key và mixer/profile theo game; dùng key cho music/SFX thay vì rải reference AudioClip trong gameplay. Settings nối preference vào audio service. Kiểm tra key thiếu, âm lượng, mute và hành vi pause/resume.

### Feedback

GameInstaller cần `FeedbackHost` prefab, tạo rig và đăng ký các service được host cung cấp. Trigger feedback sau kết quả thành công/thất bại từ service; feedback không quyết định có được mua/cấp thưởng hay không. Các sample Basic Feedback và DOTween Feedback nằm trong `_Feature/Dreamy Feedback/0.4.0`.

### Pooling

[GameInstaller](../Assets/_Project/Scripts/Bootstrap/GameInstaller.Foundation.cs) tạo một `UnityPoolService` từ Dreamy Core 1.3.0. Installer đăng ký `IPoolService` và `ILeasePool` trên cùng instance và dispose một lần khi shutdown. Inject interface vào consumer. Dùng `IPoolService.Spawn` và `Despawn` cho lệnh đồng bộ. Với callback chạy muộn, gọi `ILeasePool.TryRent`, giữ bản sao lease của từng lượt và gọi `TryReturn()`. Dùng `beforeEnable` khi cần bind trước OnEnable.

Component trên root prefab có thể kế thừa [PooledBehaviour](../Assets/_Project/Scripts/Pooling/PooledBehaviour.cs) hoặc triển khai `IPoolCallbacks`. Khi nâng cấp, đổi component chỉ dùng `Lean.Pool.IPoolable` sang contract mới. Dùng cho object tạo/hủy thường xuyên như item danh sách, floating text, VFX và projectile.

Object spawn bằng pool phải despawn bằng cùng pool. Reset text/icon/trạng thái khi reuse; gỡ event và dừng async/tween của lần dùng cũ. Không gọi Destroy cho object vẫn thuộc pool. Asset nguồn do Addressables tải phải sống đủ lâu cho các instance trong pool; chỉ release khi owner đã dọn pool.

[← Mục lục](../README.md)
