# Ba luồng làm việc trên template

Đây là ví dụ chọn owner/tài liệu từ source hiện có, không phải kết quả chạy một phiên model mới. Chỉ đọc các trang cần cho bước đang làm; không nạp toàn bộ mục lục.

## Thêm panel nhiệm vụ

Yêu cầu ví dụ: “Thêm popup nhiệm vụ, hiển thị tiến độ và nút nhận thưởng”.

1. Dùng `dreamy-feature` tra capability `missions`/`quests` trong [catalog](../packages/catalog.json). Missions có source đã khảo sát nhưng chưa được cài trong template; đọc [API map](../packages/com.dreamy.feature.missions.md) và source đúng revision trước khi chọn integration. Không viết model mission thay thế chỉ vì chưa thấy nó trong manifest.
2. Khi package phù hợp đã được chọn, dùng `dreamy-ui` đọc [IHomeView](../../Assets/_Project/Scripts/Home/IHomeView.cs), [HomePanel](../../Assets/_Project/Scripts/Home/HomePanel.cs), [HomePresenter](../../Assets/_Project/Scripts/Home/HomePresenter.cs). View giữ binding/phát intent; Presenter đọc service và điều phối nhận thưởng; wallet/reward owner của package thực hiện transaction.
3. Nối installer/presenter factory theo [GameInstaller.Features](../../Assets/_Project/Scripts/Bootstrap/GameInstaller.Features.cs) và [GameInstaller.Presentation](../../Assets/_Project/Scripts/Bootstrap/GameInstaller.Presentation.cs). Asset, navigation và game-specific gateway thuộc project.
4. Kiểm close/reopen, Back, thao tác nhận thưởng lặp và cancel khi đóng popup theo phần thực sự thay đổi. Khi sửa prefab/layout, mở guide responsive để kiểm ảnh, safe area, nội dung dài và consumer bị ảnh hưởng.

Luật chia lớp và DI xem [convention](coding-conventions.md); khi chạm tác vụ chờ/cancel mới đọc thêm [lifecycle](lifecycle-and-async.md). Không bắt buộc đọc mọi skill config/save nếu không thay schema hoặc dữ liệu.

## Thêm config và dữ liệu người chơi

Yêu cầu ví dụ: “Thêm chỉ số năng lượng tối đa từ JSON và lưu năng lượng hiện tại”.

1. Dùng `dreamy-dataconfig` cho giá trị thiết kế: xem [TemplateConfig](../../Assets/_Project/Scripts/Config/TemplateConfig.cs), JSON trong [DataConfig](../../Assets/Resources/DataConfig) và `InstallConfigurationAsync` trong [GameInstaller.Foundation](../../Assets/_Project/Scripts/Bootstrap/GameInstaller.Foundation.cs). Đăng ký trước load và validate giá trị/ID tại boundary.
2. Dùng `dreamy-datasave` cho state mutable: xem [TemplateSave](../../Assets/_Project/Scripts/Save/TemplateSave.cs), save owner và migration đang dùng. Giá trị năng lượng hiện tại không ghi ngược vào config tĩnh.
3. Tra Economy/resource-recovery contract trước khi tự thêm đồng hồ hồi năng lượng hay wallet thứ hai. Service có quyền thay state, Presenter chỉ đọc/render và gửi intent.
4. Nếu đổi schema đã có dữ liệu: xác định version/migration, lần cài đầu và dữ liệu cũ; kiểm round-trip, failed write hoặc recovery theo rủi ro thực tế. Không tự cấp lại thưởng khi load thất bại.

Tác vụ chỉ thay số trong JSON không cần đi hết luồng save/migration nếu schema và owner không đổi.

## Tích hợp Daily Reward từ organization

Yêu cầu ví dụ: “Thêm nhận thưởng hằng ngày, dùng package Dreamy”.

1. `dreamy-feature` tìm capability `daily`/`daily-reward` trong [catalog](../packages/catalog.json), đối chiếu manifest/lock. Source có trong organization/sandbox không có nghĩa package đã được cài hoặc tương thích runtime với template.
2. Mở [Daily Reward API map](../packages/com.dreamy.feature.daily-reward.md) và [guide daily](optional-skills/system-daily-reward/GUIDE.md). Đối chiếu API config registration/install, time source, claim window, streak và transaction contract ở đúng commit. Không lấy chữ ký API từ ví dụ cũ.
3. Chọn host gateway/time policy và reward destination. Config định nghĩa lịch; saved state giữ claim/progress; wallet/service cấp thưởng. Project chỉ thêm glue/installer/UI cần thiết, không viết thêm hệ daily song song.
4. Kiểm duplicate claim, restart/retry và mốc ngày theo time policy đã chọn; UI close/cancel không tự rollback claim đã commit. Bật `dreamy-ui` khi cần popup, không tạo presenter thủ công ngoài factory.

**Hiện hoãn mọi thay đổi package:** các ví dụ trên dùng để tra cứu/lập integration; chưa tự cài/nâng/publish package hay thêm feature demo vào template. Khi yêu cầu cần package chưa cài, ghi dependency và phần cần làm tiếp rồi tiếp tục phần project không phụ thuộc nó.

## Khi chưa tìm thấy capability

Tra owner có sẵn → catalog → registry/repo organization đã truy cập được. Ghi kết quả là `unknown` nếu mạng/nguồn chưa đủ; chỉ ghi không có sau khi có đủ bằng chứng. Chọn extension/glue trước khi thiết kế hệ thống mới; ghi ngắn phần thiếu và lý do. Việc đọc guide hoặc có tên skill không chứng minh API tồn tại.

[Task routing](task-routing.md) · [Kiểm tra](../verification.md)
