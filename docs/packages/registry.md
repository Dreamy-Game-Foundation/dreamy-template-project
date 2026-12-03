# Registry Dreamy

Trạng thái: **chưa có endpoint production trong scope phiên này**. Template giữ Git pin/embedded patch; không bật registry giả.

Registry chỉ cần scope `com.dreamy`; giữ scope OpenUPM hiện có cho `com.ivanmurzak` và `extensions.unity`. UPM registry cần tương thích npm protocol. Nguồn: [Unity scoped registries](https://docs.unity.com/en-us/engine/6000.0/manual/packages-list/upm-scoped).

## Đầu vào cần khi triển khai hạ tầng

Owner vận hành, endpoint HTTPS, read/publish authentication, storage/backup và CI secret. Không commit token. Có thể dùng Verdaccio sau khi đối chiếu yêu cầu nội bộ; không coi lựa chọn này là server đã được dựng.

## Publish và migration

1. Kiểm manifest, license, dependency closure, asmdef, changelog và test package tại repo nguồn.
2. Publish dependency trước consumer theo dependency graph. Version đã phát hành không bị ghi đè.
3. Kiểm tarball không chứa `.git`, Library, local credentials hoặc consumer project. Package third-party như UniTask/DOTween vẫn cần nguồn phân phối hợp lệ; registry Dreamy không tự cung cấp chúng.
4. Project sạch chỉ cài registry + package trực tiếp; chứng minh UPM resolve đủ dependency và compile/import sample.
5. Sau đó cập nhật manifest template; bỏ embedded copy tương ứng để tránh che package registry. Commit lock do UPM resolve, không sửa giả kết quả.
6. Giữ manifest/lock trước migration để rollback. Thử thiếu auth, cache trống và lỗi registry; báo lỗi thật.

Git URL chỉ khai trong project manifest, không dùng Git dependency giữa các `package.json`. Xem [Unity Git dependencies](https://docs.unity.com/en-us/engine/6000.0/manual/packages-list/upm-git).

## DOTween và UniTask

Template pin hash đã resolved trước đây để tái lập dependency. Giữ nguyên nguồn DOTween mirror hiện có; chưa kết luận license hoặc thay nguồn chính thức. Lead cần chốt nguồn và quyền phân phối trước khi mirror/publish dependency lên registry nội bộ. Pin revision không tự giải quyết câu hỏi nguồn/license.
