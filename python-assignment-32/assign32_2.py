'''write python program that monitors the size of a specified file every 30 seconds
write the following details into 
    FileSizeLog.txt
        file path
        file size in bytes
        data and time
    handle the situation where the file does not exist.
'''
import schedule,time,datetime
import os
def CheckFIleSize(filepath):
    current = datetime.datetime.now() 
    
    with open("FileSizeLog.txt","a")as f:
        if os.path.exists(filepath):
            
            size = os.path.getsize(filepath)
            
            f.write(
                f"Filepath : {filepath}\n"
                f"File size : {size} bytes\n" 
                f"Date and Time : {current.strftime('%d-%m-%Y %H:%M:%S %p')}\n"
            )
            print("File created Sucessfully")
        else:
            f.write(
                            f"Filepath : {filepath}\n"
                            f"File size : File does not exist\n" 
                            f"Date and Time : {current.strftime('%d-%m-%Y %H:%M:%S %p')}\n"
                        )
            print("File does not exist")
    
def main():
    
    file_path = input("Enter file path : ")
    
    schedule.every(3).seconds.do(CheckFIleSize, file_path)
    
    while True:
        schedule.run_pending()
        time.sleep(1)
        
if __name__ == "__main__":
    main()