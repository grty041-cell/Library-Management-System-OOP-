class library:
    def __init__(self):
        self.books=["harry","me","barry"]
        
    def count_books(self):
        print("available books:",len(self.books))
    def add_new_book(self,book):
        self.books.append(book)
    def remove_book(self,book):
        if book in self.books:
            self.books.remove(book)
        else:
            print("Book not found")

    def show_books(self):
        print(self.books)    
    
if __name__=="__main__":
    x=library()
    x.count_books()
    x.add_new_book("harry potter")

    x.add_new_book("the alchemist")
    x.remove_book("me")

    x.show_books()
        