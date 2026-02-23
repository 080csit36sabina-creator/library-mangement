# Library Management System

library = []

def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    
    book = {
        "title": title,
        "author": author,
        "issued": False
    }
    
    library.append(book)
    print("Book added successfully!\n")

def view_books():
    if not library:
        print("No books available.\n")
        return
    
    print("\nList of Books:")
    for i, book in enumerate(library, start=1):
        status = "Issued" if book["issued"] else "Available"
        print(f"{i}. {book['title']} by {book['author']} - {status}")
    print()

def search_book():
    search = input("Enter book title to search: ")
    
    for book in library:
        if book["title"].lower() == search.lower():
            status = "Issued" if book["issued"] else "Available"
            print(f"Book Found: {book['title']} by {book['author']} - {status}\n")
            return
    
    print("Book not found.\n")

def issue_book():
    title = input("Enter book title to issue: ")
    
    for book in library:
        if book["title"].lower() == title.lower():
            if not book["issued"]:
                book["issued"] = True
                print("Book issued successfully!\n")
            else:
                print("Book is already issued.\n")
            return
    
    print("Book not found.\n")

def return_book():
    title = input("Enter book title to return: ")
    
    for book in library:
        if book["title"].lower() == title.lower():
            if book["issued"]:
                book["issued"] = False
                print("Book returned successfully!\n")
            else:
                print("Book was not issued.\n")
            return
    
    print("Book not found.\n")

while True:
    print("====== Library Menu ======")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        issue_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        print("Thank you for using Library System!")
        break
    else:
        print("Invalid choice. Try again.\n")