
import os
from datetime import datetime
import shutil
import sys


def main():

    if len(sys.argv)!=3:
        sys.exit(1)

    source_dir=sys.argv[1]
    destination_dir=sys.argv[2]
    backup_directory(source_dir, destination_dir)  


def  backup_directory(source, destination):
    try:
        if not os.path.exists(source):
            print(f"Error: Source directory '{source}' does not exist.")
            return
        if not os.path.isdir(source):
            print(f"Error: '{source}' is not a directory.")
            return
        if not os.path.exists(destination):
           try:

            os.makedirs(destination) 
            print(f"Created destination directory: {destination}")

           except Exception as e:
               print(f"Error creating destination directory: {e}")

        timestamp=datetime.now().strftime("%Y%m%d_%H%M%S")
        final_backup_path=os.path.join(destination,f"backup_{timestamp}")

        # Copy directory recursively
        shutil.copytree(source, final_backup_path)

        print(f"Backup completed successfully!")
        print(f"Source:      {source}")
        print(f"Destination: {final_backup_path}")



    except Exception as e:
        print(f"An error occurred during backup:  {e}")   


if __name__ == "__main__":
    main()


    

    