import os
import shutil

source_dir = os.path.join(os.path.expanduser('~'), 'Downloads')

extensions = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
    'Documents': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx'],
    'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
    'Videos': ['.mp4', '.mkv', '.flv', '.avi', '.mov'],
    'Music': ['.mp3', '.wav', '.aac'],
    'Programs': ['.exe', '.msi', '.apk', '.dmg'],
    'Code': ['.py', '.js', '.html', '.css', '.php', '.cpp']
}

def organize_files():
    if not os.path.exists(source_dir):
        print(f"Folder tidak ditemukan: {source_dir}")
        return

    print(f"Sedang merapikan: {source_dir} ...")
    
    for filename in os.listdir(source_dir):
        file_path = os.path.join(source_dir, filename)

        if os.path.isfile(file_path):
            _, ext = os.path.splitext(filename)
            ext = ext.lower() 

            moved = False
            for category, exts in extensions.items():
                if ext in exts:
                    target_folder = os.path.join(source_dir, category)
                    
                    if not os.path.exists(target_folder):
                        os.makedirs(target_folder)
                    
                    try:
                        shutil.move(file_path, os.path.join(target_folder, filename))
                        print(f"✅ Memindahkan {filename} ke {category}")
                        moved = True
                    except Exception as e:
                        print(f"❌ Gagal memindahkan {filename}: {e}")
                    break
            
            if not moved and ext: 
                other_folder = os.path.join(source_dir, 'Others')
                if not os.path.exists(other_folder):
                    os.makedirs(other_folder)
                shutil.move(file_path, os.path.join(other_folder, filename))
                print(f"➡️  Memindahkan {filename} ke Others")

if __name__ == "__main__":
    organize_files()
    print("Selesai! Folder kamu sudah rapi.")