import ssl
ssl._create_default_https_context = ssl._create_unverified_context

from bing_image_downloader import downloader
import os

dataset_dir = 'dataset'

dishes = { 
    'bun_cha': 'bun cha hanoi food'
    
}

for folder_name, search_query in dishes.items():
    print(f"Đang tải ảnh cho: {folder_name}...")
    downloader.download(
        search_query,
        limit=70,  
        output_dir=dataset_dir, 
        adult_filter_off=True, 
        force_replace=False, 
        timeout=60, 
        verbose=False
    )
    
    old_path = os.path.join(dataset_dir, search_query)
    new_path = os.path.join(dataset_dir, folder_name)
    
    if os.path.exists(old_path):
        if not os.path.exists(new_path):
            os.rename(old_path, new_path)
        else:
            print(f"Lưu ý: Folder {new_path} đã tồn tại. Hãy kiểm tra thủ công.")

print("Hoàn tất! Hãy vào folder 'dataset' để lọc bớt ảnh xấu.")