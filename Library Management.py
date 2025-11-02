class Library:
        book_stocks = {
    "1. Clean Code": 85,
    "2. Machine Learning": 90,
    "3. Programmatic": 70,
    "4. Deep Work": 65,
    "5. AI Approach": 80,
    "6. Thinking": 75,
    "7. Atomic Habits": 95,
    "8. Influence": 60,
    "9. CyberSecurity": 55,
    "10. Relativity": 50
}


books = Library()

class Person:
    name = ""
    books_borrowed = 0
    name_books_borrowed = []

person = Person()

print("*====* Welcome to Library *====*") 
print()

usr_name = input("Enter your name: ")
print()
person.name = usr_name

print("Our books :--\n")
for book in books.book_stocks:
    stock = books.book_stocks[book] 
    # for i in range(1, 11):
    print(book + " : " + str(stock)) 
print()
print(f"Your name is: {person.name}\nBooks borrowed by you: {person.books_borrowed}")
print()


def borrow_books(book_name):
    if books.book_stocks[f"{book_name}"] > 0:
        if (book_name == "1. Clean Code"):
            person.name_books_borrowed.append("1. Clean Code")
        elif (book_name == "2. Machine Learning"):
            person.name_books_borrowed.append("2. Machine Learning")
        elif (book_name == "3. Programmatic"):
            person.name_books_borrowed.append("3. Programmatic")
        elif (book_name == "4. Deep Work"):
            person.name_books_borrowed.append("4. Deep Work")
        elif (book_name == "5. AI Approach"):
            person.name_books_borrowed.append("5. AI Approach")
        elif (book_name == "6. Thinking"):
            person.name_books_borrowed.append("6. Thinking")
        elif (book_name == "7. Atomic Habits"):
            person.name_books_borrowed.append("7. Atomic Habits")
        elif (book_name == "8. Influence"):
            person.name_books_borrowed.append("8. Influence")
        elif (book_name == "9. CyberSecurity"):
            person.name_books_borrowed.append("1. CyberSecurity")
        elif (book_name == "10. Relativity"):
            person.name_books_borrowed.append("10. Relativity")
        
        books.book_stocks[f"{book_name}"] -= 1
        person.books_borrowed += 1
        print(f"1 book \"{book_name}\" added to your profile.")
        print(f"Books borrowed by you: {person.books_borrowed}")
        print()
                
    else:
        print("This books is Out of Stock!")
        print()
        

def show_books():
    print("Our books :--\n")
    for book in books.book_stocks:
        stock = books.book_stocks[book] 
        print(book + " : " + str(stock))
    print()
        
def return_books(book_srn):
    if book_srn in person.name_books_borrowed:
        if person.books_borrowed > 0:
            books.book_stocks[f"{book_srn}"] += 1
            person.books_borrowed -= 1
            print(f"1 book \"{book_srn}\" returned to the library.")
            print(f"Books borrowed by you: {person.books_borrowed}")
            print()
    elif book_srn not in person.name_books_borrowed:
        print()
        print("You didn't borrow this book!")
        print()
    elif person.books_borrowed == 0:
        print()
        print("You hav'nt borrowed any books yet!")
        print()
        print()


while True:        
    usr_inp = input("q for quit\nr for return\nb for borrow books\ns for Show books\n\nEnter your choice: ")
    print()
    if usr_inp == 'q':
        break
    elif usr_inp == 'r':
        if person.books_borrowed == 0:
            print("You have not borrowed any books yet!")
        elif person.books_borrowed > 0:
            books_to_return = input("Enter the book name you want to return: ")
            return_books(books_to_return)
    elif usr_inp == 's':
        show_books()
    
    elif usr_inp == "b":  
        print()  
        book_choice = input("Enter book Sr.no to borrow: ")
        print()
        if book_choice == '1':
            borrow_books("1. Clean Code")
            
            
        elif book_choice == '2':
            borrow_books("2. Machine Learning")
            
        
        elif book_choice == '3':
            borrow_books("3. Programmatic")
            
        
        elif book_choice == '4':
            borrow_books("4. Deep Work")
            
        
        elif book_choice == '5':
            borrow_books("5. AI Approach")
            
        
        elif book_choice == '6':
            borrow_books("6. Thinking")
                
        
        elif book_choice == '7':
            borrow_books("7. Atomic Habits")
                
        
        elif book_choice == '8':
            borrow_books("8. Influence")
            
        
        elif book_choice == '9':
            borrow_books("9. CyberSecurity")
            
                
        elif book_choice == '10':
            borrow_books("10. Relativity")

        else:
            print("Invalid Input")
            print()
    
    else:
        print("Invalid Input")
        print()
    