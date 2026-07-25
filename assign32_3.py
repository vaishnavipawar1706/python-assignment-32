'''write a program that reads and displays the contents of specified text file every min

handle:
 file does not exist
 file is empty
 permission is denied
 file cannot be opened'''
 
import schedule,time,datetime
import os 

def Display(filename):

        try:
            if not os.path.exists(filename):
                raise FileNotFoundError
            
            with open(filename,"r")as f:
                data = f.read()
                
                if len(data) == 0:
                    print("File is empty.")
                else:
                    print("File content: ")
                    print(data)
                    
        except FileNotFoundError:
            print("Error: File does not exist.")
            
        except PermissionError:
            print("Error: Permission deined.")
        
        except OSError:
            print("Error: File cannot be opened")

def main():
    filename = input("Enter file name : ")
    
    schedule.every(5).seconds.do(Display,filename)
    
    while True:
        schedule.run_pending()
        time.sleep(1)
if __name__ == "__main__":
    main()