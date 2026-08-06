flag = True
books = []

def show_all_books():
    print(books)
  
def add_book():
    book_title= input("book title")
    book_auther = input("book auther")
    new_book ={
        "name": book_title,
        "auther":book_auther
    }
    books.append(new_book)

def delete_book():
    name = input("name book:")
    for i in range(len(books)):
        if name == books[i]["name"]:
            books.pop(i)
            print("hazf shod")

def search_book():
    name= input("name book:")
    for i in range(len(books)):
        if name == books[i]["name"]:
            print('name:' +books[i]["name"]+"\nauther:" + books[i]["auther"])

def exit_menu():
    flag = False

def menu_texts():
    print("1. show all books", end="\n")
    print("2. add book", end="\n")
    print("3. delete boon", end="\n")
    print("4. search book",end="\n")
    print("5.exit" ,"end=\n")

def menue_input():
    user_input= input("enter mene s numder:")
    if(user_input=="1"):
        show_all_books()
        print("\n")
    elif(user_input=="2"):
        add_book()
    elif(user_input=="3"):
        delete_book()
    elif(user_input=="4"):
        search_book()
    elif(user_input=="5"):
        exit()
    else:
        exit_menu()

def main():
    while flag:
        menu_texts()
        menue_input()

main()        






 



