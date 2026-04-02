import os
import shutil

folder_path = input("enter the folder path to be organized: ")

file_types = {
    "Images": [".jpg",".jpeg",".png",".gif"],
    "Documents": [".pdf",".docx",".txt",".csv"],
    "Music": [".mp3",".wav"]    ,
    "Videos": [".mp4",".mkv"]
}

files = os.listdir(folder_path)

for file_name in files:
    file_path = os.path.join(folder_path, file_name)
    
    if os.path.isfile(file_path):
        file_ext = os.path.splitext(file_name)[1].lower()
        
        for folder_name, extensions in file_types.items():
            if file_ext in extensions:
                target_folder = os.path.join(folder_path, folder_name)
                
                if not os.path.exists(target_folder):
                    os.makedirs(target_folder)
                    
                    shutil.move(file_path, os.path.join(target_folder, file_name))
                    print(f"Moved: {file_name} ->{folder_name}")
                    break
                    
                
        
    