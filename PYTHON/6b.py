class Book:
     def __init__(self,title,author,publications,year,price):
          self.title=title
          self.author=author
          self.publications=publications
          self.year=year
          self.price=price
n=int(input("how many books do you want to add?"))
l=[ ]
for i in range(n):
     title =input("enter title")
     author =input("enter author")
     publications =input("enter pub")
     year =input("enter year")
     price =int(input("enter price"))
obj=Book(title,author,publications,year,price)
l.append(obj)
count=0
for i in l:
     if i.price<500:
          count+=1
print(count)
        
         
