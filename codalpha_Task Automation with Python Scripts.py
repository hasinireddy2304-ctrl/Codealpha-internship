import os
import shutil

source_folder=r"C:\Users\YourUsername\Downloads"

file_types={
    "Images":[".jpg",".jpeg",".png",".gif"],
    "Documents":[".pdf",".docx",".txt",".pptx",".xlsx"],
    "Videoes":[".mp4",".mkv",".avi"],
    "Music":[".mp3",".wav"],
}

if not os.path.exists(source_folder):
    print("Error:The specified source folder does not exist.")
else:
    for file in os.listdir(source_folder):
        file_path=os.path.join(source_folder,file)

        if os.path.isfile(file_path):
            extension=os.path.splitext(file)[1].lower()
            moved=False
        
            for folder, extensions in file_types.items():
                if extension in extensions:
                    destination=os.path.join(source_folder)
                    os.makedirs(destination, exist_ok=True)
                    shutil.move(file_path,os.path.join(destination, file))
                    moved=True
                    break

            if not moved:
                other_folder=os.path.join(source_folder,"Others")
                os.makedirs(other_folder,exist_ok=True)
                shutil.move(file_path,os.path.join(other_folder,file))

print("Files organised successfully!")
     