class book:
    def __init__ (self,title,author,publications,year,price):
      self.title=title
      self.author=author
      self.publications=publications
      self.year=year
      self.price=price
    def count(book,priced=500):
        count=0
        for book in books:
            if book.price<priced:
                count+=1
                return count
            books=[]
            n=int (input("enter no of books:"))
            for i in range(n):
             title=input("enter title:")
             author=input("enter the author:")
             publicstions=input("enter publications:")
             year=input("enter year:")
             price=input("enter price:")
             books.append(book(title,author,publications,yaer,price))
print("no of books less than 500 is",book.count(book));
            
