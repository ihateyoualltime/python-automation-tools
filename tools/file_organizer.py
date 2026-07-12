import os
import shutil



FILE_TYPES = {

    "Images": [
        ".jpg",
        ".jpeg",
        ".png",
        ".gif",
        ".webp"
    ],


    "Videos": [
        ".mp4",
        ".mkv",
        ".avi",
        ".mov"
    ],


    "Music": [
        ".mp3",
        ".wav",
        ".flac"
    ],


    "Documents": [
        ".pdf",
        ".doc",
        ".docx",
        ".txt",
        ".xlsx",
        ".pptx"
    ],


    "Archives": [
        ".zip",
        ".rar",
        ".7z"
    ]

}



def get_category(extension):


    extension = extension.lower()


    for category, extensions in FILE_TYPES.items():


        if extension in extensions:

            return category



    return "Other"





def organize_files(folder):


    moved_files = 0



    for filename in os.listdir(folder):


        file_path = os.path.join(
            folder,
            filename
        )


        if not os.path.isfile(file_path):

            continue



        extension = os.path.splitext(
            filename
        )[1]



        category = get_category(
            extension
        )



        category_path = os.path.join(
            folder,
            category
        )



        if not os.path.exists(category_path):

            os.makedirs(
                category_path
            )



        destination = os.path.join(
            category_path,
            filename
        )



        if file_path == destination:

            continue



        try:

            shutil.move(
                file_path,
                destination
            )


            moved_files += 1



        except Exception:

            continue



    return moved_files