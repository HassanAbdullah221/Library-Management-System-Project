my_dict = dict()

while(True):
    print("=== Library Management System ===")
    print("1. Add a book\n2. Show all books\n3. Search for a book \n4. Delete a book\n5. Exit ")
    
    res = input("Choose: ")
    if(res not in "12345" or res == ''):
        print("Not valid, try again")
    else:
        res = int(res)
        if res == 1:
            name = input("Enter book title: ")
            author = input("Enter author name: ")
            year = input("Enter publication year: ")

            try:
                year = int(year)
            except:
                print("Not a year please try again.")
                continue

            my_dict[name] = (author, year)

            print("Done!")
        elif res == 2:
            for book, tup in my_dict.items():
                print(f"Book name: {book}, Book author: {tup[0]}, Book publication date: {tup[1]}")

        elif res == 3:
            ask = input("Enter book name: ")
            if ask in my_dict:
                print("The book exists!")
            else:
                print("The book doesn't exist :(")
        elif res == 4:
            ask = input("Enter book name: ")
            if ask in my_dict:
                del my_dict[ask]
                print("Done!")
            else:
                print("The book doesn't exist!")
        elif res == 5:
            print("Thank you for trying my program!")
            exit(0)
