# 🍜 Vietnamese Food Recognition AI

> Hệ thống nhận diện món ăn Việt Nam sử dụng Deep Learning (MobileNetV2) và hiển thị thông tin dinh dưỡng.

## 📖 Giới thiệu (Overview)
Dự án này là một ứng dụng Web App tích hợp AI, cho phép người dùng nhận diện 3 món ăn phổ biến của Việt Nam: **Phở, Bánh Mì, Bún Chả**.

Hệ thống sử dụng kỹ thuật **Transfer Learning** với kiến trúc **MobileNetV2** để đạt độ chính xác cao trên thiết bị cấu hình thấp. Ngoài việc nhận diện, ứng dụng còn cung cấp thông tin về thành phần nguyên liệu và lượng Calo ước tính.

## 🚀 Tính năng chính (Key Features)
- 📸 **Nhận diện qua Camera:** Chụp ảnh trực tiếp từ Webcam laptop/điện thoại.
- 📂 **Upload ảnh:** Hỗ trợ tải ảnh từ thư viện máy.
- 🧠 **AI chính xác:** Phân loại giữa Phở, Bánh Mì, Bún Chả.
- 📊 **Thông tin dinh dưỡng:** Hiển thị thành phần và Calo (Bonus point).
- 🛡️ **Ngưỡng tin cậy (Confidence Threshold):** Tự động cảnh báo nếu ảnh không rõ hoặc không phải món ăn.

## 🛠️ Công nghệ sử dụng (Tech Stack)
- **Ngôn ngữ:** Python 3.10+
- **Core AI:** TensorFlow / Keras (MobileNetV2)
- **Web Framework:** Streamlit
- **Data Tool:** Bing Image Downloader
- **Image Processing:** PIL (Pillow), Numpy

## 📂 Cấu trúc dự án (Project Structure)
```text
FoodAI_Project/
├── dataset/                   # Thư mục chứa dữ liệu ảnh (Train data)
│   ├── banh_mi/
│   ├── bun_cha/
│   └── pho/
├── models/                    # Chứa file model sau khi train (food_model.h5)
├── app.py                     # Source code chính của Web App
├── train_model.py             # Script huấn luyện mô hình AI
├── get_data.py                # Script tự động tải ảnh từ Bing
├── food_info.json             # Cơ sở dữ liệu về dinh dưỡng
├── requirements.txt           # Danh sách thư viện cần thiết
└── README.md                  # Tài liệu hướng dẫn
```
## ⚙️ Cài đặt & Hướng dẫn sử dụng (Installation & Usage)
Bước 1: Chuẩn bị môi trường

Khuyên dùng môi trường ảo (Virtual Environment) để tránh lỗi xung đột.

# Clone dự án (nếu có) hoặc tạo folder
mkdir FoodAI_Project
cd FoodAI_Project

# Tạo môi trường ảo
python3 -m venv venv

# Kích hoạt môi trường (Mac/Linux)
source venv/bin/activate
# Kích hoạt môi trường (Windows)
.\venv\Scripts\activate
Bước 2: Cài đặt thư viện

pip install -r requirements.txt
pip install bing-image-downloader
Bước 3: Chuẩn bị dữ liệu (Data Pipeline)

Tải dữ liệu tự động từ internet:

python3 get_data.py

Lưu ý quan trọng: Sau khi tải xong, hãy vào thư mục dataset/ và xóa các ảnh lỗi, ảnh hoạt hình thủ công để Model học chuẩn xác nhất.

Bước 4: Huấn luyện mô hình (Training)

Chạy lệnh sau để train AI. Quá trình này mất khoảng 2-5 phút tùy cấu hình máy.

python3 train_model.py

Output: File food_model.h5 sẽ được tạo ra.

Bước 5: Chạy ứng dụng (Deployment)

Khởi động Web App:

# Lệnh chuẩn
streamlit run app.py

# Hoặc nếu lỗi command not found (đặc biệt trên Mac)
python3 -m streamlit run app.py

Truy cập đường dẫn: http://localhost:8501 trên trình duyệt.

🐛 Khắc phục lỗi thường gặp (Troubleshooting)
1. Lỗi SSL Certificate trên Mac

Nếu gặp lỗi SSL: CERTIFICATE_VERIFY_FAILED khi tải ảnh hoặc train model:

Cách 1: Vào Applications/Python 3.x/ chạy file Install Certificates.command.

Cách 2: Thêm đoạn code sau vào đầu file .py:

import ssl

ssl._create_default_https_context = ssl _create_unverified_context

2. Streamlit không bật Camera

Hãy chắc chắn bạn đã cấp quyền truy cập Camera cho trình duyệt.

Nếu chạy trên Chrome bị chặn, hãy thử mở bằng Firefox hoặc Safari.


## 👨‍💻 Author
Mai Phuoc Long

Student at Computer Science and Engineering

Project: Food Recognition System