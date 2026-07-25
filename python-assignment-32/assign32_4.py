'''write a program that copies all .txt files from one directory to another every ten minutes.
the program should:
Accept source and destination directories
validate both directories
copy only .txt files
maintain a log of copied files
avoid terminating if one file cannot be copied'''

import schedule,time,datetime
import os , shutil

def Display(src,desti):
    try:
        if not os.path.isdir(src):
            print("Invaid source directory")
            return

        if not os.path.isdir(desti):
            print("Invaide destination directory")
            return 

        log_file = "copy_log.txt"

        for foldername, subfoldername, filename in os.walk(src):
            for fname in filename:
                if fname.endswith(".txt"):
                    src_file = os.path.join(foldername,fname)
                    dest_file = os.path.join(desti,fname)

                try:
                    shutil.copy2(src_file,dest_file)

                    with open(log_file, "a") as f:
                            f.write(f"{datetime.datetime.now()} : Copied {fname}\n")

                    print(f"Copied: {fname}")

                except Exception as e:
                    with open(log_file, "a") as f:
                        f.write(f"{datetime.datetime.now()} : Failed {fname} - {str(e)}\n")

                    print(f"Error copying {fname}: {e}")

    except Exception as e:
        print("Unexpected error:", e)


def main():
    src_path = input("Enter directory name : ")

    desti_path = input("Enter destinataion path")
    
    schedule.every(5).seconds.do(Display,src_path,desti_path)
    
    while True:
        schedule.run_pending()
        time.sleep(1)
if __name__ == "__main__":
    main()