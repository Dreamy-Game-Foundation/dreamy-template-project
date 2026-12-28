# Thêm feature và chuẩn bị build

### Quy trình thêm feature

1. Chọn owner của config, save, service và View; kiểm tra package đã có khả năng cần dùng chưa.
2. Tạo script/asmdef trong project hoặc import sample phù hợp, giữ dependency một chiều.
3. Đăng ký config trước bước khởi tạo; nối service qua installer và theo dõi cleanup.
4. Với UI, tạo View/Presenter, đăng ký factory, cấu hình prefab/Addressables và navigation.
5. Thêm audio/feedback, pooling hoặc atlas nếu feature cần.
6. Kiểm tra lỗi và vòng đời: mở/đóng lặp, async bị hủy, dữ liệu thiếu, load/save lỗi và bấm liên tiếp.

### Baseline mobile và build

- Có [Android Development](<../Assets/Settings/Build Profiles/Android Development.asset>) và [Android Release](<../Assets/Settings/Build Profiles/Android Release.asset>) trong Build Profiles. Chọn profile phù hợp rồi kiểm tra setting nền tảng thực tế.
- Danh sách build chung gồm BootstrapScene ở vị trí đầu tiên, sau đó đến MainScene.
- Giữ mục tiêu 60 FPS theo GameInit, kiểm tra URP/quality, portrait/layout, safe area và EventSystem trên tỷ lệ màn hình mục tiêu.
- Kiểm tra IL2CPP/ARM64, identifier, version, signing và symbol theo nền tảng/game.
- Build Addressables đúng target/profile; thử trên player, không chỉ Use Asset Database trong Editor.
- Kiểm tra memory của texture/atlas/audio, kích thước bundle, GC, pool và frame time trên thiết bị.
- **Chặn phát hành khi còn billing giả lập.** Nếu host chưa đăng ký gateway khác, [PurchaseWithBillingAsync](../Assets/_Project/Scripts/Bootstrap/GameInstaller.Features.cs) trả thành công với ID `simulated-iap-*` cho yêu cầu chưa huỷ, kể cả trong Release. Wallet có thể lưu thưởng. Tách gateway demo khỏi Release và xác thực giao dịch trước khi cấp hàng.

Sự hiện diện của profile/sample không phải bằng chứng build Android/iOS hay kiểm tra thiết bị đã thành công. Ghi lại kết quả build và smoke test của chính phiên bản sắp phát hành.

### Dung lượng APK Android ngày 28/12/2026

Dùng Unity 6000.4.12f1, IL2CPP, ARM64 và LZ4HC. Hai bản đối chứng tắt Development Build và Script Debugging, xuất APK để so với bản Development đã lưu. Profile Android Release của team vẫn xuất AAB.

| Thành phần trong APK (MiB) | Development trước P2 | Tắt debug trước P2 | Tắt debug sau P2 |
| --- | ---: | ---: | ---: |
| Toàn bộ APK | 113.86 | 52.13 | 52.08 |
| libil2cpp.so | 79.18 | 24.40 | 24.40 |
| libunity.so | 14.72 | 9.67 | 9.67 |
| Metadata IL2CPP | 4.12 | 3.70 | 3.69 |
| Addressables | 0.89 | 0.89 | 0.89 |

Chênh lệch giữa hai cấu hình trước P2 là 61.73 MiB, trong đó riêng `libil2cpp.so` chiếm 54.78 MiB. Cùng cấu hình tắt debug, P2 giảm thêm 0.04 MiB. Dùng bản Development để gỡ lỗi, dùng cấu hình tắt debug khi theo dõi dung lượng.

Số liệu là dung lượng nén của từng entry trong APK. Xem [kết quả đo và phạm vi kiểm tra](evidence/android-p2-2026-12-28.json). Dung lượng cài đặt trên thiết bị và dung lượng tải qua cửa hàng cần đo riêng.

[← Mục lục](../README.md)
