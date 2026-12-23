# PITA MV KARAOKE PRO

Bản nền tảng web đa thiết bị với giao diện đen-vàng. Dự án bao gồm:
- Nhập âm thanh MP3/WAV/M4A/AAC, hình ảnh và video nền.
- Nhập lời TXT/LRC/SRT; sửa từng câu và mốc thời gian.
- Xem trước đĩa than, sóng nhạc, màu lời và tỷ lệ video.
- Kết xuất MP4/WebM qua FFmpeg.wasm (trình duyệt cần tải core từ unpkg).
- Lưu tệp cấu hình dự án JSON.
- Máy chủ AI tùy chọn dùng faster-whisper để nhận diện lời tiếng Việt ở cấp câu.

## 1. Chạy thử trên máy tính

Cài Node.js LTS (khuyến nghị 20+), sau đó trong thư mục dự án:

```bash
npm install
npm run dev
```

Mở địa chỉ Vite hiển thị (thường là http://localhost:5173).

## 2. Đưa lên GitHub và chạy website

1. Tạo repository GitHub mới.
2. Giải nén ZIP, tải toàn bộ thư mục dự án lên repository.
3. Trên máy có Node.js chạy `npm install` rồi `npm run build`.
4. Đưa thư mục `dist` lên dịch vụ hosting tĩnh hỗ trợ HTTPS (Netlify, Vercel hoặc GitHub Pages).
5. Nếu dùng GitHub Pages ở đường dẫn repo con, cần cấu hình `base` trong vite.config.js tương ứng (bản hiện tại mặc định cho domain root).

## 3. Bật AI nhận diện lời

AI cần máy chủ riêng, không chạy Whisper nặng trực tiếp trong trình duyệt:
```bash
cd server
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
```
Mở web, bấm **AI ĐỒNG BỘ**, nhập URL công khai của máy chủ kèm `/api/transcribe`, ví dụ `https://your-domain/api/transcribe`.
- Máy chủ cần HTTPS khi gọi từ website HTTPS.
- Lần đầu chạy tải mô hình Whisper; mô hình `small` cần RAM/CPU tương đối. Có thể đặt `WHISPER_MODEL=base` để nhẹ hơn.
- API trả mốc thời gian theo câu. Chỉnh sửa lại trong giao diện để khớp chính xác. Đây không phải đồng bộ từng âm tiết hoàn hảo; muốn karaoke tô sáng từng từ cần thêm alignment/forced-alignment.
- Không công khai máy chủ không giới hạn: hãy thêm xác thực, giới hạn dung lượng, quota và chính sách xóa file.

## 4. Đóng gói APK Android

Cần Node.js LTS, Android Studio và Android SDK:
```bash
npm install
npm run build
npx cap add android
npx cap sync android
npx cap open android
```
Trong Android Studio:
1. Chờ Gradle sync hoàn tất.
2. Chọn Build > Build Bundle(s) / APK(s) > Build APK(s).
3. APK debug thường nằm ở `android/app/build/outputs/apk/debug/app-debug.apk`.
4. Muốn phát hành, tạo signing key và dùng Build > Generate Signed Bundle / APK.

Nếu đã tạo thư mục `android` trước đó, không chạy lại `npx cap add android`; chỉ chạy `npm run android:sync`.

## 5. Những giới hạn cần biết

- MP4/WebM xuất bằng FFmpeg.wasm có thể rất chậm hoặc hết RAM với video dài/4K; nên ưu tiên máy tính và 720p/1080p. Hỗ trợ codec phụ thuộc trình duyệt.
- Bộ xuất hiện tại ghép audio với hình nền/video/ảnh và khung hình tĩnh. Phần lời karaoke/hiệu ứng preview chưa được burn-in vào video xuất; cần bổ sung bộ render overlay/canvas hoặc filter FFmpeg để xuất đúng toàn bộ composition.
- Tách vocal, beat detection nâng cao, hiệu ứng chuyển cảnh nhiều lớp, phụ đề tô sáng từng từ, 2K/4K tối ưu và đồng bộ cloud đa thiết bị là các hạng mục nâng cấp tiếp theo, không được giả lập là đã hoàn thiện.
- Không thể cam kết AI chính xác 100%; luôn nghe rà soát và chỉnh mốc lời trước khi xuất.
