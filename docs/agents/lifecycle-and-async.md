# Lifecycle và async

Đọc khi tác vụ thay đổi UniTask/coroutine/callback, subscription, panel, pool, tween hoặc asset lifetime. Giữ business owner tại [coding convention](coding-conventions.md).

## Chọn lifetime

| Công việc | Owner và điểm kết thúc |
| --- | --- |
| Theo GameObject | Hủy khi destroy; dùng OnEnable/OnDisable nếu chỉ cần hoạt động khi enabled |
| Một lần mở panel | Token/generation theo lần mở; hủy và gỡ event khi đóng, kể cả View cache |
| Service/preload dùng chung | Theo service/app; một consumer hủy không tự hủy kết quả của các consumer khác |
| Object trong pool | Reset subscription, state và tác vụ khi despawn; cấp lại context khi rent |

Awake/Start khởi tạo theo dependency timing; OnEnable/OnDisable quản lý active listener; OnDestroy/Dispose xử lý lifetime dài hơn. Kiểm tra thứ tự hiện có trước khi chuyển hook hoặc service registration.

## UniTask, lỗi và kết quả muộn

- Dùng UniTask theo API đang cài; truyền token từ đúng owner. Owner/token ngắn hơn consumer không được vô tình hủy công việc dùng chung.
- Cancellation do owner kết thúc là luồng dự kiến; exception thật phải được propagate/log có ngữ cảnh. Không nuốt lỗi bằng default/fallback không được chọn trước.
- Sau await/callback, kiểm owner/request generation trước khi thay đổi Unity object hoặc bind vào View vừa mở lại. Chặn request trùng/reentrant ở boundary phù hợp.
- `async void` chỉ dùng ở callback signature bắt buộc và có đường xử lý lỗi. Fire-and-forget có owner hữu hạn, exception observation và cleanup rõ; không dùng `.Forget()` để che lỗi.
- Dispose cancellation source do mình sở hữu. Presentation bị hủy không rollback transaction đã commit; retry/recovery qua owner transaction và stable ID.

## Event, tween và pool

- Cặp subscribe/unsubscribe phải cùng lifetime; giữ delegate nếu cần unsubscribe. MonoBehaviour disabled vẫn có thể nhận C# event.
- Một lần mở View có một presenter; đóng/disable/destroy/mở lỗi phải giải phóng đúng owner, không tạo presenter thứ hai trong View.
- Gỡ UnityEvent/EventBus/listener và tween khi hết lifetime; không để callback giữ object đã destroy hoặc chạy lặp khi reopen/despawn.
- Pool return, Destroy instance và release asset handle là ba thao tác khác nhau; chọn đúng thao tác theo owner.

## Asset và cache

- Người sở hữu load xác định cache, in-flight dedupe, consumer và release; project sở hữu Addressables groups/profiles/content build.
- Giữ handle đến khi consumer dùng xong; không release rồi trả asset. Load prefab thường xuyên ở pool/service owner thay vì mỗi leaf/hot loop.
- Load thất bại hoặc consumer cancel phải có cleanup cho kết quả hoàn thành muộn. Không unload asset shared khi consumer khác còn dùng.

Chọn regression close/reopen, destroy/cancel, duplicate event, pool reset hoặc shared-load cancellation theo đường thực sự thay đổi. Cách chọn lớp kiểm tra ở [verification](../verification.md).
