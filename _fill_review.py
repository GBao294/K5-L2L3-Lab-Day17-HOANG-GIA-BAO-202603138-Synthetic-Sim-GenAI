from pathlib import Path
import re

notes = {
"0043cbf5.png": (
"Chập tối, mặt đường nhựa ướt có vệt phản chiếu đèn, nhà gạch đỏ bên trái và nhà nhỏ bên phải. Xe buýt trắng-xanh CARLA nằm ngang gần hết khung, đúng kiểu chắn tầm nhìn. Người đi bộ đứng giữa thân xe, thấy trọn đầu-chân, không ló ra từ sau xe. Không thấy sợi mưa; 11 car và 3 person trong metadata có bbox null nên ngoài khung hoặc bị che hết. So với S-01: xe buýt và đêm đạt, mưa chỉ còn mặt đường ẩm, mật độ giao thông trên ảnh gần như rỗng.",
"Bus #1 579×242, vis 0,99, box ôm sát thân và bánh. Person #3 42×128, vis 1,00, box khít người. Các car không có pixel nhìn thấy thì không vẽ box, đúng. Không thấy vật lớn nào thiếu nhãn.",
"Giữ khoảng cách 10–12 m nhưng xoay buýt khoảng 70° thay vì profile phẳng, và cho người bắt đầu từ sau góc đầu xe để còn frame bị che một nửa. Mưa 42 nên tăng lên khoảng 70 nếu muốn thấy hạt mưa, không chỉ đường ướt."
),
"097fbf54.png": (
"Đêm, tường đá bên phải, đèn đường hắt xuống mặt đường ướt. Tán cây xuyên qua nóc xe buýt (xe đâm vào mesh cây). Người mặc áo nâu đi sát bánh trước, thấy trọn người, không băng từ phía sau xe. Không có xe khác trong khung dù metadata có 29 car và 10 person bị che hoàn toàn.",
"Bus vis 0,94 vì lá cây che góc nóc; box vẫn bao cả xe, đúng với phần nhìn thấy. Person #3 48×145, vis 1,00, sát người. Không thiếu lớp trên vật đang thấy.",
"Bật va chạm với static mesh để buýt không spawn xuyên cây. Đưa ít nhất một xe con vào frustum phía trước, vì 29 xe trên bản đồ không vào ảnh."
),
"1351ff43.png": (
"Ngã tư đêm, cột đèn và đèn giao thông, đường ướt, xe buýt ngang khung, người đi trước giữa thân xe và thấy hết. Khung trống: chỉ 5 car và không có người thứ hai. Mưa không thành hạt, chỉ nền đường hơi bóng.",
"Bus 569×240 vis 0,99 và person 40×120 vis 1,00 đều sát vật. Một car metadata bị che hết, không box, hợp lý.",
"Thêm một xe con dừng trước ego khoảng 15 m và vạch sang đường. Giữ người này làm frame dễ, nhưng đừng để cả lô chỉ có frame dễ."
),
"1ec8b76a.png": (
"Đêm, gốc cây bên trái che mép sau xe buýt, tường và nhà bên phải, đường ướt. Người đứng gần bánh sau, thấy trọn. Có một xe con xanh ở cua bên phải, nhỏ nhưng đọc được hình dáng. 24 car và 11 person khác không lọt vào ảnh.",
"Bus vis 0,93, box đúng phần xe không bị cây nuốt hết. Person vis 1,00 sát. Car #16 129×39, vis 1,00, box ôm xe xa; cao chỉ 39 px nên giữ làm xe xa, không coi là xe phía trước theo S-01.",
"Đặt xe con cùng làn, cách 8–20 m, thay vì một xe profile ở rìa phải. Người nên đi từ sau bánh sau ra, vis khoảng 0,4 ở vài frame đầu."
),
"2b359456.png": (
"Buýt rất gần, mép trái bị cắt (x=20), người đứng giữa, nhà cao tầng và chậu cây bên phải, đường ướt. Không thấy mưa rơi. Dưới chân người có một vệt xe chỉ vài pixel.",
"Bus 713×316 vis 0,99 vẫn sát dù bị cắt khung. Person vis 1,00 ổn. Car #4 77×5, vis 0,012, chỉ là sợi pixel dưới chân — nên lọc, không đưa vào tập huấn luyện.",
"Ngưỡng lọc: bỏ box có cạnh dưới 20 px hoặc visibility dưới 0,15. Lùi camera để buýt không bị cắt sát mép và người còn bị mũi xe che."
),
"316d1bd3.png": (
"Khu nhà ở, mái đỏ và hàng rào bên phải, đường ướt, đèn hắt dưới gầm xe buýt. Một người đi ở nửa đầu xe, thấy hết. Không có xe thứ hai trong ảnh dù còn 8 car và 2 person trong metadata.",
"Bus vis 0,98 và person 44×138 vis 1,00 đều khít. Không thiếu nhãn trên vật nhìn thấy.",
"S-01 nói một số frame có người khuất sau buýt: frame này nên có người thứ hai chỉ lộ đầu hoặc vai sau mũi xe, thay vì mọi người đều vis 1,00."
),
"3c3a5540.png": (
"Frame có giao thông thật trong ảnh. Xe con cắt mép trái, nhà gạch đỏ bên phải, đèn giao thông phía xa, đường ướt. Người đứng trước cửa xe buýt, thấy trọn. Dưới chân còn một dải xe rất mỏng.",
"Bus và person sát, vis gần 1. Car #12 207×71 vis 0,94 là phần xe bị cắt bởi biên trái, nên giữ và coi là truncated. Car #7 82×18 vis 0,18 chỉ là nóc/nắp lộ dưới người — lọc hoặc để riêng nhóm che khuất, không tính là xe rõ.",
"Giữ xe mép trái. Xoay buýt để người bước ra từ vùng tối sau xe, và tắt các actor chỉ còn dưới 20 px."
),
"40394169.png": (
"Hầm / dưới cầu, tường gạch, mặt sàn bóng nước, ánh đèn tuýp chứ không phải mặt trời −8°. Buýt ngang, người gần bánh sau. Không có hạt mưa. Một box xe tí hon nằm ngang chân người.",
"Bus vis 0,99 và person vis 1,00 sát. Car #2 38×9 vis 0,03 nên bỏ. Không có vật lớn thiếu nhãn.",
"Tách hầm khỏi S-01 vì thời tiết và ánh sáng yêu cầu không còn đọc được. Nếu giữ, chỉ làm tập domain riêng và xóa box dưới 20 px."
),
"4cdef839.png": (
"Nhà trắng nhiều cục nóng bên phải, buýt ngang, người đứng trước khoảng cửa. Mặt đường khô và mờ hơn các frame ướt, ít phản chiếu. Gần như bãi đỗ chứ không phải làn đang băng qua. Hai car trong metadata không thấy.",
"Bus vis 0,99 và person 43×133 vis 1,00 sát silhouette. Không có box rác.",
"Ép precipitation để nhựa đường specular như các frame ướt, và đặt người lên vạch kẻ đường thay vì khoảng trống trước cửa xe."
),
"506e3c94.png": (
"Đường cong khu dân cư, cỏ và cây bên phải, nhà bên trái. Buýt nằm theo cung đường nên bớt giống ảnh cắt dán profile. Người gần bánh sau, đường có mảng tối. Mưa không rõ hạt.",
"Bus vis 0,98. Person 45×129 vis 1,00; đáy box hơi ăn xuống bóng chân trên mặt đường, nên kéo đáy lên sát đế giày. Không thiếu lớp.",
"Giữ góc cua này vì xe không còn là một sprite phẳng. Thêm người thứ hai trên vỉa hè bước xuống lòng đường."
),
"5b7d2bfe.png": (
"Bãi rộng, tường gạch và cây bên phải, buýt và một người. Ảnh sạch, ít xe cộ (metadata chỉ thêm 1 car). Mặt đường không đọc được mưa 42. Cùng một asset buýt Mitsubishi Fuso Rosa như cả lô.",
"Bus vis 0,99 và person 38×115 vis 1,00 sát. Không có box thừa.",
"Đếm mật độ trong frustum camera, không chỉ max 40 xe trên map. Đổi mesh người (trẻ em, ba lô) để khỏi lặp một dáng đi."
),
"6274601d.png": (
"Buýt chiếm gần hết khung (rộng 680), người sát bánh sau, chung cư cửa cuốn bên phải. Đường hơi ướt. 21 car và 13 person tồn tại trong scene nhưng buýt che khuất hết — đúng ý che tầm nhìn, nhưng người chính lại vis 1,00 nên ca nguy hiểm (người bị che) không xuất hiện.",
"Bus vis 0,98 và person 52×146 vis 1,00 sát. Các instance null không được vẽ, đúng.",
"Keyframe người từ sau cản sau: 4 frame chỉ thấy đầu và nửa thân (vis 0,3–0,6), rồi mới ra hết. Đây là thay đổi quan trọng nhất so với S-01 hiện tại."
),
"659549ba.png": (
"Đêm, tường đá và đèn bên phải bị cháy sáng, nhà phía xa bên trái, đường ướt. Người trước thân xe. Hai mảnh xe bên trái không đủ để nhận ra ô tô.",
"Bus và person ổn, vis 0,99 và 1,00. Car #17 23×29 vis 0,27 và car #2 80×6 vis 0,03 là mảnh vụn — lọc cả hai. Đèn bloom che một phần tường nhưng tường không thuộc 3 lớp.",
"Hạ cường độ đèn tường. Ngưỡng diện tích khoảng 20×20 px và vis 0,15 sẽ bỏ đúng hai car này."
),
"6b3f55f3.png": (
"Buýt ngang, người giữa thân, tường có đèn rọi bên phải, đường ướt. Xe con bên phải đọc được hình ngang, nằm ngoài vùng che của buýt. Không có xe cùng làn phía trước ego.",
"Bus vis 0,99, person vis 1,00 sát. Car #14 181×59 vis 0,97, box khít thân xe xa — giữ. Không thấy người nào thiếu box.",
"Giữ car này. Thêm một xe dừng trước đầu ego để đúng câu “một xe con phía trước” trong S-01."
),
"72f550e0.png": (
"Người đã đi tới mũi xe, gần như qua khỏi buýt, vẫn thấy trọn. Tường đá bên phải, vệt phản chiếu trên đường. Metadata có 30 car và 11 person nhưng ảnh vẫn trống — mật độ 40/20 không thể hiện trên camera.",
"Bus vis 0,98 và person 38×122 vis 1,00 sát, đáy box chạm đế giày. Không có box rác.",
"Đưa tối thiểu 3 xe vào FOV. Frame người đã ra khỏi mũi xe nên giữ làm ca “vừa hết che”, kèm frame trước đó còn bị che."
),
"8a6f0943.png": (
"Hai người thấy rõ: người đi sát bánh trước và một người cao hơn đứng trên vỉa hè bên phải (áo ba lỗ, ghế đá, bụi cây). Đây là frame hiếm có người thứ hai đúng ý S-01, nhưng người vỉa hè chưa băng qua. Đường ướt, nhà đá bên trái. Không mưa hạt.",
"Bus vis 0,98. Person #3 48×145 và person #7 53×187, cả hai vis 1,00, box sát từng người, không gộp. Nên giữ cả hai.",
"Cho người vỉa hè bước xuống lòng đường, một phần bị mũi xe che. Đổi trang phục giữa các spawn; hiện đa số frame chỉ có một bộ đồ."
),
"8ebd5b5d.png": (
"Người gần bánh sau, buýt lớn, cầu và hàng rào gạch phía sau. Đường có phản chiếu, không thấy mưa rơi. Scene rất ít actor (thêm 1 car không thấy).",
"Bus vis 0,98 và person 53×148 vis 1,00 sát. Nhãn chữ đè lên logo CARLA nhưng box không bị kéo rộng theo chữ.",
"Giữ làm frame dễ. Thêm hạt mưa và một xe con trong làn để frame không chỉ là buýt cộng một người."
),
"96ed17c4.png": (
"Buýt rất gần, rộng 726 px, người đứng giữa, hàng rào trắng và cây bên phải. Vệt sáng lớn trên mặt đường ướt. Cùng một dáng người người lớn như các frame khác.",
"Bus vis 0,99, person 52×163 vis 1,00, box khít, không ăn sang hàng rào. Không thiếu nhãn.",
"Đổi độ tuổi và tầm vóc (trẻ em, người thấp) vì S-01 đang lặp một mesh. Hàng rào là nền lặp lại của Town03, nên đổi spawn sang đoạn đường khác."
),
"9aa52ae6.png": (
"Người đang băng ngang thật: silhouette mỏng nhìn nghiêng trước cửa xe, đèn đỏ hai bên, ngã tư ướt. Đây là một trong ít frame có hướng đi vuông góc với buýt, gần kịch bản hơn các frame người đi dọc theo thành xe. Bốn car trong metadata không thấy.",
"Person #3 chỉ rộng 27 px, cao 126, vis 1,00 — box ôm đúng profile, không bị phình. Bus vis 0,99 sát. Nên giữ, dù box hẹp.",
"Lấy hướng đi vuông góc này làm quỹ đạo mặc định. Spawn một xe đang dừng đèn đỏ trong khung hình."
),
"a126bc19.png": (
"Dưới cầu cạn, vạch vàng đôi, mặt đường ướt, người ở bánh trước, cửa hàng gạch bên phải. Ánh sáng phẳng của gầm cầu, không đọc được mặt trời −8° hay mưa 42. Buýt suýt chạm mép trên.",
"Bus vis 0,99 và person 41×128 vis 1,00 sát. Chín car và năm person bị che hết, không box.",
"Đưa spawn này ra khỏi gầm cầu. Nếu muốn gầm cầu thì tách scenario, vì thời tiết yêu cầu bị che."
),
"a3cc7d29.png": (
"Đêm, đường ướt, buýt ngang, người gần bánh sau. Mép trái có mũi một xe con đang bật đèn, bị cắt khung. Dưới chân người còn một box xe gần như không có pixel.",
"Bus vis 0,98 và person vis 1,00 sát. Car #4 129×77 vis 0,58: box đúng phần nhìn thấy, nên bật occluded/truncated và giữ. Car #2 6×2 vis 0,001 phải xóa.",
"Giữ xe bị cắt làm ca khó. Quy tắc nộp nhãn: không box vật dưới khoảng 20×20 px."
),
"aa16401a.png": (
"Hầm, tường bê tông bên trái cắt đuôi buýt, đèn tuýp, không mưa. Người đứng trọn trước bánh trước. Buýt có vẻ giao cắt với tường. Ánh sáng không còn là chập tối ngoài trời.",
"Bus vis 0,86 vì tường che đuôi; box bao phần còn thấy, hợp lệ. Person 44×137 vis 1,00 sát. Không có xe trong ảnh.",
"Bật collision và loại frame xe xuyên tường. Không dùng hầm cho chỉ tiêu mưa 42, mây 66."
),
"b5167bd2.png": (
"Gầm kết cấu công nghiệp, đường ướt phản chiếu, người đứng giữa thân buýt, ghế đá bên trái và cửa kính bên phải. Một frame “dễ” điển hình của cả lô: một buýt, một người, không xe khác, không hạt mưa.",
"Bus vis 0,98 và person 49×153 vis 1,00 sát đáy giày. Không box thừa.",
"Giữ vài frame dễ như thế này, nhưng giới hạn tỷ lệ. Phần lớn 30 ảnh đang là biến thể của cùng bố cục này."
),
"ba18d40f.png": (
"Lỗi mô phỏng nặng: cột bê tông trong hầm xuyên qua giữa thân buýt, buýt không còn là một xe đỗ hợp lệ. Người đứng dính mép cột, cảnh tối, không mưa, không phải đường phố chập tối. Bánh xe và thân xe bị cột cắt làm đôi.",
"Bus vis 0,66 đúng là bị cột che; box vẫn một instance cho hai mảnh, chấp nhận được nếu giữ ảnh. Person vis 1,00 và box full-body nằm trên mặt cột — silhouette bị dính cột, không nên coi là mẫu người sạch. Không có car nhìn thấy.",
"Loại frame này khỏi tập train, hoặc chỉ để minh họa lỗi collision. Lần chạy sau: reject nếu buýt giao static mesh."
),
"cac46a37.png": (
"Frame sát kịch bản băng qua đường nhất: có vạch ngựa vằn, đường ướt, vòng xuyến, người đứng trên vạch trước buýt. Xe bên phải chỉ lộ một mảnh; gần bánh sau có box xe vài pixel. Mưa vẫn yếu.",
"Bus vis 0,99 và person 33×117 vis 1,00 sát. Car #2 3×3 vis 0,002 xóa. Car #6 57×36 vis 0,46 là mảnh thân xe mép phải — chỉ giữ nếu muốn ca che khuất, và phải bật occluded; phần thấy nhỏ, dễ nhiễu.",
"Lấy bố cục vạch sang đường này làm mặc định S-01. Tăng mưa để vạch trắng còn phản chiếu ướt. Bỏ box 3×3."
),
"d5f2d73a.png": (
"Dưới khung thép công nghiệp, buýt ngang, người giữa thân, đường có vệt sáng. Không thấy xe con thật, chỉ một chấm ở mép trái. Mưa không rõ.",
"Bus vis 0,99 và person vis 1,00 sát. Car #4 9×4 nhưng vis 1,00: cả vật chỉ là một đốm, vẫn phải lọc theo kích thước, không chỉ theo visibility.",
"Ngưỡng min 20×20 px áp dụng cả khi vis = 1. Đổi map segment để khỏi lặp gầm cầu và nhà công nghiệp."
),
"dc597ecd.png": (
"Rất tối. Tường trái cắt đuôi buýt, người là một bóng nhỏ gần bánh sau, dễ bỏ sót khi nhìn ảnh gốc. Không có hạt mưa, không có xe khác. Buýt giao với tường — cùng họ lỗi với aa16401a và ba18d40f.",
"Bus vis 0,80, box theo phần còn thấy. Person 29×131 vis 1,00 nằm trên người nhưng ảnh bị crush shadow nên mẫu appearance kém. Không thêm box nào khác.",
"Tăng exposure hoặc bật đèn pha ego. Loại frame xuyên tường. Nếu giữ người trong bóng, ghi riêng là ca low-light, đừng trộn với frame sáng mà không gắn nhãn điều kiện."
),
"e04b23dc.png": (
"Đêm khô hơn, buýt sạch, hai người khác trang phục: một người áo nâu ở bánh trước và một người áo kẻ đứng xa bên phải trên vỉa hè, không băng qua. Không thấy mưa. 22 car và 13 person khác không vào khung — mật độ map lại không thành mật độ ảnh.",
"Bus vis 0,98. Person #3 53×152 và person #29 40×92, vis khoảng 1, box tách đúng hai người. Nên giữ cả người áo kẻ dù đang ở vỉa hè.",
"Đưa người áo kẻ xuống lòng đường và thêm mưa. Lặp lại cặp trang phục khác nhau; đây là hướng đa dạng người mà lô đang thiếu."
),
"e2d4c819.png": (
"Đường thẳng, đèn giao thông bên trái, người trước bánh sau, buýt profile. Ít thời tiết, tám car không thấy. Bố cục gần như bản sao của nhiều frame trước, chỉ đổi nhà và cột đèn.",
"Bus vis 0,98 và person 40×131 vis 1,00 sát. Không box rác, không thiếu người/xe nhìn thấy.",
"Đổi model buýt, không chỉ Mitsubishi Fuso Rosa, và đổi tuổi người đi bộ. Giữ frame này làm mẫu box chuẩn vì nhãn sạch."
),
"f49a4e3a.png": (
"Một trong ít frame đọc được mưa: có sợi mưa, đường ướt, tường đá và đèn gắt bên phải, cây bên trái. Người ở phía đầu xe, thấy trọn. Một dải xe mỏng nằm dọc gầm.",
"Bus vis 0,98 và person 38×117 vis 1,00 sát. Car #2 81×11 vis 0,09 là sợi pixel — lọc. Không thiếu vật lớn.",
"Lấy thông số mưa của frame này làm chuẩn cho lần chạy sau (đường ướt cộng hạt mưa). Xóa car vis 0,09. Giữ đèn tường nhưng giảm bloom để khỏi nuốt mép xe."
),
}

summary = """- 3 vấn đề lặp lại nhiều nhất: (1) Gần như mọi frame là một xe buýt Mitsubishi Fuso Rosa nhìn ngang cộng một người lớn thấy trọn, vis person ≈ 1,00, nên ca người bị buýt che — đúng mục đích S-01 — hầu như không có. (2) Mật độ 40 xe / 20 người chỉ nằm trong metadata (bbox null); ảnh thì trống, và mưa 42 thường chỉ còn đường ẩm, trừ vài frame như `f49a4e3a`. (3) Buýt xuyên mesh tĩnh (cột ở `ba18d40f`, cây ở `097fbf54`, tường ở `dc597ecd` và `aa16401a`) và nhiều box car dưới 20 px hoặc vis < 0,15 (ví dụ `2b359456`, `40394169`, `a3cc7d29`, `d5f2d73a`).
- Tình huống còn thiếu: trẻ em bước ra từ sau buýt đang đỗ; đêm mưa nặng có người đang băng vạch; ngõ hẹp ban ngày; sương mù hoặc ngược sáng; giờ tan tầm đông người và xe; người vis 0,3–0,6; xe con cùng làn phía trước ego; ô, ba lô, tầm vóc khác nhau.
- Đề xuất kịch bản cho lần chạy sau: giữ Town03 nhưng mưa 70, sương 15, mặt trời −8°, buýt cách 10–12 m và xoay khoảng 70–90°. Quỹ đạo người bắt đầu sau thân xe, 8 frame vis 0,2–0,7 rồi mới ra hết; bắt buộc một xe con trong frustum cách 8–20 m. Loại frame buýt giao static mesh và loại hầm khỏi S-01. Lọc nhãn: bỏ box cạnh dưới 20 px hoặc vis < 0,15, trừ khi tách riêng tập che khuất. Đổi mesh người (trẻ em, trang phục khác) và thêm một model buýt nữa. Bù các ca Town03 không có bằng 5 nhóm ảnh AI G1–G5."""

path = Path("report/carla_review.md")
text = path.read_text(encoding="utf-8")
pattern = re.compile(
    r"(## \d+\. ([0-9a-f]+\.png)\n\n(?:.*\n)*?)- Hiện trạng: \n- Nhận xét nhãn: \n- Cần cải thiện kịch bản: \n",
    re.M,
)
def repl(m):
    name = m.group(2)
    hien, nhan, cai = notes[name]
    return (
        f"{m.group(1)}- Hiện trạng: {hien}\n"
        f"- Nhận xét nhãn: {nhan}\n"
        f"- Cần cải thiện kịch bản: {cai}\n"
    )
new, n = pattern.subn(repl, text)
if n != 30:
    raise SystemExit(f"replaced {n}")
new = re.sub(
    r"- 3 vấn đề lặp lại nhiều nhất: \n- Tình huống còn thiếu: \n- Đề xuất kịch bản cho lần chạy sau: \n",
    summary + "\n",
    new,
    count=1,
)
path.write_text(new, encoding="utf-8")
print("ok", n)
