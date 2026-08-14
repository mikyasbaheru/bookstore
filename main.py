def main():

    try:
        # initialize books list
        booklist = []
        infile = open("theBooksList.txt", 'r')
        line = infile.readline()
        while line:
            booklist.append(line.rstrip("\n").split(","))
            line = infile.readline()
        infile.close()
    except FileNotFoundError:
        print("the <booklist.txt> file is not found")
        print("Starting a new books List!")
        booklist = []
        

    choice = 0
    while choice != 4:
        print("*** Books Manager ***")
        print("1) Add a book")
        print("2) Lookup a book")
        print("3) Display books")
        print("4 Quit")

        choice = int(input())

        if choice == 1:
            print("Adding a book ...")
            nBook = input("Enter the name of the Book: ")
            nAuthor = input("Enter the name of the Author: ")
            nPages = input("Enter the number of pages: ")

            booklist.append([nBook, nAuthor, nPages])

        elif choice == 2:
            print("Looking up for a book ...")
            keyword = input("Enter Search Term: ")
            for book in booklist:
                if keyword in book:
                    print(book)

        elif choice == 3:
            print("Displaying all Books....")

            for i in range(len(booklist)):
                print(booklist[i])

        else:
            print("Exiting program.........")

    print("Program Terminated!")

    # Saving Our books in a txt file 
    outfile = open("theBooksList.txt", 'w')
    for book in booklist:
        outfile.write(",".join(book) + "\n")
    outfile.close()

if __name__ == "__main__":
    main()