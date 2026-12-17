import shutil
from pathlib import Path

TARGET_FOLDER = Path.home() / 'Downloads'

FILE_CATEGORIES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.webp'],
    'Documents': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx', '.csv'],
    'Videos': ['.mp4', '.mkv', '.avi', '.mov'],
    'Audio': ['.mp3', '.wav', '.aac'],
    'Archives': ['.zip', '.rar', '.7z', '.tar'],
    'Programs': ['.exe', '.msi', '.apk']
}

def organize_folder():
    if not TARGET_FOLDER.exists():
        print('Folder not found!')
        return
    moved_count = 0
    for item in TARGET_FOLDER.iterdir():
        if item.is_dir():
            continue
        extension = item.suffix.lower()
        destination_folder_name = 'Others'
        for category, extensions in FILE_CATEGORIES.items():
            if extension in extensions:
                destination_folder_name = category
                break
        dest_dir = TARGET_FOLDER / destination_folder_name
        dest_dir.mkdir(exist_ok=True)
        dest_path = dest_dir / item.name
        if dest_path.exists():
            dest_path = dest_dir / f'copy_{item.name}'
        shutil.move(str(item), str(dest_path))
        print(f'Moved: {item.name} -> {destination_folder_name}/')
        moved_count += 1
    print(f'Done! Organized {moved_count} files.')

if __name__ == '__main__':
    organize_folder()
