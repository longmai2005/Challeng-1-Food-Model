import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image, ImageOps
import json

# CẤU HÌNH
MODEL_PATH = 'food_model.h5'
JSON_PATH = 'food_info.json'
CLASS_NAMES = ['banh_mi', 'bun_cha', 'pho'] # Lưu ý: Phải đúng thứ tự alphabet như folder dataset

# 1. Load Model & Data (Dùng cache để app chạy nhanh)
@st.cache_resource
def load_my_model():
    return tf.keras.models.load_model(MODEL_PATH)

@st.cache_data
def load_food_info():
    with open(JSON_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)

# 2. Hàm xử lý ảnh trước khi đưa vào AI
def preprocess_image(image):
    size = (224, 224)
    image = ImageOps.fit(image, size, Image.Resampling.LANCZOS) # Crop ảnh vuông đẹp
    img_array = np.array(image)
    img_array = img_array / 255.0 # Chuẩn hóa về 0-1 giống lúc train
    img_array = np.expand_dims(img_array, axis=0) # Thêm chiều batch (1, 224, 224, 3)
    return img_array

# 3. Giao diện Web (Streamlit)
st.set_page_config(page_title="Vietnamese Food AI", page_icon="🍜")

st.title("🍜 AI Nhận Diện Món Ăn Việt")
st.write("Hệ thống nhận diện món ăn, thành phần và tính lượng Calo.")

# Load tài nguyên
try:
    model = load_my_model()
    food_info = load_food_info()
except Exception as e:
    st.error(f"Lỗi: Chưa có file model hoặc json. Hãy chạy train_model.py trước! ({e})")
    st.stop()

# Sidebar chọn chế độ
option = st.sidebar.radio("Chọn nguồn ảnh:", ("Tải ảnh lên (Upload)", "Dùng Camera"))

image = None

if option == "Tải ảnh lên (Upload)":
    uploaded_file = st.file_uploader("Chọn ảnh món ăn...", type=["jpg", "png", "jpeg"])
    if uploaded_file is not None:
        image = Image.open(uploaded_file)

elif option == "Dùng Camera":
    camera_image = st.camera_input("Chụp ảnh món ăn của bạn")
    if camera_image is not None:
        image = Image.open(camera_image)

# Xử lý khi có ảnh
if image is not None:
    # Hiển thị ảnh
    st.image(image, caption='Ảnh món ăn', use_container_width=True)
    
    with st.spinner('AI đang phân tích...'):
        # Dự đoán
        processed_img = preprocess_image(image)
        prediction = model.predict(processed_img)
        score = tf.nn.softmax(prediction[0])
        
        # Lấy nhãn có xác suất cao nhất
        class_index = np.argmax(prediction)
        class_name = CLASS_NAMES[class_index]
        confidence = np.max(prediction)

    # Ngưỡng tin cậy (Threshold)
    if confidence > 0.6: # Nếu AI chắc chắn trên 60%
        info = food_info.get(class_name, {})
        
        st.success(f"Kết quả: **{info.get('name', class_name)}** (Độ tin cậy: {confidence*100:.1f}%)")
        
        # Hiển thị thông tin chi tiết (Bonus point)
        col1, col2 = st.columns(2)
        
        with col1:
            st.warning("🥗 Thành phần chính:")
            for ing in info.get('ingredients', []):
                st.write(f"- {ing}")
                
        with col2:
            st.info("🔥 Thông tin dinh dưỡng:")
            st.metric(label="Lượng Calo ước tính", value=info.get('calories', 'N/A'))
            st.write(f"_{info.get('tip', '')}_")
            
    else:
        st.error("⚠️ Không nhận diện được món ăn này. Vui lòng thử lại với góc chụp rõ hơn hoặc món ăn khác.")