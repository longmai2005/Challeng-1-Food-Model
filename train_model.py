import ssl
import os
ssl._create_default_https_context = ssl._create_unverified_context

import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras import layers, models
import os

# CẤU HÌNH
IMG_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 10  # Tăng lên 20-30 nếu máy mạnh
DATASET_PATH = 'dataset' # Đảm bảo folder dataset nằm cùng cấp với file này

def train():
    # 1. Chuẩn bị dữ liệu & Augmentation (Tăng cường ảnh)
    train_datagen = ImageDataGenerator(
        rescale=1./255,         # Chuẩn hóa pixel về 0-1
        rotation_range=20,      # Xoay ngẫu nhiên
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,   # Lật ngang
        validation_split=0.2    # Chia 20% làm tập kiểm thử
    )

    print("Đang load dữ liệu...")
    train_generator = train_datagen.flow_from_directory(
        DATASET_PATH,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='training'
    )

    validation_generator = train_datagen.flow_from_directory(
        DATASET_PATH,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='validation'
    )

    # In ra thứ tự nhãn để dùng cho app.py (Quan trọng)
    print("Class Indices:", train_generator.class_indices)
    # Ví dụ output: {'banh_mi': 0, 'bun_cha': 1, 'pho': 2}

    # 2. Xây dựng Model (Transfer Learning)
    base_model = MobileNetV2(input_shape=IMG_SIZE + (3,), include_top=False, weights='imagenet')
    base_model.trainable = False # Đóng băng model gốc

    model = models.Sequential([
        base_model,
        layers.GlobalAveragePooling2D(),
        layers.Dropout(0.2),
        layers.Dense(3, activation='softmax') # 3 món ăn
    ])

    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

    # 3. Training
    print("Bắt đầu train...")
    history = model.fit(train_generator, validation_data=validation_generator, epochs=EPOCHS)

    # 4. Lưu Model
    model.save('food_model.h5')
    print("Đã lưu model vào file food_model.h5")

if __name__ == "__main__":
    if os.path.exists(DATASET_PATH):
        train()
    else:
        print(f"Lỗi: Không tìm thấy thư mục '{DATASET_PATH}'. Hãy tạo folder và thêm ảnh vào.")