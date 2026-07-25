'''write a program that deletes all empty files from a specified directory every hr
the program should :
    scan directory recursively
    detect files whose size is zero bytes
    delete the empty files
    store deleted file pats in a log file
    handle permission errors
    '''
import os
import time
import schedule
import datetime

def delete_empty_files(directory):
    log_file = "delete_log.txt"

    if not os.path.isdir(directory):
        print("Invalid directory path")
        return

    for foldername, subfolders, filenames in os.walk(directory):
        for file in filenames:
            file_path = os.path.join(foldername, file)

            try:
                if os.path.getsize(file_path) == 0:
                    os.remove(file_path)

                    with open(log_file, "a") as f:
                        f.write(f"{datetime.datetime.now()} : Deleted {file_path}\n")

                    print(f"Deleted: {file_path}")

            except PermissionError:
                with open(log_file, "a") as f:
                    f.write(f"{datetime.datetime.now()} : Permission denied {file_path}\n")

                print(f"Permission denied: {file_path}")

            except Exception as e:
                with open(log_file, "a") as f:
                    f.write(f"{datetime.datetime.now()} : Error {file_path} - {str(e)}\n")

                print(f"Error: {file_path} : {e}")


def main():
    dir_path = input("Enter directory path: ")

    schedule.every(1).hours.do(delete_empty_files, dir_path)

    print("Scheduler started...")

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main()