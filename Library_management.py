import os 
from datetime import datetime
BOOK_FILE = "books.txt"
STUDENT_FILE = "students.txt"
ISSUE_FILE = "issued_books.txt"
class Library:
    def add_book(self):
        print(" -------------------A long book")
        book_id = input("enter book id :")
        name = input("enter book name :")
        author = input("enter author name :")
        qty = input("enter quantity :")
        with open(BOOK_FILE,"a") as file:
            file.write(f"{book_id},{name},{author},{qty}\n")
        print("book added sucessfully")
    def view_books(self):
        print("--------------------book list")
        if  not os.path.exists(BOOK_FILE) :
            print("no books available")
            return 
        with open(BOOK_FILE,"r") as file:
           books =file.readlines()
           if len(books)==0:
               print("no books found")
               return
           for book in books:
               data = book.strip().split(",")
               print(f"BookID:",data[0])
               print(f"name :",data[1])
               print(f"Author :",data[2])
               print(f"qty :",data[3])
    def Search_book(self):
        print("-----------------search book")
        search = input("enter book id")
        found = False
        with open(BOOK_FILE,"r")as file:
            books = file.readlines()
            for book in books:
                data = book.strip().split(",")
                if search == data[0]:
                    found = True
                    print(f"BookID:",data[0])
                    print(f"name :",data[1])
                    print(f"Author :",data[2])
                    print(f"qty :",data[3])
            if not found:
                print("book not found")    
    def Delete_book(self):
        print("------------Delete book")
        delete_id = input("enter book id :")
        books = []
        found = False
        with open(BOOK_FILE,"r") as file:
            books_r = file.readlines()
            for book in books_r:
                data = book.strip().split(",")
                if delete_id != data[0]:
                    books.append(book)
                else:
                  found = True
        with open(BOOK_FILE,"w") as file:
            file.writelines(books)
        if found:
            print("book deleted sucessfully")
        else:
            print("book not deleted")
    def update_book(self):
        print("-----------update books--------------")
        update_id = input("enter update_id : ")
        books = []
        found = False
        with open(BOOK_FILE,"r") as file:
            books_r = file.readlines()
            for book in books_r:
                 data = book.strip().split(",")
                 if update_id == data[0]:
                       found = True
                       name = input("enter book name :")
                       author = input("enter author name :")
                       qty = input("enter quantity :")
                       books.append(f"{update_id},{name},{author},{qty}\n")
                 else:
                    books.append(book)
        with open(BOOK_FILE,"w") as file:
            file.writelines(books)
        if found == True:
            print("books updated sucesfully")
        else:
            print("book not updated")
    def add_student(self):
        print("----------add student---------")
        student_id = int(input("enter student_id :"))
        student_name = input("enter student_name :")
        with open(STUDENT_FILE,'a') as file:
             file.writelines(f"{student_id},{student_name}\n")
        print("student details added sucessfully")

    def issue_book(self):
        print("--------issue book----------")
        book_id =input("enter book id :")
        student_id = input("enter student id:")
        books = []
        found = False
        with open(BOOK_FILE,"r") as file:
            books_r=file.readlines()
            for book in books_r:
                data = book.strip().split(",")
                if data[0] == book_id:
                    found = True
                    quantity= int(data[3])
                    if quantity>0:
                        quantity -= 1
                        print("book issued sucessfully")
                        issue_date = datetime.now().strftime("%d-%m-%Y")
                        with open(ISSUE_FILE,"a") as file:
                                file.write(f"{book_id},{student_id},{issue_date}\n")  
                    else:
                        print("book out of stock")
                    books.append(f"{data[0]},{data[1]},{data[2]},{data[3]},{quantity}\n")
                else:
                  books.append(book)    
        with open(BOOK_FILE,"w") as file:
            file.writelines(books)  
        if  not found :
            print("books not found")  
    def return_book(self):
        print("------------return book--------------")
        book_id=input("Enter book id")
        records=[]
        found=False
        with open(ISSUE_FILE,"r")as file:
            books=file.readlines()
            for book in books:
                data=book.strip().split(",")
                if book_id !=data[0]:
                    records.append(book)
                else:
                    found=True
                    issue_date=datetime.strptime(data[2],"%d-%m-%Y")
                    return_date=datetime.now()
                    days=(return_date-issue_date).days
                    fine=0
                    if days > 7:
                        fine=(days-7)*5
                        print(f"return delay",{days})
                        print(f"fine amount",{fine})
        with open(ISSUE_FILE,"w")as file:
            file.writelines(records)
        if found:
            books_l = []
            with open(BOOK_FILE,"r")as file:
                books_r=file.readlines()
                for book in books_r:
                    data=book.strip().split(",")
                    if data[0]==book_id:
                        qty=int(data[3])
                        qty+=1
                        books_l.append(f"{data[0]},{data[1]},{data[2]},{qty}\n")
                    else:
                        books_l.append(book)
            with open(BOOK_FILE,"w")as file:
                file.writelines(books_l)
            print("book return successfully")
        else:
            print("issue record not fund")    
def login():
    username = "Lavanya"
    password = "12345"
    user_name = input("enter the username :")
    pass_word = input("enter the password :")
    if username == user_name and password == pass_word:
        print("login sucessfully")
        return True
    else:
        print("credentials went wrong")
        return False
    
library =Library()
if login():
    while True :
      print('''Library management system
            -----------------------------------
            1. add book
            2. view book
            3. search book
            4 . update book
            5. delete book
            6. add student
            7.issue book
            8.return bool
            9.exit
            --------------------------------------''')
      choice = str(input("enter your choice :"))
      if choice == "1":
          library.add_book()
      elif choice == "2":
          library.view_books()
      elif choice == "3":
          library.Search_book()
      elif choice == "4":
          library.update_book()
      elif choice == "5":
          library.Delete_book()
      elif choice == "6":
          library.add_student()
      elif choice == "7":
          library.issue_book()
      elif choice == "8":
          library.return_book()
      elif choice == "9":
          print("------------thankyou---------")
          break
      else:
          print("invalid input")

    