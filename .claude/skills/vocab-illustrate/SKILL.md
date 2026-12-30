---
name: vocab-illustrate
description: Format lại một file ghi chú từ vựng tiếng Anh trong Obsidian thành các thẻ callout `> [!vocab]` hiển thị 2 cột (ảnh minh họa bên trái, từ + nghĩa bên phải), tự tìm ảnh thật trên Wikimedia Commons cho từ cụ thể, và tự vẽ ảnh minh họa vector phẳng hiện đại (mặc định theme flat; ngoài ra pop, soft, story) cho từ trừu tượng hoặc từ không có ảnh thật phù hợp. Dùng khi người dùng nói "format lại file vocabulary", "thêm ảnh minh họa cho từ vựng", "tìm ảnh cho từ này", "làm giống file Test 2", hoặc đưa một file từ vựng dạng list/bullet và muốn thành thẻ có ảnh.
---

# Vocab Illustrate

Biến file từ vựng dạng list thô thành các **thẻ `> [!vocab]` có ảnh**, theo format của `02-Knowledge/Soft Skill/TOEIC/Part 4/2026 - Test 2.md`.

Thẻ là callout có sẵn của Obsidian; plugin `vocab-flashcard` (`.obsidian/plugins/vocab-flashcard/styles.css`) vẽ nó thành 2 cột và đọc nó để làm flashcard/trắc nghiệm. **Không dùng plugin Multi-Column nữa** (không sinh `--- start-multi-column`).

Công cụ nằm ở `.claude/skills/vocab-illustrate/scripts/` (viết bằng Python + Pillow; không dùng API tạo ảnh trả phí). Đường dẫn trong skill là tương đối so với thư mục skill.

## Quy trình

### 1. Đọc file đầu vào và file tham khảo
- Đọc file cần format (thường `02-Knowledge/Soft Skill/vocabulary.md`) và, nếu cần, file tham khảo để xem cú pháp thẻ.
- File cũ còn khối `--- start-multi-column` thì chuyển bằng lệnh `/Chuyển thẻ Multi-Column trong note sang thẻ từ vựng` của plugin (hoặc chuột phải thư mục → "Chuyển thẻ Multi-Column sang thẻ từ vựng"); lệnh giữ nguyên nội dung, kể cả chữ nằm ở cột ảnh.
- Lập danh sách thẻ: mỗi từ/cụm = 1 thẻ. Gộp các dòng cùng một từ (vd. `indulge` + `indulge all the senses`). Một dòng liệt kê nhiều từ (vd. `Long before - Long After - Long ago`) thì tách thành nhiều thẻ, các thẻ dùng chung ảnh và phần chi tiết.
- **Giữ ý người dùng đã viết** (nghĩa, nghĩa phụ, ghi chú, ví dụ, `<ruby>` phiên âm, `<mark>`, ảnh cũ), nhưng xếp lại theo bố cục thẻ ở bước 5. **Không chép lại nghĩa chính** xuống phần chi tiết (kiểu cũ `==nghĩa== - nghĩa phụ` hay `- (n) ==nghĩa==`): nghĩa phụ, từ loại khác, ghi chú thì viết thành dòng giải thích. Nếu một từ chỉ có ảnh mà thiếu nghĩa, có thể bổ sung nghĩa ngắn nhưng **phải báo lại** cho người dùng. Nghĩa người dùng ghi sai rõ ràng (vd. `exotic` = "cây ngoại nhập") thì sửa và báo lại.
- Tiêu đề kiểu cũ có lẫn nghĩa/loại từ (`word: nghĩa`, `word (adv) nghĩa`, `word - nghĩa`) thì **tách ra** đúng chỗ ở bước 5: từ tiếng Anh → `word`, loại từ → `pos`, nghĩa ngắn → `meaning`, phần còn lại (giải thích, ví dụ, nghĩa phụ dài) → `details`.
- Ảnh đã có sẵn trong file (`![](assets/...)`, hoặc kiểu cũ `![[...]]`) thì dùng lại, không tìm/vẽ mới. Ảnh "đầu bài" (ảnh đề thi ở trên cùng) giữ nguyên dưới tiêu đề.
- Khi người dùng nhờ "cập nhật lại" một note cũ:
  - Ảnh vẽ nào chưa phản ánh đúng từ thì vẽ lại theo bước 4 (được đổi hẳn ý tưởng), giữ cùng tên file để thẻ không phải sửa. Ảnh chụp từ Commons và ảnh người dùng tự dán thì giữ nguyên.
  - Sửa các thẻ còn sai định dạng: thiếu dòng meta hay dòng `==nghĩa==`, từ đơn thiếu `<ruby>`/IPA, cụm từ còn `<ruby>`/IPA.
  - Viết lại phần chi tiết theo bố cục mới: bỏ nghĩa lặp, thêm giải thích ngữ cảnh + 1 ví dụ (trừ từ quá dễ).
  - Mẫu đã làm xong: các note trong `02-Knowledge/Soft Skill/TOEIC/Part 7/2022/`.

### 2. Phân loại từng từ: ảnh thật hay vẽ
**Luôn ưu tiên ảnh thật có sẵn trên mạng** (Wikimedia Commons, bước 3). Chỉ khi không tìm được ảnh thật nào đúng và rõ nghĩa mới vẽ (bước 4). Người dùng đã thích ảnh vẽ, nhưng vẫn muốn dùng ảnh thật trước.
- **Danh từ/cảnh cụ thể** (nhìn là hiểu: franchise, carpentry, dehydration, savory, steak, cattle, steering wheel…) → chắc chắn có ảnh thật, tìm trước.
- **Động từ, cụm, tính từ tả được bằng một cảnh** (crowded, shake hands, short on time, fierce competition…) → vẫn thử tìm ảnh thật bằng query mô tả cảnh thấy được (vd. `"crowded train platform"`, `"horse race finish"`). Xem kỹ ảnh: có đúng nghĩa không, có rõ chủ thể không.
- **Từ thật sự trừu tượng** (formally, entail, as such, that said, tentative, reportedly…) hoặc tìm không ra ảnh phù hợp → vẽ cảnh minh họa (bước 4). Commons tìm các từ này rất kém và hay ra ảnh chính trị gia/tài liệu scan, nên chỉ thử 1–2 query rồi chuyển sang vẽ.
- Tránh ảnh có người thật nổi tiếng. Ưu tiên ảnh rõ chủ thể, không chữ lớn.

### 3. Tìm ảnh thật (Wikimedia Commons)
Chọn thư mục tạm trong scratchpad làm `WORK`. Query tiếng Anh, cụ thể, mô tả vật/cảnh thấy được (vd. `"grass-fed cattle pasture"`, không phải `"grass-fed meat"`):

```bash
python3 scripts/commons_search.py WORK slug1 "query 1" slug2 "query 2" ...
```

- Chạy tuần tự, có backoff. **Không chạy song song** (bị HTTP 429). Script tự chờ khi Commons báo "Search is currently too busy"; slug nào vẫn in `LỖI:` thì chạy lại sau, đó không phải là "không có ảnh". Nếu một slug báo 0 ứng viên hoặc lỗi 429 thì chạy lại riêng slug đó với query khác, hoặc chuyển sang vẽ.
- Mỗi slug cho ra `WORK/candidates/<slug>_sheet.jpg` (lưới ảnh đánh số #0…#7). **Dùng Read để xem ảnh**, chọn số tốt nhất.
- **Ảnh chụp phải tự nói ra nghĩa.** Trước khi chốt, tự hỏi: "không có chú thích thì nhìn ảnh có đoán ra từ này không?" Lần soát 12/2026 phải thay 260 ảnh chụp chỉ "có liên quan". Các kiểu sai hay gặp:
  - Từ chỉ **người** (attendee, caterer, scriptwriter…) mà ảnh chỉ có đồ vật hay căn phòng: phải thấy người đó đang làm việc của họ.
  - Từ chỉ **hành động** (load, retrieve, hand out…) mà ảnh chỉ có nơi chốn hoặc vật nằm yên: phải thấy hành động.
  - **Tính từ, trạng từ** (spacious, tidy, wildly…) mà ảnh chỉ có vật mang tính chất đó, không có gì làm nổi tính chất ấy lên.
  - Ảnh đúng từ nhưng **sai nghĩa** của thẻ, chủ thể quá nhỏ, tài liệu scan toàn chữ, ảnh có dấu chìm (watermark).

  Không có ảnh nào đạt thì vẽ (bước 4), đừng dùng tạm.
- Chốt ảnh và đổi sang webp vào thư mục assets:

```bash
python3 scripts/commons_pick.py WORK "<thư mục assets>" slug1:0 slug2:6
```

Output: `vocabulary-<slug>.webp` (960px) và `WORK/credits.json` (tên file gốc + giấy phép).

### 4. Vẽ ảnh minh họa (theme `flat`)
**Mặc định cho mọi ảnh vẽ: theme `flat`** (vector phẳng hiện đại, có nhân vật, màu trơn, không viền). Người dùng đã thử `story` (có khối, bối cảnh thật) và kiểu tranh khắc cũ rồi chọn `flat`: đừng tự đổi. Mọi ảnh vẽ trong `TOEIC/` đã theo theme này (12/2026). Theme khác chỉ dùng khi người dùng yêu cầu: `pop` (tươi, má hồng, nền kem), `soft` (viền xám mảnh, giống LanGeek), `story`.

**Tiêu chí số một: ảnh phản ánh đúng từ.** Che chữ đi, người xem vẫn đoán ra nghĩa trong thẻ (đúng nghĩa của câu ví dụ, không phải nghĩa khác của từ đó).

#### Kho có sẵn
- `scripts/props.py` (nạp luôn `toon.py`): nhân vật, đồ vật, bối cảnh dựng sẵn. Xem hết chữ ký hàm: `grep -hE "^def " scripts/props.py`.
  - **Người**: `who(c, tên, x, y chân, cao, tay trái ảnh, tay phải ảnh, mặt, look=-1..1, role=, hat_=, lanyard=, legs=, lean=)`. Tên trong `CAST` (`an bo cy di eva fay gus hal ivy jo kim leo max nan pop`, trẻ em `boy girl kid`), tay trong `ARM` (`down hip wave cheer point give take hold chin cheek head shrug pray phone read thumb clap…`) hoặc `(dx, dy, kiểu[, độ[, phía khuỷu ±1]])`, vai trong `ROLE` (`suit lady chef worker doctor waiter guard clerk grad farmer mechanic cleaner artist`). Mặt: `smile happy laugh worried sad surprised angry pain think sleep cry confused tired love shout…`. Trả về `hands`, `head`, `top`, `u` để đặt đồ vào tay.
  - `behind(c, tên, x, mặt bàn, cao, …)`: người đứng sau bàn (vẽ trước, rồi `desk` đè lên). `bust`: chân dung tròn. `lying`: nằm. `lotus`: ngồi khoanh chân. `sitside`: ngồi nhìn ngang. `ride`: đi xe đạp/xe máy. `crowd`: đám đông nhìn từ sau. `sip(c, f, "glass"|"bottle")` đưa ly/chai vào đúng miệng (tay dùng `SIP`), `mouth(f)` cho vị trí miệng.
  - **Cầm đồ cho đúng**: `carry(c, tên, x, y, cao, rộng đồ, lambda X, Y: …)` bưng thùng/sách bằng hai tay, `strum` chơi ghi-ta, `regrip(c, f, 0|1)` vẽ lại bàn tay đè lên cán vừa vẽ, `luggage(…, top=y bàn tay)` kéo va li.
  - **Nền**: `blob` (mảng nhạt), `full`, `split` (chia đôi so sánh), `room`, `outdoor`, `stage`, `city`, `night`, `road`.
  - **Đồ vật**: khoảng 200 món (máy móc, giấy tờ, xe cộ, nhà cửa, đồ ăn, thú vật, ký hiệu `okc noc ban tick qm star heart`, bong bóng `say thought`, mũi tên `leader curve`). `with turn(c, x, y, độ):` xoay, `mirror` lật, `zoom` phóng.
- `scenes/*.py`: 1014 cảnh của `TOEIC/`, mỗi cảnh ghi sẵn từ, nghĩa và đường dẫn ảnh. **Tìm cảnh gần nghĩa để tham khảo trước khi viết**: `grep -n "^# .*hoãn" scenes/*.py`. Muốn sửa ảnh cũ thì sửa đúng cảnh đó.
- `scripts/scenes_toon.py`: 46 cảnh của `Part 7/2027/2027 - Test 1`, viết bằng `toon.py` thuần.

#### Cách làm
1. Với mỗi từ, viết ra **một khoảnh khắc** lấy từ nghĩa và câu ví dụ: ai, đang làm gì, ở đâu, cảm thấy thế nào. Với từ trừu tượng, chọn một trong các khuôn: so sánh trước/sau hoặc đúng/sai (`split`), cái nổi bật giữa đám giống nhau, chuỗi bước có đánh dấu bước đang nói tới, vật ẩn dụ (cầu, cân, mảnh ghép). Không cần giữ bố cục của ảnh cũ.
2. Thêm cảnh vào `scenes/<nhóm>.py` (note mới thì tạo file mới, dòng đầu `from common import *`):

```python
# retrieve = lấy lại, tìm lại
@s("Part 4/2024/assets/vocabulary-retrieve.webp")
def _(c):
    room(c)
    f = who(c, "kim", 250, 580, 430, "low", "low", "love", look=.6)
    ...
```

3. Vẽ thử rồi **Read** lưới ảnh, sửa, vẽ lại; ưng mới ghi vào vault:

```bash
python3 scripts/render_scenes.py <tmp> retrieve argue            # ra <tmp>/sheet.png, báo tay/đầu bị mép khung cắt
python3 scripts/render_scenes.py <tmp> retrieve argue --install  # ghi vào TOEIC/<đường dẫn ảnh>
```

4. Chạy bộ soát tự động: nó tìm mặt bị che, thân người lơ lửng, chữ bị đè, chữ làm lộ đáp án, rồi cắt cận cảnh từng chỗ nghi ngờ. Nhiều chỗ là cố ý (kính râm, dấu gạch bỏ), xem ảnh cắt rồi quyết định:

```bash
python3 scripts/check_scenes.py <tmp> retrieve argue   # bỏ tên thì soát mọi cảnh; Read <tmp>/check.png
```

5. Làm nhiều ảnh thì chia lô khoảng 45 cảnh, xem lưới từng lô. Xong hết thì soát thêm một lượt "ảnh có nói đúng từ không" trên bảng ghi sẵn từ, nghĩa và câu ví dụ dưới mỗi ảnh (cả ảnh chụp lẫn ảnh vẽ), ảnh nào không đạt thì làm lại:

```bash
python3 scripts/review_sheets.py <tmp> "<note.md hoặc thư mục>"   # ra <tmp>/S01.png, S02.png... (20 ảnh một bảng)
```

#### Quy tắc bố cục
- **Không có băng rôn/tiêu đề ghi từ vựng hay định nghĩa**, không ghi nghĩa tiếng Việt lên ảnh. Tránh ghi lại chính từ đang học, vì ảnh còn hiện trong chế độ trắc nghiệm nên chữ sẽ lộ đáp án. Chữ thuộc về cảnh thì được (biển "SALE", số trên đồng hồ, giá "$2") nếu giúp hiểu nghĩa.
- Có hồn: nhân vật có cảm xúc đúng tâm trạng, nhìn (`look`) về phía vật chính, tay chạm hoặc hướng vào vật đang dùng. Tránh người đứng thẳng cạnh một biểu tượng. Đổi nhân vật giữa các ảnh gần nhau.
- Một ý chính, to, ở giữa. Bớt chi tiết phụ: ảnh trong thẻ chỉ rộng khoảng 350 px.

#### Lỗi hay gặp khi xem lại
- Đồ vật, bong bóng thoại, mũi tên hay chính bàn tay đè lên mặt người; người che mất biển hiệu; chữ đè chữ.
- Người nửa thân mà không có bàn, bục, xe che mép dưới: nhìn như bị cắt ngang lơ lửng. Bỏ `legs="none"` để chân chạy ra khỏi khung, hoặc vẽ vật che **sau** người.
- Bàn tay gập ngược ở cổ tay: tư thế gọi theo tên trong `ARM` tự soi gương cho tay trái, còn `độ` ghi trong tuple là góc tuyệt đối trên ảnh (0 = sang phải, -90 = lên). Tay trái duỗi ra ngoài thì ghi khoảng -165, không phải -15.
- Đồ vật bay cạnh tay mà không ai cầm: lấy vị trí từ `f["hands"]`, vẽ đồ tại đó rồi `regrip` cho ngón tay ôm lên cán. Hai tay chống nạnh hai bên cái thùng không phải là bưng: dùng `carry`.
- Cầm ngược đầu: `brush` và `pen` nhận (x, y) là **đầu cọ, ngòi bút**, còn `hammer wrench shovel` nhận (x, y) là **chỗ tay cầm**. Muốn tay cầm cán cọ thì đặt đầu cọ cách tay một đoạn L và quay thêm 180°.
- Người ngồi (`legs="sit"`) mà không có ghế: nhìn như người chân ngắn đang đứng. Vẽ ghế, sofa, thùng hay khúc gỗ **trước** người (mặt ghế cao khoảng 1/4 chiều cao người), hoặc dùng `lotus`, `sitside`. Xe lăn: `sitside` rồi `wheelchair`.
- Áo cùng màu với vật đang cầm hoặc nền sát bên: hai hình dính thành một khối, đổi màu một bên.
- Tay hoặc đầu bị mép khung cắt: giữ người trong khoảng x = 90–700, tay phía mép để `hip` hoặc `down`.
- Người trông như gặp nạn ngoài ý muốn (dây thừng thẳng trên đầu trông như treo cổ): bỏ ngay, đổi ý khác.
- `chart` nhận giá trị 0..1. `pie` một phần duy nhất bị hở: dùng `oval`. `glow` phải vẽ **trước** người. `line` không có `closed`: dùng `stroke`.
- Vật màu trắng chìm vào nền trắng: thêm viền `LINE` hoặc dùng xám xanh nhạt. Vật vẽ riêng nhớ có mặt bàn hoặc `ground`.
- Font không có vài ký tự lạ (chỉ số dưới, dấu `·`): sẽ ra ô vuông.

#### Kiểu cũ: tranh khắc tô màu (chỉ khi người dùng yêu cầu)
Người dùng chê kiểu này "không có hồn", ảnh trong `TOEIC/` đã được thay hết. Mã còn giữ: `scripts/paint.py` (`Canvas`), `scripts/parts.py` (người, đồ vật), cảnh mẫu trong `scenes_example.py`, `scenes_more.py`, `scene_yummy.py`; xem docstring đầu mỗi file. Ghép lưới xem trước bằng `scripts/contact_sheet.py`.

### 5. Dựng file markdown
Tạo `cards.json` (đúng thứ tự file gốc), mỗi thẻ có các trường `word, reading, pos, ipa, meaning, details, img`:

```json
[{"word": "hastily", "reading": "hây(s) tờ ly", "pos": "adv", "ipa": "ˈheɪstəli",
  "meaning": "một cách hấp tấp, vội vàng",
  "details": ["- Học từ của *haste*; hay mang ý chê: làm vội nên dễ sai sót.",
              "EX He hastily signed the contract. || Anh ấy **vội vàng** ký hợp đồng."],
  "img": "vocabulary-hastily.webp"},
 {"word": "look into", "pos": "phr v", "meaning": "xem xét kỹ, tìm hiểu, điều tra",
  "details": ["- Hay gặp khi **trả lời khiếu nại**: *We will look into the problem*.",
              "EX We will look into the billing error. || Chúng tôi sẽ **xem xét** lỗi hóa đơn."],
  "img": "vocabulary-lookinto.webp"},
 {"word": "toaster", "reading": "tâu(s) tơ", "pos": "n", "ipa": "ˈtoʊstɚ",
  "meaning": "máy nướng bánh mì", "img": "vocabulary-toaster.webp"}]
```

**Bắt buộc với mọi thẻ:** `word`, `pos`, `meaning`; với **từ đơn** thì thêm `reading` và `ipa`. Thiếu trường nào, `pos` ngoài danh sách, hay phần chi tiết lặp lại nghĩa chính, script báo lỗi kèm danh sách thẻ sai và không ghi file.

- `word`: chỉ từ/cụm tiếng Anh, giữ nguyên chữ hoa/thường của người dùng. **Không** chứa nghĩa, loại từ, `:` hay thẻ `<ruby>` (script tự bọc `<ruby>`).
- **Từ đơn hay cụm:** `word` có dấu cách (cụm từ, phrasal verb, idiom, cả câu: `look into`, `around the clock`, `life jacket`, `We're backed up with…`) là **cụm**: **không** có đọc lái và IPA. Tiêu đề để chữ thường (không `<ruby>`), dòng meta chỉ có `(pos)`. Từ có gạch nối (`well-rounded`, `artist-in-residence`) vẫn là từ đơn. Lỡ điền `reading`/`ipa` cho cụm thì script tự bỏ và cảnh báo.
- `reading` (chỉ từ đơn): phiên âm đọc lái tiếng Việt, theo quy tắc của skill `custom-ipa`. Từ đã có `<ruby>word<rt>…</rt></ruby>` thì **giữ nguyên phần `<rt>` của người dùng**; chỉ tự tạo khi từ chưa có.
- `pos`: đúng một giá trị trong danh sách cố định `n`, `v`, `adj`, `adv`, `prep`, `conj`, `pron`, `det`, `phr v` (phrasal verb), `phr` (cụm từ/collocation), `idiom`. Nhãn cũ như `n phr.`, `noun`, `verb phrase` phải đổi về danh sách này (vd. `give up` → `phr v`).
- `ipa` (chỉ từ đơn): phiên âm IPA giọng Mỹ (General American), ký hiệu kiểu Cambridge US, không có dấu chấm tách âm tiết, vd. `ˈwɑːt̬ɚˌkʌlɚ`. Không cần gõ `/ /`, script tự thêm.
- `meaning`: **đúng một** dòng nghĩa tiếng Việt ngắn (≤ ~60 ký tự), nhiều nghĩa gần nhau cách bằng `, ` hoặc `; `. Không gõ `==`, script tự bọc. Trắc nghiệm và gõ từ của plugin luôn lấy dòng này.
- `details` (tùy chọn): chuỗi có `\n` hoặc mảng dòng. Bố cục cố định (mẫu: thẻ `staged reading` trong `2022 - Test 4.md`):
  1. **Giải thích ngữ cảnh**: 1–2 gạch đầu dòng ngắn. Nội dung: hay gặp ở đâu (thông báo, quảng cáo, email công việc…), sắc thái, cấu trúc đi kèm, điểm dễ nhầm, nghĩa phụ/từ loại khác (`Nghĩa khác: (v) …`). In đậm ý chính, được dùng `<mark>`.
  2. **Đúng 1 ví dụ**, viết `EX câu tiếng Anh || câu dịch` (script đổi thành callout `[!example]` lồng trong thẻ: câu tiếng Anh làm tiêu đề, dòng dưới là câu dịch, in đậm phần tương ứng với từ; chế độ **Gõ nâng cao** của plugin đọc câu ví dụ từ đúng dấu này). Câu ví dụ nên theo ngữ cảnh TOEIC (công sở, thông báo, du lịch, mua bán). Người dùng đã có sẵn ví dụ thì dùng ví dụ đó. Chỉ giữ 2 ví dụ khi người dùng đã viết sẵn 2 câu cho 2 cách dùng khác nhau.
  - **Không lặp lại nghĩa chính** trong details (không `==nghĩa==` lần nữa, không gạch đầu dòng chỉ nhắc lại nghĩa).
  - **Từ quá dễ** (từ cơ bản hoặc vật cụ thể nhìn ảnh là hiểu: `apply`, `discover`, `toaster`, `life jacket`, `desert`…) thì **bỏ trống `details`**: không giải thích, không ví dụ. Chỉ giữ một dòng giải thích khi người dùng đã tự ghi chú gì đó cho từ ấy.
- `img` (tùy chọn): tên file ảnh.
- Nhiều từ dùng chung một tiêu đề cũ (vd. `Long before - Long After - Long ago`) thì mỗi từ một thẻ, lặp lại cùng `img` và `details`.
- Script vẫn nhận thẻ kiểu cũ `{"img", "head", "body"}` (ghi y nguyên, có cảnh báo) để chạy lại `cards.json` cũ; thẻ mới luôn dùng các trường ở trên.

```bash
python3 scripts/build_md.py cards.json "<file đích>.md" --title "# Lần 1" --header-image "<ảnh đầu bài>.webp"
```

Script sinh mỗi thẻ một callout:

```markdown
> [!vocab] <ruby>hastily<rt>hây(s) tờ ly</rt></ruby>
> ![](assets/vocabulary-hastily.webp)
>
> (adv) /ˈheɪstəli/
> ==một cách hấp tấp, vội vàng==
>
> - Học từ của *haste*; hay mang ý chê: làm vội nên dễ sai sót.
>
> > [!example] He hastily signed the contract.
> > Anh ấy **vội vàng** ký hợp đồng.

> [!vocab] look into
> ![](assets/vocabulary-lookinto.webp)
>
> (phr v)
> ==xem xét kỹ, tìm hiểu, điều tra==
>
> - Hay gặp khi **trả lời khiếu nại**: *We will look into the problem*.
>
> > [!example] We will look into the billing error.
> > Chúng tôi sẽ **xem xét** lỗi hóa đơn.
```

- Tiêu đề: từ đơn là `<ruby>từ<rt>đọc lái</rt></ruby>`, cụm/câu là chữ thường. Không có nghĩa, loại từ hay `:`.
- Dòng meta (`(pos) /ipa/` cho từ đơn, `(pos)` cho cụm) ngay sau ảnh (hoặc ngay sau tiêu đề nếu không có ảnh), rồi dòng `==nghĩa==`. Phần chi tiết (nếu có) đứng sau một dòng `>` trống, ví dụ cách phần giải thích một dòng `>` trống. Mỗi câu ví dụ là một callout `> > [!example] câu tiếng Anh` + `> > câu dịch`; 2 ví dụ thì cách nhau một dòng `>` trống. Không viết ví dụ kiểu dòng in đậm `**câu**` (plugin không nhận ra).
- Sửa thẻ trong note có sẵn mà không dựng lại cả file: đọc các callout, đổi trường, rồi ghi lại từng thẻ bằng `callout(card)` của `build_md.py` (`import build_md`; `build_md.check(cards)` để kiểm tra trước). Như vậy phần ngoài thẻ (tiêu đề, ảnh đầu bài, khoảng trống) giữ nguyên.
- Dòng `>` trống ngay sau ảnh là **bắt buộc**: thiếu nó thì ảnh và nghĩa dính thành một đoạn, plugin không tách được ảnh sang cột trái.
- Mọi dòng của thẻ đều bắt đầu bằng `>` (dòng trống trong thẻ là `>`). Giữa 2 thẻ chỉ cần **1 dòng trống** (không có dòng trống thì 2 thẻ bị gộp làm một).
- Không ghi kích thước ảnh (`|238x310`), để thẻ tự co theo cột.
- Thêm thẻ bằng tay trong Obsidian: gõ `/Chèn thẻ từ vựng` (bôi đen từ trước thì từ đó thành tiêu đề), `/Chèn câu ví dụ` cho câu ví dụ.

### 6. Kiểm tra và báo cáo
- Số dòng `> [!vocab]` = số thẻ, không còn `--- start-multi-column` nào; mọi `![](assets/...)` trỏ tới file có thật (đường dẫn tương đối tính từ thư mục của note).
- Mỗi thẻ có ảnh thì dòng ngay sau ảnh là `>` trống; giữa các thẻ có dòng trống.
- Kiểm tra định dạng từng thẻ:
  - Từ đơn: tiêu đề `> [!vocab] <ruby>word<rt>reading</rt></ruby>` và dòng meta `> (pos) /ipa/` (IPA không rỗng, không có dấu chấm).
  - Cụm/câu: tiêu đề `> [!vocab] word` (không `<ruby>`) và dòng meta `> (pos)` (không IPA).
  - Phần `word` không có chữ tiếng Việt và không có `:`; pos thuộc danh sách cố định (`n|v|adj|adv|prep|conj|pron|det|phr v|phr|idiom`).
  - Có **đúng một** dòng nghĩa `> ==…==` ngay sau dòng meta; phần chi tiết không nhắc lại nghĩa đó bằng `==…==`.
  - Thẻ không phải từ quá dễ có dòng giải thích và 1 câu ví dụ dạng `> > [!example]`; `grep -nE '^> \*\*.+\*\*  $' file` không ra dòng nào (không còn ví dụ kiểu in đậm cũ).
  - Có thể soát nhanh: `grep -nE '^> \[!vocab\] [^<]*$' file` chỉ ra các cụm (có dấu cách), `grep -nE '^> \[!vocab\] <ruby>[^<]* ' file` không ra dòng nào (từ đơn không có dấu cách), và `grep -nE '^> \[!vocab\].*(:|</ruby>.)' file` không ra dòng nào.
- Obsidian lấy attachment tại `./assets` cạnh note (`attachmentFolderPath`), nên ảnh đặt trong `assets/` cùng cấp với file đích. Vault dùng link markdown chuẩn (`useMarkdownLinks`), không dùng wikilink: viết `![](assets/<tên file>)`, tên có dấu cách hoặc dấu tiếng Việt thì mã hóa `%20`… (script `build_md.py` tự làm).
- Báo lại người dùng: bao nhiêu ảnh thật / ảnh vẽ / ảnh cũ, nghĩa nào bạn tự thêm, và **giấy phép ảnh Commons** (thường CC BY / CC BY-SA, cần ghi nguồn nếu chia sẻ công khai; tên file gốc trong `credits.json`).

## Lưu ý
- Tải ảnh từ web là việc người dùng đã yêu cầu rõ khi gọi skill này; chỉ tải từ Wikimedia Commons, mỗi ảnh vào thư mục tạm riêng, không chạy file tải về.
- Script cần Pillow. Nếu `python3 -c "import PIL"` báo thiếu thì tạo venv trong scratchpad (`python3 -m venv <tmp>/venv && <tmp>/venv/bin/pip install Pillow`) và chạy script bằng python đó.
- Đặt tên ảnh `vocabulary-<slug>.webp`, slug không dấu, chữ thường, không trùng nhau trong thư mục assets.
