import os
import tempfile
import shutil



def clean_temp_files():


    temp_folder = tempfile.gettempdir()

    deleted = 0



    for item in os.listdir(temp_folder):


        path = os.path.join(
            temp_folder,
            item
        )



        try:


            if os.path.isfile(path) or os.path.islink(path):


                os.remove(path)

                deleted += 1



            elif os.path.isdir(path):


                shutil.rmtree(path)

                deleted += 1



        except Exception:

            continue



    return deleted