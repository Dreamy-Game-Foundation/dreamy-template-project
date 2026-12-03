# Coding convention

Áp dụng khi viết/sửa code; giữ kiến trúc hiện có. Nguồn mẫu: [bootstrap](../../Assets/_Project/Scripts/Bootstrap/README.md), [HomePresenter](../../Assets/_Project/Scripts/Home/HomePresenter.cs) và [HomePanel](../../Assets/_Project/Scripts/Home/HomePanel.cs). Đường dẫn trong trang này tính từ `docs/agents`.

## Owner và dependency

- Composition root là `GameInstaller` và feature installer. Dùng registration/cleanup tracking sẵn có, cài theo dependency order.
- DI qua constructor cho C# thuần; `Initialize`/factory/serialized wiring cho Unity component. Resolve service một lần ở root hoặc owner cấp cao rồi truyền xuống. Leaf, pool item, projectile, view item không tự gọi ServiceLocator.
- Project sở hữu luật game/glue; package sở hữu capability dùng lại. Không đẩy feature-specific logic vào Core. Runtime không phụ thuộc Editor hoặc code của consumer.
- SOLID theo trách nhiệm và test seam thực tế; không bắt mọi class phải có interface. Tách class theo owner, giữ logic liên quan chặt ở cùng nơi. Không đưa thêm DI container/framework chỉ để đồng nhất cú pháp.

## MVP và UI

View giữ Button/TMP/Image, phát intent và render. Presenter subscribe, điều phối service/navigation và cập nhật View. Service/Model giữ business rule. View không tự lưu save, sửa wallet hoặc cấp thưởng.

Dùng factory/PanelManager và feature installer đang có. Một presenter cho mỗi lần mở; đóng panel phải dispose presenter, unsubscribe và cancel tác vụ kể cả panel cache. Sau await kiểm tra owner còn hợp lệ; chống double-click/reentrant transaction. Không tạo presenter thứ hai trong View lifecycle.

EventBus dùng API đã đọc từ version cài cho notification có owner; command cần kết quả/ordering gọi contract trực tiếp. Chi tiết cancellation, event, pool và handle nằm ở [lifecycle và async](lifecycle-and-async.md), chỉ đọc khi tác vụ chạm vào vòng đời.

## Data-driven

- Static design data: DataConfig typed JSON có validation/stable ID; ScriptableObject phù hợp với asset được author trong Editor vẫn hợp lệ.
- Persistent player data: Datasave và migration theo schema; không lưu state người chơi trong config dùng chung.
- Runtime state: owner service/session riêng. UI là consumer, không phải nguồn sự thật.
- Economy, shop, daily/mission reward dùng package owner/transaction đã có. Không thêm wallet/save cache/song song làm hai nguồn sự thật.

## C# và serialized assets

Theo namespace, naming và access modifier quanh code đang sửa: type/member public PascalCase, local/parameter/private field camelCase; private serialized field `[SerializeField]`. Giữ tên serialized field; rename cần migration như `FormerlySerializedAs` khi phù hợp.

Kiểm tra input mode, null/device, exception và cancellation thực tế. Không lạm dụng allocation/reflection trong loop; chỉ tối ưu sau khi đo. Giữ GUID `.meta`, prefab override và reference; không format YAML hoặc toàn bộ repo để đổi style.

Public API nhỏ và có chủ đích; breaking change phải có ghi chú consumer/semver/migration. Validate tại ranh giới dữ liệu và báo contract bị lỗi; không nuốt exception bằng fallback im lặng.

## Scene, prefab và package

- Trước khi đổi scene/prefab: xác định hierarchy, prefab source/variant/nested owner, override và consumer. Ưu tiên Unity API/editor tool công khai đã xác minh; chỉ save target trong phạm vi tác vụ rồi mở/đọc lại kết quả.
- Giữ `.meta` khi move/rename; kiểm MonoScript/type identity trước khi đổi namespace/class/asmdef hoặc SerializeReference. Field/type không tương thích cần migration và fixture dữ liệu đại diện.
- Input dùng đúng mode/module đã chọn. UI presentation cần safe-area owner, touch/raycast và ma trận responsive; nền full-bleed nằm ngoài subtree inset, tránh padding hai lần. Xem [responsive guide](optional-skills/unity-ui-responsive/GUIDE.md) khi thực sự đổi layout.
- Giữ công việc per-frame, fixed-step và physics query ở loop phù hợp; thay đổi performance cần profiling. ScriptableObject là authored data; state mutable cần owner/clone rõ.
- Dependency mới/đổi version phải ghi owner, lý do, nguồn, license và impact; đối chiếu manifest/lock/asmdef. Package fix làm trong sandbox, project giữ glue. Dùng [package-first](package-first.md) để chọn package.

## Kiểm tra

Theo [verification](../verification.md): kiểm tra nhỏ nhất theo rủi ro, review diff và báo giới hạn bằng chứng. Không đưa credential, PII hoặc player-save data vào source/log/artifact chia sẻ.

[Mục lục](../../README.md) · [Package-first](package-first.md)
