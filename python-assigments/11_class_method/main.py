class Book:
    total_books =0 # class variable
   
    @classmethod
    def increment_book_count(cls):
        cls.total_books +=1 #incrementing class variable
if __name__ == "__main__":
            #Creating Object
            Book.increment_book_count()
            Book.increment_book_count()
            Book.increment_book_count()
            

            print(f"Total books added:{Book.total_books}") #accessing class variable

