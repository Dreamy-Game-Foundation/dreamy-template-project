# Config, save và economy

| Loại dữ liệu | Nơi quản lý | Ví dụ |
| --- | --- | --- |
| Config tĩnh | DataConfig | Giá offer, stat, reward table, điểm ban đầu. |
| Trạng thái bền vững | Datasave / wallet | Score tốt nhất, tiến trình, tiền, entitlement. |
| Trạng thái phiên/UI | Service/presenter | Tab chọn, đang mua, loading, dữ liệu render. |
| Unity asset | Prefab, atlas, Addressables/Resources | Hình ảnh, audio, panel. |

### Economy 0.8 và Shop 0.3

Wallet vẫn có một owner trong GameInstaller, dùng save key `economy`. Schema mới là v4, giữ balances, entitlement và transaction IDs cũ; các collection receipt/inventory được khởi tạo khi load. Trước rollout, sao lưu save và kiểm chứng migration; client cũ không đọc được envelope v4 nên rollback ứng dụng cần chính sách dữ liệu tương ứng. Bộ test template kiểm tra migration từ v1 và chống grant lặp sau restart bằng file tạm riêng.

`GameInstaller.Recovery.cs` đăng ký hai popup thiếu Coin/Gem qua shared presenter factory và Addressables. Popup đóng trước khi chuyển đến offer trong Shop; trở về không tự mua, grant hoặc retry. Người chơi xác nhận lại thao tác. Resource không có route trả về PresentationUnavailable.

Shop giữ refresh của các reward holder trước khi wallet thay đổi và giải phóng sau icon flight; holder trừ cost và HUD Home tiếp tục tự refresh. Đóng/ẩn panel, cancellation và dispose đều phải giải phóng scope. Các thư mục sample `0.1.2`/`0.2.2` dưới `_Feature` giữ đường dẫn lịch sử và GUID; source tích hợp đã được cập nhật, không import thêm bản trùng script/asmdef.

### Layout và override của resource holder

CoinHolder/GemHolder kế thừa `ResourceUIHolder.prefab` trong sample đã import. Prefab nền mới dùng anchor/offset đặt trực tiếp cho Icon, DisplayName và Amount; không còn HorizontalLayoutGroup điều khiển các thành phần bên trong holder.

Khi nâng từ bản cũ, revert các override Rect con bị sót như anchor Y = 0, AnchoredPosition = 0 và SizeDelta.y = 0. Kiểm tra cả prefab variant, holder lồng trong EconomyHolder/Home/Shop và instance trong scene: override ở lớp ngoài vẫn có thể đè layout dù variant đã sửa. Giữ vị trí/kích thước root do host bố trí, các chỉnh sửa layout có chủ đích và binding icon/text/resource.

Đợt sửa ngày 2026-11-04 đã gỡ 218 override Rect cũ tại EconomyHolder, HomePanel, ShopPanel và UIPortraitSandbox. Kiểm tra lại 16 prefab và các holder trong scene cho thấy các Rect con kế thừa đúng layout nền, binding icon/text còn đầy đủ. Đây là kiểm tra asset qua Editor; chưa chạy lại PlayMode hay build sau lần sửa layout này.

### DataConfig

Config của template nằm tại [Assets/Resources/DataConfig](../Assets/Resources/DataConfig). Shop có catalog riêng trong [sample Shop](<../Assets/_Project/_Feature/Shop/Resources/DataConfig/shopCatalog.json>).

Để thêm bảng: tạo model theo mẫu [TemplateConfig](../Assets/_Project/Scripts/Config/TemplateConfig.cs), tạo JSON tương ứng, đăng ký trong `InstallConfigurationAsync` trước `InitializeAsync`, rồi truyền bảng đã tải vào service/presenter. Với `ResourcesJsonConfigSource`, key là đường dẫn tương đối trong Resources, không kèm `.json`. Kiểm tra ID trùng, giá âm và reference thiếu trước khi dùng dữ liệu. Không parse JSON trong panel hoặc ghi trạng thái người chơi vào config.

### Datasave và wallet

[TemplateSave](../Assets/_Project/Scripts/Save/TemplateSave.cs) chứa trạng thái Foundation Demo. [FoundationDemoRoot](../Assets/_Project/Scripts/Demo/FoundationDemoRoot.cs) minh họa luồng đọc, cập nhật và lưu dữ liệu.

- Lưu ID/key và dữ liệu thuần; tránh lưu reference `GameObject`, `Sprite` hoặc prefab.
- Thay đổi schema đã phát hành cần version/migration và kiểm tra dữ liệu cũ.
- Lưu sau giao dịch quan trọng; bootstrap cũng gọi SaveAll khi app pause/quit.
- Khi load thất bại, Demo vẫn tương tác nhưng khóa Save đến khi Load thành công; không tự xóa dữ liệu lỗi.
- Shop và resource holder dùng chung wallet do bootstrap tạo. Không dựng wallet riêng trong mỗi panel hoặc sửa tiền trực tiếp từ View.

Codec hiện dùng plain text trong Editor và XOR ở player. XOR chỉ che nội dung, không bảo đảm chống gian lận; giao dịch IAP và quyền sở hữu cần cơ chế xác thực phù hợp của game.

[← Mục lục](../README.md)
