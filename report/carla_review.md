# Báo cáo đánh giá chất lượng lô ảnh CARLA (30 khung hình)

Tài liệu này tổng hợp kết quả rà soát trực quan 30 cặp ảnh gốc và ảnh phủ nhãn ([nhãn mô phỏng](../labels_carla/README.md)) đối chiếu với mục tiêu kịch bản **S-01** trong [SCENARIO.md](../SCENARIO.md). Mọi nhận xét dưới đây chỉ căn cứ trên những gì quan sát được trực tiếp từ ảnh RGB và ảnh overlay.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- **Hiện trạng:** Bối cảnh đường phố lúc chập tối hoặc ban đêm, bầu trời xám sẫm, mặt đường nhựa ẩm ướt có độ phản chiếu ánh đèn nhưng không thấy rõ hạt mưa rơi. Hai bên có tòa nhà gạch đỏ nhiều tầng và căn nhà nhỏ tường trắng. Xe buýt trắng-xanh mang chữ CARLA nằm chắn ngang gần hết mặt đường (vắt qua vạch vàng đôi); một người đi bộ mặc đồng phục màu nâu be bước ngang phía trước khoảng giữa thân xe, thấy trọn vẹn từ đầu tới chân. Khung hình hoàn toàn vắng bóng ô tô con và người đi bộ thứ hai. So với S-01, đạt được bối cảnh tối, đường ướt và xe buýt chắn ngang tầm nhìn, nhưng chưa tạo được tình huống người bị che khuất và mật độ giao thông quá thưa.
- **Nhận xét nhãn:** `bus #1 (vis=0.99)` và `person #3 (vis=1.00)` có mặt nạ phân vùng (mask) và khung bao (bounding box) bám sát thân xe, bánh xe, gương chiếu hậu và dáng người. Không có nhãn nhiễu hay đối tượng bị bỏ sót.
- **Cần cải thiện kịch bản:** Tăng cường hiệu ứng mưa rơi để nhìn thấy rõ hạt mưa thay vì chỉ ẩm mặt đường; xoay góc xe buýt hơi chếch tự nhiên hơn; bổ sung ô tô con xuất hiện trong tầm nhìn phía trước và đặt người đi bộ xuất phát từ vùng khuất sau đầu hoặc đuôi xe buýt để tạo các khung hình bị che một phần.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- **Hiện trạng:** Khung cảnh ban đêm có tường đá cao bên phải và vỉa hè xám bên trái. Có lỗi va chạm hình học (mesh clipping) nghiêm trọng: một thân cây mọc xuyên thẳng qua phần đuôi xe buýt, tán lá trồi hẳn lên nóc xe, đồng thời bánh sau xe buýt đè sát lên mép bó vỉa hè. Người đi bộ đồ nâu be đi ngang gần bánh trước, lộ diện hoàn toàn. Mặt đường ẩm phản chiếu đèn đường nhưng không thấy mưa rơi và không có phương tiện nào khác.
- **Nhận xét nhãn:** `bus #1 (vis=0.94)` có mask khoét chính xác theo đường rìa tán lá che phần nóc và kính sau, box giữ trọn biên xe nhìn thấy; `person #3 (vis=1.00)` ôm khít người. Không có nhãn dư hay thiếu nhãn trên vật thể nhìn thấy.
- **Cần cải thiện kịch bản:** Bắt buộc bật kiểm tra va chạm (collision check) khi sinh xe buýt để loại bỏ các khung hình xuyên cây hoặc leo vỉa hè; bổ sung thêm xe con lưu thông trong vùng quan sát của camera và thiết lập pha người đi bộ ló ra từ sau vật cản.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- **Hiện trạng:** Ngã tư ban đêm rộng thoáng với cột đèn đường, trụ đèn giao thông bật đèn đỏ ở bên phải và dãy nhà trắng phía xa. Mặt đường nhựa ẩm bóng đèn nhưng không thấy rõ sợi mưa. Xe buýt nằm chắn ngang vạch vàng đôi giữa giao lộ; vẫn là cùng một mẫu người đi bộ đồ nâu be đi ngang trước thân xe và lộ rõ toàn thân. Không có ô tô con hay người đi bộ nào khác xuất hiện.
- **Nhận xét nhãn:** `bus #1 (vis=0.99)` và `person #3 (vis=1.00)` rất sạch, mask và box ôm khít đối tượng, không có hộp nhiễu hay sót nhãn.
- **Cần cải thiện kịch bản:** Bổ sung ít nhất 1–2 ô tô con đang dừng chờ đèn đỏ hoặc lưu thông tại ngã tư để đúng bối cảnh giao thông đô thị; thêm vạch sang đường cho người đi bộ tại nút giao và tăng mật độ mưa hiển thị.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- **Hiện trạng:** Cảnh đường đêm có tường đá rọi đèn bên phải, hàng rào gạch và cây lớn trên vỉa hè bên trái che khuất một phần góc đuôi xe buýt (bánh sau xe buýt sát mép bó vỉa). Người đi bộ đồ nâu be đi gần bánh sau, thấy trọn người. Điểm tích cực so với các ảnh trước là ở nhánh đường bên phải có một ô tô con màu đỏ sẫm đang chạy với đèn pha hắt sáng xuống đường. Mặt đường ẩm nhẹ nhưng chưa thấy hạt mưa.
- **Nhận xét nhãn:** `bus #1 (vis=0.93)` có mask trừ đúng phần thân và tán cây che phía đuôi xe; `person #3 (vis=1.00)` bám khít người; `car #16 (vis=1.00)` bao gọn chiếc ô tô con ở phía xa bên phải. Nhãn đầy đủ và chuẩn xác.
- **Cần cải thiện kịch bản:** Đưa thêm ô tô con vào làn đường chính phía trước xe gắn camera (thay vì chỉ chạy ở làn nhánh bên phải) và điều chỉnh quỹ đạo người đi bộ để có những khung hình bị thân xe buýt che một nửa.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- **Hiện trạng:** Xe buýt ở cự ly rất gần nên chiếm phần lớn khung hình, phía phải là tòa chung cư và dãy chậu cây trên vỉa hè. Phần đầu và bánh trước bên phải của xe buýt chạm chồng lên mép vỉa hè lát gạch, ngay sát một chậu hoa. Người đi bộ đồ nâu be đi ngang khoảng giữa thân xe, thấy trọn toàn thân. Dưới gầm xe buýt (phía sau người đi bộ) có ánh đèn hậu đỏ phản chiếu trên mặt đường và lộ một vệt rất mảnh của gầm ô tô bị che gần hết. Đường hơi ẩm, không thấy hạt mưa.
- **Nhận xét nhãn:** `bus #1 (vis=0.99)` và `person #3 (vis=1.00)` ôm sát đối tượng. Tuy nhiên nhãn `car #4 (vis=0.01)` chỉ là một vạch ngang siêu mảnh ngay dưới gầm xe buýt, gần như không thể nhận dạng là ô tô bằng mắt thường — cần lọc bỏ khỏi tập huấn luyện để tránh làm nhiễu mô hình.
- **Cần cải thiện kịch bản:** Thiết lập ngưỡng lọc tự động loại bỏ các nhãn có độ hiển thị quá thấp (ví dụ `vis < 0.15`) hoặc diện tích quá mảnh; đặt xe buýt vào đúng lòng đường thay vì leo sát vỉa hè và chậu cây.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- **Hiện trạng:** Đường phố ban đêm cạnh ngôi nhà mái đỏ có hàng rào bên phải và tường bê tông cao bên trái. Mặt đường ẩm có vệt phản chiếu ánh đèn dưới gầm xe buýt và lề trái, không thấy hạt mưa. Xe buýt nằm chắn ngang lòng đường; người đi bộ đồ nâu be bước ngang trước phần nửa đầu xe, lộ diện hoàn toàn. Không có phương tiện hay người đi bộ nào khác trong khung hình.
- **Nhận xét nhãn:** `bus #1 (vis=0.98)` và `person #3 (vis=1.00)` có mask và box ôm khít chi tiết (kể cả gương chiếu hậu bên phải của xe buýt). Không có nhãn rác hay thiếu sót.
- **Cần cải thiện kịch bản:** Bổ sung thêm người đi bộ thứ hai đang ló đầu hoặc nửa thân sau đầu/đuôi xe buýt đúng như kịch bản S-01 mô tả; đa dạng hóa trang phục và vóc dáng người đi bộ thay vì lặp lại một mẫu nhân vật duy nhất.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- **Hiện trạng:** Đường phố ban đêm có tòa nhà gạch đỏ bên phải, hàng cây bên trái và trụ đèn giao thông phía xa. Khung hình có mật độ thực tế hơn nhờ một chiếc sedan màu xanh đen đang lao tới ở mép trái (bị cắt một phần mũi xe tại biên ảnh), nhưng vị trí xe lại lấn sát lên phần vỉa hè rộng bên trái. Người đi bộ đồ nâu be đi trước thân xe buýt và lộ toàn thân; dưới gầm xe phía sau người đi bộ thấy ánh đèn đỏ hắt xuống đường cùng phần gầm mảnh của một xe con bị che khuất. Đường ẩm, không thấy hạt mưa.
- **Nhận xét nhãn:** `bus #1 (vis=0.99)` và `person #3 (vis=1.00)` sát chuẩn; `car #12 (vis=0.94)` bao gọn phần thân chiếc sedan bị cắt ở mép trái, rất phù hợp giữ làm ca cắt mép (truncated). Ngược lại, `car #7 (vis=0.18)` chỉ là một dải mỏng lộ dưới gầm xe buýt và giao cắt với box của người đi bộ — nên lọc bỏ hoặc tách riêng nhóm che khuất nặng.
- **Cần cải thiện kịch bản:** Giữ tình huống xe con bị cắt mép nhưng đưa xe chạy đúng làn đường; loại bỏ các nhãn xe chỉ còn phần gầm mảnh dưới thân xe buýt và tăng hiệu ứng mưa rơi.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- **Hiện trạng:** Khung cảnh nằm hoàn toàn bên trong đường hầm bê tông với tường gạch men trắng bên phải, trụ bê tông lớn bên trái và đèn tuýp trần hắt sáng xuống mặt sàn hầm bóng loáng. Xe buýt nằm quay ngang chắn kín chiều rộng hầm (mũi xe sát tường, đuôi sát trụ); người đi bộ đồ nâu be đi ngang gần bánh sau, thấy trọn vẹn. Dưới gầm đuôi xe buýt lộ vệt ánh đèn đỏ và một dải rất mảnh của ô tô phía sau. Do ở trong hầm kín nên hoàn toàn mất bối cảnh trời chập tối và mưa ngoài trời.
- **Nhận xét nhãn:** `bus #1 (vis=0.99)` và `person #3 (vis=1.00)` ôm sát đối tượng. Nhãn `car #2 (vis=0.03)` là một hộp chữ nhật cực dẹt nằm ngang ống chân người đi bộ, không đủ chi tiết để nhận diện là xe hơi và cần phải xóa.
- **Cần cải thiện kịch bản:** Loại bỏ các vị trí spawn trong đường hầm khỏi kịch bản S-01 (hoặc tách thành tập dữ liệu riêng cho điều kiện hầm) vì không thể hiện được thời tiết mưa và ánh sáng chập tối; áp dụng lọc bỏ các nhãn có `vis` quá thấp như `car #2`.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- **Hiện trạng:** Đường phố ban đêm bên cạnh dãy nhà trắng gắn nhiều cục nóng điều hòa ở phía phải. Mặt đường trông khô và lì hơn đa số các khung hình khác, ít độ bóng phản chiếu và không thấy hạt mưa. Xe buýt nằm ngang với bánh trước chạm sát mép vỉa hè bên phải; người đi bộ đồ nâu be bước ngang ngay khoảng cửa lên xuống của xe buýt, thấy trọn người. Không có ô tô con hay người khác trong khung hình.
- **Nhận xét nhãn:** `bus #1 (vis=0.99)` và `person #3 (vis=1.00)` có mask và box bám sát viền đối tượng, không có box nhiễu hay sót nhãn.
- **Cần cải thiện kịch bản:** Đảm bảo độ ẩm/phản chiếu mặt đường và mật độ hạt mưa đồng nhất cho toàn lô; bổ sung vạch kẻ sang đường, xe cộ xung quanh và tình huống người đi bộ ló ra từ vùng khuất sau xe.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- **Hiện trạng:** Đoạn đường cong khu dân cư ban đêm với thảm cỏ, hàng rào và nhà dân hai bên. Đường cong giúp góc nhìn vào xe buýt hơi chéo tự nhiên hơn, nhưng bánh trước xe buýt lại leo hẳn lên mép cỏ vỉa hè bên phải. Góc dưới bên trái mặt đường xuất hiện lỗi dựng hình đổ bóng/phản chiếu dạng các mảng ô vuông loang lổ. Người đi bộ đồ nâu be đi gần bánh sau, thấy trọn vẹn. Không thấy mưa rơi và không có xe con nào khác.
- **Nhận xét nhãn:** `bus #1 (vis=0.98)` và `person #3 (vis=1.00)` ôm sát đối tượng; đáy box người đi bộ chạm đúng đế giày, không bị kéo sang bóng đổ trên mặt đường. Nhãn sạch, không thừa thiếu.
- **Cần cải thiện kịch bản:** Khắc phục vị trí đỗ để bánh xe buýt không trèo lên thảm cỏ vỉa hè và xử lý lỗi bề mặt đường bị phân mảng ô vuông; bổ sung thêm người đi bộ từ vỉa hè bước xuống và ô tô con lưu thông cùng khung hình.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- **Hiện trạng:** Đoạn đường rộng ban đêm có tường gạch và hàng cây phía bên phải. Mặt đường nhựa ẩm ở tiền cảnh lộ rất rõ hiện tượng phân mảng ô vuông phản chiếu ánh sáng. Không thấy hạt mưa rơi. Xe buýt nằm ngang đường với mũi xe sát gốc cây và bãi cỏ bên phải; người đi bộ đồ nâu be bước ngang ở giữa thân xe, thấy trọn toàn thân. Không có ô tô con hay người thứ hai.
- **Nhận xét nhãn:** `bus #1 (vis=0.99)` và `person #3 (vis=1.00)` có mask và box chuẩn xác, không bị lem hay dư thừa.
- **Cần cải thiện kịch bản:** Khung hình lặp lại đơn điệu cả mẫu xe buýt, mẫu người đi bộ lẫn bố cục đường trống. Cần tăng mật độ xe cộ vào đúng góc nhìn camera, thêm hạt mưa, đổi mẫu nhân vật (trẻ em, người đeo ba lô) và sửa lỗi shading ô vuông trên mặt đường.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- **Hiện trạng:** Xe buýt ở cự ly rất gần nên chiếm phần lớn bề ngang khung hình, phía phải là tòa chung cư có hai cửa cuốn gara tầng trệt. Mặt đường hơi ẩm (vẫn còn nhẹ vết ô vuông loang trên nhựa đường), không thấy mưa rơi. Người đi bộ đồ nâu be đi ngang sát phía trước bánh sau, thấy rõ toàn thân. Không có xe cộ hay người nào khác xuất hiện trong ảnh.
- **Nhận xét nhãn:** `bus #1 (vis=0.98)` và `person #3 (vis=1.00)` bám khít hình dáng xe và người, nhãn sạch và không có đối tượng bị bỏ sót.
- **Cần cải thiện kịch bản:** Dù xe buýt ở gần tạo hiệu ứng chắn tầm nhìn tốt, người đi bộ vẫn đứng trọn phía trước thân xe nên mất đi tình huống bất ngờ từ góc khuất. Cần đặt người xuất phát từ phía sau đuôi hoặc mũi xe để thu được chuỗi khung hình bị che một nửa trước khi lộ diện hoàn toàn.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- **Hiện trạng:** Đường phố ban đêm có tường đá cao bên phải và dãy nhà, tường gạch bên trái. Xe buýt đỗ hướng mũi đâm sát vào vách tường đá bên phải khiến đèn pha của chính xe buýt rọi thẳng vào tường tạo vệt sáng chói lóa, còn bánh trước chạm sát bó vỉa hè. Người đi bộ đồ nâu be bước ngang trước khoảng giữa xe, thấy trọn người. Phía bên trái ngay sau đuôi xe buýt thấy phần mũi và đèn pha của một ô tô tối màu đang ló ra trên lề đường, đồng thời dưới gầm đuôi xe buýt có ánh đèn đỏ phản chiếu và một vệt gầm xe mảnh. Không thấy hạt mưa.
- **Nhận xét nhãn:** `bus #1 (vis=0.99)` và `person #3 (vis=1.00)` bám sát chuẩn xác. `car #17 (vis=0.27)` đánh dấu phần mũi ô tô lộ ra sau đuôi xe buýt — vẫn nhận diện được cụm đầu và đèn xe nên có thể cân nhắc giữ làm ca che khuất nặng. Riêng `car #2 (vis=0.03)` chỉ là một vệt gầm siêu mảnh dưới đuôi buýt, cần loại bỏ.
- **Cần cải thiện kịch bản:** Sửa vị trí đặt xe buýt để không đỗ cắm đầu sát tường gây lóa đèn phi thực tế; thêm mưa rơi rõ rệt và lọc bỏ các nhãn che khuất quá mức như `car #2`.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- **Hiện trạng:** Cảnh đường đêm có tường đá rọi đèn bên phải và hàng rào gạch bên trái. Xe buýt nằm ngang đường (đuôi chạm mép vỉa hè trái), người đi bộ đồ nâu be bước ngang gần trục bánh sau và thấy trọn toàn thân. Ở nhánh đường bên phải có một ô tô con màu đỏ sẫm hiển thị trọn vẹn, bật đèn nhẹ trên nền đường ẩm. Không thấy hạt mưa rơi.
- **Nhận xét nhãn:** `bus #1 (vis=0.99)`, `person #3 (vis=1.00)` và `car #14 (vis=0.97)` đều có mask và box ôm khít từng đối tượng, ranh giới rõ ràng, không có nhãn thừa hay thiếu sót.
- **Cần cải thiện kịch bản:** Có thêm xe con rõ nét là điểm cộng, nhưng xe con lại nằm ở làn nhánh bên phải ngoài vùng cản tầm nhìn của xe buýt. Cần đưa thêm xe con vào làn phía trước xe gắn camera, bổ sung hạt mưa và tạo ca người bị che khuất một phần.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- **Hiện trạng:** Đường đêm có tường đá bên phải và dải phân cách/vỉa hè rộng bên trái. Bánh sau xe buýt bị lỗi lún/giao cắt nhẹ vào mép bó vỉa hè trái, đầu xe sát tường đá. Khác với nhiều khung hình khác, người đi bộ đồ nâu be lần này đã tiến sát tới khu vực đầu xe (gần bánh trước) và quay hướng bước sang trái, nhưng vẫn lộ hoàn toàn từ đầu đến chân. Đường ẩm phản chiếu đèn, không thấy hạt mưa và không có xe con nào khác.
- **Nhận xét nhãn:** `bus #1 (vis=0.98)` và `person #3 (vis=1.00)` có mask và box ôm sát đối tượng, không có hộp nhiễu.
- **Cần cải thiện kịch bản:** Khắc phục lỗi bánh sau lún vào mép vỉa hè; tận dụng vị trí người gần mũi xe để sinh thêm các khung hình liền trước khi người mới chỉ ló đầu/vai sau mũi xe buýt, đồng thời bổ sung xe con và hiệu ứng mưa.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- **Hiện trạng:** Khung cảnh ban đêm trước nhà gạch bên trái và vỉa hè có hàng rào cây, ghế gỗ, thùng rác bên phải. Đây là khung hình hiếm hoi có **hai** người đi bộ với trang phục hoàn toàn khác nhau: người mặc đồ nâu be đi ngay sát bánh trước xe buýt, và một người mặc áo sát nách xanh lá, quần tối màu đứng trên vỉa hè bên phải gần mũi xe. Đường ẩm nhẹ, không thấy hạt mưa, không có ô tô con.
- **Nhận xét nhãn:** `bus #1 (vis=0.98)`, `person #3 (vis=1.00)` và `person #7 (vis=1.00)` được phân tách chuẩn xác; mask và box ôm sát từng người, không bị gộp nhầm hay tràn viền.
- **Cần cải thiện kịch bản:** Rất tốt ở phần đa dạng nhân vật, nhưng người thứ hai đang đứng yên trên vỉa hè chứ chưa băng qua đường hay bị xe buýt che khuất. Cần cho người thứ hai bước xuống lòng đường vào vùng khuất sau đầu xe buýt, đồng thời bổ sung xe con và hạt mưa.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- **Hiện trạng:** Đường phố ban đêm có tường gạch bên phải và cầu vượt kết cấu thép phía xa bên trái. Mặt đường ẩm tiếp tục xuất hiện lỗi mảng ô vuông phản chiếu khá rõ ở tiền cảnh, không thấy hạt mưa rơi. Xe buýt nằm ngang đường với mũi xe sát vỉa hè cỏ bên phải; người đi bộ đồ nâu be bước ngang ngay trước bánh sau, thấy trọn toàn thân. Không có xe con hay người khác.
- **Nhận xét nhãn:** `bus #1 (vis=0.98)` và `person #3 (vis=1.00)` bám khít xe và người (phần chữ nhãn `person #3 vis=1.00` hơi đè lên chữ CARLA trên thân xe nhưng khung bao hoàn toàn chính xác). Không có box thừa.
- **Cần cải thiện kịch bản:** Tránh lặp lại bố cục đơn điệu "1 xe buýt + 1 người đi bộ lộ 100%" trên mặt đường trống; cần thêm ô tô con, tăng hiệu ứng mưa, đổi mẫu xe/người đi bộ và xử lý lỗi shading ô vuông trên mặt đường.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- **Hiện trạng:** Xe buýt ở cự ly rất gần camera, đầu xe sát ngay hàng rào gỗ trắng và tán cây bên phải. Mặt đường ẩm có vệt ánh sáng phản chiếu khá lớn ở tiền cảnh nhưng vẫn không thấy hạt mưa rơi. Người đi bộ đồ nâu be đi ngang trước khoảng cửa xe buýt, lộ diện toàn thân. Không có ô tô con hay người đi bộ thứ hai.
- **Nhận xét nhãn:** `bus #1 (vis=0.99)` và `person #3 (vis=1.00)` sắc nét, mask và box ôm gọn thân xe và dáng người, không dính sang hàng rào phía sau. Không sót nhãn.
- **Cần cải thiện kịch bản:** Nhãn sạch nhưng kịch bản tiếp tục thiếu mật độ giao thông và thiếu ca che khuất người đi bộ. Cần đa dạng hóa độ tuổi/tầm vóc (ví dụ trẻ em), thay đổi bối cảnh đoạn đường và bổ sung phương tiện khác trong khung hình.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- **Hiện trạng:** Ngã tư ban đêm rộng thoáng với hai khối nhà gạch hai bên và dàn đèn giao thông đang bật đèn đỏ (qua cửa kính xe buýt thấy thoáng đèn xanh phía sau). Điểm đáng giá nhất của khung hình này là hướng đi của người đi bộ: nhân vật mặc đồ nâu be đang quay lưng chếch góc đi gần như vuông góc từ phía làn đường hướng thẳng về phía thân xe buýt — tạo dáng nhìn nghiêng hẹp sát với hành vi băng qua đường thực tế hơn hẳn kiểu đi song song thân xe ở các ảnh khác. Đường ẩm có vũng phản chiếu đèn, chưa thấy rõ hạt mưa, không có ô tô con.
- **Nhận xét nhãn:** `bus #1 (vis=0.99)` và `person #3 (vis=1.00)` bám rất khít dáng người nhìn nghiêng hẹp và thân xe buýt. Nhãn sạch, không có box nhiễu.
- **Cần cải thiện kịch bản:** Nên lấy quỹ đạo băng ngang vuông góc như ảnh này làm chuẩn cho S-01; bổ sung thêm ô tô con đang dừng chờ đèn đỏ trong ngã tư, vạch sang đường cho người đi bộ và tăng hiệu ứng hạt mưa.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- **Hiện trạng:** Đường phố ban đêm ngay bên dưới cầu vượt kết cấu dầm thép màu vàng xám, bên phải là dãy nhà gạch và cửa hàng. Quan sát kỹ phía đầu xe buýt bên phải thấy lỗi đặt vật thể bất hợp lý: góc mũi xe và gương chiếu hậu của xe buýt nằm khuất/giao cắt ngay phía sau trụ cầu bê tông lớn ven vỉa hè (thân trụ chắn trước mũi xe trong khi gương chiếu hậu nhô ra ở mép phải trụ). Người đi bộ đồ nâu be bước ngang gần bánh trước, thấy trọn người. Đường hơi ẩm, không thấy hạt mưa và không có xe con.
- **Nhận xét nhãn:** `person #3 (vis=1.00)` ôm sát người. Riêng `bus #1` dù bị trụ bê tông chắn một phần góc đầu xe nhưng trên ảnh overlay lại ghi `vis=0.99` và box vàng kéo trùm qua cả thân trụ để bao lấy gương chiếu hậu bên phải trụ, còn mask vàng thì bám theo phần xe lộ ra quanh cột.
- **Cần cải thiện kịch bản:** Bật kiểm tra va chạm để tránh đặt xe buýt đâm hoặc lọt sát sau trụ cầu bê tông; hạn chế bối cảnh dưới gầm cầu vượt vì làm che mất bầu trời và hiệu ứng mưa của kịch bản S-01.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- **Hiện trạng:** Ngã tư ban đêm có cầu vượt thép ở hậu cảnh và đèn giao thông bật đỏ bên phải. Khung hình có tình huống giao thông tốt: phía bên trái sau đuôi xe buýt có một chiếc sedan xanh đen bật đèn pha sáng đang tiến chếch về phía camera, bị đuôi xe buýt che mất phần sườn bên phải. Người đi bộ đồ nâu be đi gần bánh sau, thấy trọn toàn thân. Dưới gầm xe sát trước bánh sau (ngay cạnh chân người đi bộ) có một chấm sáng cực nhỏ gần như không nhìn thấy thân xe. Đường ẩm phản chiếu đèn pha, không thấy hạt mưa.
- **Nhận xét nhãn:** `bus #1 (vis=0.98)` và `person #3 (vis=1.00)` chuẩn xác; `car #4 (vis=0.58)` ôm gọn phần xe sedan ló ra phía trái, rất xứng đáng giữ lại làm mẫu xe bị che khuất (occluded). Tuy nhiên, nhãn `car #2 (vis=0.00)` chỉ khoanh một chấm xanh li ti ngay cạnh bánh sau xe buýt với độ hiển thị bằng 0, bắt buộc phải xóa bỏ.
- **Cần cải thiện kịch bản:** Giữ bố cục xe con bị che khuất một phần như `car #4`, nhưng lọc triệt để các nhãn có `vis=0.00` hoặc kích thước vài pixel; đồng thời thêm mưa và tạo khung hình người đi bộ bị che một phần.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- **Hiện trạng:** Toàn bộ khung hình nằm trong đường hầm bê tông uốn cong với dãy đèn tuýp trên tường gạch men trắng bên phải và khối trụ bê tông lớn bên trái che mất phần đuôi xe buýt (đuôi xe đặt sát/giao cắt vào kết cấu trụ hầm). Ánh sáng đèn tuýp trong hầm làm mất hoàn toàn điều kiện chập tối và thời tiết mưa. Người đi bộ đồ nâu be đi ngang trước bánh trước, lộ diện hoàn toàn; không có xe con nào khác.
- **Nhận xét nhãn:** `bus #1 (vis=0.86)` có mask và box cắt theo đúng biên trụ bê tông che khuất phần đuôi xe; `person #3 (vis=1.00)` bám sát người. Không có nhãn dư thừa.
- **Cần cải thiện kịch bản:** Loại bỏ các điểm spawn trong đường hầm khỏi kịch bản S-01 vì sai lệch hoàn toàn điều kiện thời tiết/ánh sáng và dễ gây lỗi xe buýt chắn ngang sát vách hầm.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- **Hiện trạng:** Đường phố ban đêm dưới gầm cầu vượt dầm thép, bên trái có ghế gỗ và bụi cây, bên phải là mặt tiền cửa hàng kính. Bánh trước xe buýt bị lỗi leo lên mép bó vỉa hè bên phải. Mặt đường ẩm phản chiếu ánh đèn nhưng không thấy hạt mưa, không có xe con khác; người đi bộ đồ nâu be đi ngang khoảng giữa thân xe và thấy trọn người.
- **Nhận xét nhãn:** `bus #1 (vis=0.98)` và `person #3 (vis=1.00)` có mask và box bám sát xe và đế giày người đi bộ, không có box nhiễu.
- **Cần cải thiện kịch bản:** Bố cục này lặp lại quá nhiều lần trong lô; cần sửa lỗi bánh trước gác lên vỉa hè, đa dạng hóa góc đường thoáng ngoài trời, thêm xe cộ, hạt mưa và ca người đi bộ khuất sau xe.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- **Hiện trạng:** **Lỗi mô phỏng đặc biệt nghiêm trọng**: trong đường hầm tối, một trụ bê tông lớn đâm xuyên thẳng qua chính giữa thân xe buýt, cắt đôi thân xe và nuốt mất trục bánh sau. Người đi bộ đồ nâu be đứng ngay sát mặt tối của trụ bê tông khiến bóng người chìm gần như hoàn toàn vào nền cột tối đen, mắt thường cực kỳ khó nhận ra trên ảnh gốc. Không có mưa và không có xe con nào khác.
- **Nhận xét nhãn:** `bus #1 (vis=0.66)` phải nối thành một hộp bao lớn trùm cả qua trụ bê tông để gom hai mảnh xe bị xẻ đôi — hoàn toàn phi vật lý; `person #3 (vis=1.00)` tuy mask bám đúng hình người nhưng do nhân vật lẫn vào bóng tối của cột nên đây là mẫu dữ liệu rất kém chất lượng.
- **Cần cải thiện kịch bản:** Phải loại bỏ hoàn toàn khung hình này khỏi tập huấn luyện; thiết lập kiểm tra va chạm với toàn bộ kết cấu tĩnh (trụ cầu, tường hầm) để tự động loại bỏ các cảnh xuyên vật thể ngay từ khâu sinh dữ liệu.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- **Hiện trạng:** Đây là khung hình có bố cục giao thông sát với kịch bản băng qua đường nhất trong lô: có vạch sang đường ngựa vằn và vạch dừng rõ nét tại nút giao vòng xuyến ban đêm, mặt đường nhựa ẩm ướt phản chiếu ánh đèn. Người đi bộ đồ nâu be đang bước ngay trên vạch sang đường phía trước xe buýt (lộ diện toàn thân). Trước mũi xe buýt có một chiếc ô tô con màu đỏ bật đèn pha chiếu sáng mặt đường, bị đầu xe buýt che mất phần thân sau. Sát mép trước bánh sau xe buýt có ánh đèn đỏ phản chiếu mờ dưới gầm. Vẫn chưa thấy rõ hạt mưa rơi.
- **Nhận xét nhãn:** `bus #1 (vis=0.99)` và `person #3 (vis=1.00)` chuẩn xác. `car #6 (vis=0.46)` ôm gọn phần đầu chiếc ô tô đỏ ló ra trước mũi xe buýt, rất tốt cho bài toán học đối tượng bị che khuất một phần. Tuy nhiên nhãn `car #2 (vis=0.00)` là một chấm xanh siêu nhỏ ngay trước bánh sau xe buýt, cần xóa bỏ hoàn toàn.
- **Cần cải thiện kịch bản:** Lấy bố cục nút giao có vạch ngựa vằn này làm mẫu chuẩn cho S-01; xóa bỏ nhãn rác `car #2 (vis=0.00)`, tăng mật độ hạt mưa và bổ sung pha người đi bộ mới ló ra từ sau xe buýt.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- **Hiện trạng:** Đường phố ban đêm cạnh cầu vượt kết cấu thép ở phía trái và nhà gạch hai tầng bên phải. Xe buýt nằm ngang với bánh trước gác sát lên mép vỉa hè bên phải; mặt đường nhựa phía dưới lộ rõ các mảng ô vuông đổ bóng loang lổ, không thấy hạt mưa. Người đi bộ đồ nâu be đi ngang khoảng giữa thân xe, thấy trọn toàn thân. Tít phía xa dưới gầm cầu bên trái có một chấm sáng xanh rất nhỏ của một ô tô ở cự ly xa, gần như không thể nhận ra hình dạng xe.
- **Nhận xét nhãn:** `bus #1 (vis=0.99)` và `person #3 (vis=1.00)` ôm sát đối tượng. Đáng chú ý ở phía xa bên trái có nhãn `car #4 (vis=1.00)` — tuy không bị vật cản che (`vis=1.00`) nhưng vì quá xa nên box chỉ nhỏ bằng một đốm điểm, không đủ đặc trưng thị giác để mô hình học nhận diện.
- **Cần cải thiện kịch bản:** Quy tắc lọc nhãn cần kết hợp **ngưỡng kích thước hộp tối thiểu** chứ không chỉ dựa vào `visibility`, để loại bỏ các đối tượng quá xa như `car #4`; đồng thời tránh bánh xe leo vỉa hè và giảm lặp bối cảnh cầu vượt.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- **Hiện trạng:** Khung hình cực kỳ tối (bệt vùng tối), bên trái có một bức tường tối sẫm lớn cắt chéo phần đuôi xe buýt (xe buýt có dấu hiệu giao cắt vào bức tường), bên phải là tường đá nhận luồng đèn pha chiếu thẳng từ mũi xe buýt. Người đi bộ đồ nâu be đứng ở vùng tối gần bánh sau, trang phục hòa vào bóng tối của gầm xe và tường khiến rất khó phát hiện nếu chỉ nhìn ảnh gốc. Không có mưa rơi và không có xe con nào khác.
- **Nhận xét nhãn:** `bus #1 (vis=0.80)` bám theo phần thân xe không bị bức tường trái che; `person #3 (vis=1.00)` đặt đúng vị trí người nhưng chất lượng hiển thị của đối tượng quá kém do thiếu sáng trầm trọng.
- **Cần cải thiện kịch bản:** Loại bỏ khung hình này vì lỗi xe buýt xuyên tường trái và vùng tối mất chi tiết; cần kiểm tra va chạm với tường chắn và đảm bảo đủ nguồn sáng môi trường/đèn đường nếu muốn giữ làm mẫu ban đêm.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- **Hiện trạng:** Đường phố ban đêm trước các tòa nhà cao tầng có cửa cuốn, mặt đường tương đối khô và ít phản chiếu đèn hơn các ảnh khác, không thấy hạt mưa. Điểm tích cực là có hai người đi bộ khác trang phục rõ rệt: người mặc đồ nâu be đi sát phía trước bánh trước xe buýt (bánh trước xe buýt chạm sát mép vỉa hè), còn một người mặc áo sơ mi ca-rô quần xanh đứng quay lưng trên vỉa hè ở mép phải ảnh. Không có ô tô con nào khác.
- **Nhận xét nhãn:** `bus #1 (vis=0.98)` và `person #3 (vis=1.00)` bám khít; `person #29` (phần chữ `vis=...` bị cắt ngoài mép phải ảnh) bao gọn người mặc áo ca-rô trên vỉa hè, tách biệt tốt với các nhãn khác.
- **Cần cải thiện kịch bản:** Phát huy hướng đa dạng hóa trang phục và số lượng người đi bộ như khung hình này, nhưng cần cho người thứ hai bước xuống lòng đường hoặc xuất hiện từ sau xe buýt thay vì đứng yên trên vỉa hè; đồng thời thêm mưa và xe con.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- **Hiện trạng:** Ngã tư đường thẳng ban đêm có dải phân cách bên trái và trụ đèn giao thông bật đèn đỏ bên phải (phía xa bên trái có đèn xanh và qua kính xe buýt thấy ánh đèn đỏ). Bánh trước xe buýt đặt sát mép vỉa hè ngay cạnh trụ đèn tín hiệu bên phải. Người đi bộ đồ nâu be đi ngang trước khoảng gần bánh sau, thấy trọn toàn thân. Mặt đường hơi ẩm, không thấy hạt mưa, không có xe con khác.
- **Nhận xét nhãn:** `bus #1 (vis=0.98)` và `person #3 (vis=1.00)` rất sạch, mask và box ôm sát từng chi tiết xe và người, không có box nhiễu hay bỏ sót đối tượng.
- **Cần cải thiện kịch bản:** Chất lượng nhãn đạt chuẩn nhưng kịch bản lặp lại đơn điệu giống phần lớn các ảnh khác trong lô (cùng một mẫu xe buýt, cùng một mẫu người lộ diện 100%, thiếu giao thông xung quanh). Cần thay đổi thêm mẫu xe buýt, đa dạng người đi bộ và bổ sung ô tô con cùng hạt mưa.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- **Hiện trạng:** Đường phố ban đêm có tường đá cao bên phải, hàng rào gạch và hàng cây cao bên trái. Xe buýt đỗ chĩa thẳng mũi sát vách tường đá bên phải khiến đèn pha xe rọi tạo quầng sáng trắng gắt trên tường, bánh trước chạm sát mép bó vỉa hè. Người đi bộ đồ nâu be đi ngang gần bánh trước, thấy trọn người. Dưới gầm đuôi xe buýt bên trái có ánh đèn hậu đỏ phản chiếu và lộ mép lốp/gầm mảnh của một ô tô phía sau. Trên nền trời tối và vùng sáng trên tường có thoáng thấy vài vệt mưa mờ nhưng nhìn chung hiệu ứng mưa vẫn rất yếu.
- **Nhận xét nhãn:** `bus #1 (vis=0.98)` và `person #3 (vis=1.00)` bám khít chuẩn xác. Nhãn `car #2 (vis=0.09)` chỉ là một dải gầm và mép lốp mỏng phía sau đuôi xe buýt, không thể nhận diện rõ là ô tô nên cần lọc bỏ.
- **Cần cải thiện kịch bản:** Chỉnh hướng đỗ xe buýt dọc theo lòng đường để tránh chiếu pha thẳng sát vào tường đá; tăng mạnh độ rõ của hạt mưa và sương nhẹ, bổ sung xe con hiện diện rõ trong làn đường và lọc bỏ các nhãn che khuất quá sâu như `car #2`.

## Tổng kết cả lô

1. **Mức độ đáp ứng kịch bản S-01 (nhìn từ 30 khung hình):**
   - **Điểm đạt được:** Khung cảnh ban đêm/chập tối với mặt đường nhựa ẩm phản chiếu đèn được tái hiện khá đều ở đa số ảnh (trừ các ảnh trong hầm kín như `40394169`, `aa16401a`, `ba18d40f` và một vài ảnh nền đường hơi khô như `4cdef839`, `e04b23dc`). Hệ thống nhãn tự động (`bus`, `person`, `car`) cho các đối tượng nhìn rõ có độ bám sát viền mask và bounding box rất cao.
   - **Điểm chưa đạt trọng yếu:** Mục tiêu cốt lõi của S-01 là *tình huống cận nguy hiểm khi người đi bộ bất ngờ bước ra từ vùng khuất sau xe buýt* gần như **không xuất hiện** trong cả 30 ảnh — ở mọi khung hình, người đi bộ chính đều đi ở phía trước thân xe buýt thoáng đãng với `vis=1.00`. Bên cạnh đó, mật độ giao thông nhìn thấy trên ảnh cực kỳ thưa thớt (đa số ảnh chỉ có đúng 1 xe buýt và 1 người đi bộ, rất ít ảnh thấy ô tô con rõ ràng như `1ec8b76a`, `3c3a5540`, `6b3f55f3`, `a3cc7d29`, `cac46a37`), và hiệu ứng hạt mưa hầu như không đọc được trên ảnh.

2. **Các nhóm lỗi lặp lại nhiều nhất trên ảnh và nhãn:**
   - **Lặp lại đơn điệu tài nguyên và bố cục:** Cả 30 ảnh đều dùng duy nhất một mẫu xe buýt trắng-xanh CARLA nằm ngang gần như song song cạnh ảnh; 28/30 ảnh chỉ có đúng một mẫu người đi bộ mặc đồ nâu be (chỉ có `8a6f0943` và `e04b23dc` xuất hiện thêm người thứ hai với trang phục khác nhưng lại đứng trên vỉa hè).
   - **Lỗi va chạm hình học và đặt xe phi thực tế:** Xe buýt xuyên cột bê tông (`ba18d40f`), xuyên thân cây (`097fbf54`), cắt vào tường hoặc trụ cầu (`aa16401a`, `dc597ecd`, `a126bc19`), bánh xe leo lên mép vỉa hè/bãi cỏ (`2b359456`, `506e3c94`, `b5167bd2`, `d5f2d73a`) hoặc đỗ chĩa thẳng mũi sát vách tường đá gây lóa đèn pha (`659549ba`, `f49a4e3a`). Ngoài ra nhiều ảnh mặt đường bị lỗi phản chiếu thành các mảng ô vuông (`506e3c94`, `5b7d2bfe`, `8ebd5b5d`, `d5f2d73a`).
   - **Nhãn rác (quá nhỏ hoặc bị che gần hết):** Xuất hiện nhiều nhãn `car` chỉ còn là một vệt gầm xe siêu mảnh dưới gầm xe buýt (`2b359456` `vis=0.01`, `40394169` `vis=0.03`, `659549ba` `vis=0.03`, `a3cc7d29` `vis=0.00`, `cac46a37` `vis=0.00`, `f49a4e3a` `vis=0.09`, `3c3a5540` `vis=0.18`) hoặc chấm nhỏ ở tít xa (`d5f2d73a` `vis=1.00`). Các nhãn này gây nhiễu nghiêm trọng nếu đưa thẳng vào huấn luyện detector.

3. **Các tình huống thực tế còn thiếu (cần bù bằng tập ảnh AI hoặc vòng sinh CARLA mới):**
   - Người đi bộ (đặc biệt là **trẻ em**, người mặc áo mưa/cầm ô/đeo ba lô) đang ở trạng thái bị xe buýt che mất một nửa thân (`vis` khoảng `0.30`–`0.60`) khi bước ra từ đầu hoặc đuôi xe.
   - Đêm mưa nặng hạt thực sự có người băng qua vạch sang đường và vệt phản chiếu đèn mạnh.
   - Ô tô con di chuyển hoặc dừng ngay trên cùng làn đường phía trước xe gắn camera, cảnh giờ tan tầm đông đúc, ngõ hẹp ban ngày và điều kiện sương mù/ngược sáng.

4. **Đề xuất điều chỉnh kịch bản và quy trình lọc dữ liệu cho lần chạy sau:**
   - **Điều chỉnh đặt xe & người:** Xoay xe buýt theo góc tự nhiên dọc/chéo làn đường thay vì quay ngang tuyệt đối; thiết lập quỹ đạo người đi bộ xuất phát từ vùng khuất sau mũi hoặc đuôi xe buýt (như hướng băng vuông góc ở `9aa52ae6` kết hợp vạch sang đường ở `cac46a37`). Bắt buộc ít nhất 1–2 ô tô con nằm trong vùng quan sát trực diện của camera.
   - **Kiểm soát môi trường & va chạm:** Bật collision check để tự động loại bỏ các khung hình xe buýt giao cắt với cây, tường, trụ cầu hoặc leo vỉa hè; loại các điểm spawn trong đường hầm khỏi kịch bản S-01; tăng cường thông số mật độ hạt mưa và sương nhẹ để hiệu ứng thời tiết hiện rõ trên ảnh RGB; bổ sung thêm mẫu xe buýt và nhân vật đa dạng.
   - **Hậu kiểm lọc nhãn:** Trước khi đưa vào huấn luyện, lọc bỏ toàn bộ khung hình lỗi nặng (`ba18d40f`, `097fbf54`, `aa16401a`, `dc597ecd`) và áp dụng quy tắc loại bỏ bounding box có độ hiển thị quá thấp (`vis < 0.15`) hoặc kích thước trên ảnh quá nhỏ không đủ nhận diện bằng mắt thường.
