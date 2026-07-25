'''write a program that creates a new text file every minute
the filename should contaion the current timestamp
ex:
    file_26_07_2026_1_30_00.txt
    write the following info into the file
        Filename
        creation date
        craetion time'''

import schedule,time,datetime
import os
def Display():
    filename = "File.txt"
    
    current = datetime.datetime.now()
    name, ext = os.path.splitext(filename)
    date_time = f"{name}_{current.strftime('%d_%m_%Y_%H_%M_%S')}{ext}"  
    
    with open(date_time,"a")as f:
        f.write(
            f"Filename : {date_time}\n"
            f"Creation date : {current.strftime('%d-%m-%Y')}\n" 
            f"Creation Time : {current.strftime('%H:%M:%S ')}"
        )
    
    print("File created Sucessfully")

    
def main():
    
    schedule.every(5).seconds.do(Display)
    
    while True:
        schedule.run_pending()
        time.sleep(1)
if __name__ == "__main__":
    main()