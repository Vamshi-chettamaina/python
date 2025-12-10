class library:
    def __init__(self,bname,author):
        self.bname=bname
        self.author=author
        self.books=['python','java']
    def java_author(self,bookname,aname):
         self.bookname=bookname
         self.aname=aname
    def Book(self):
          if not self.books:
                print('books are not available \n')
          else:
               print(' available books in library are... ')
               n=0
               for i in self.books:
                     
                     n +=1
                     print(f'{n}.',i)
    def addbooks(self,b):
          self.books.extend(b)
          
          # print(self.books)
          print('book is added...')
          obj.Book()
    def python(self):
         print('book name :',self.bname)
         print(f'author name of {self.bname}:',self.author)
        
    def java(self):
         print('book name :',self.bookname)
         print(f'author of {self.bookname} is :',self.aname)
    def new_author(self,d):
         self.d=d
     #    print(self.books)
         print('author name is added...')
          

obj=library('python','guido van russum')
obj.java_author('java','James Gosling')
# obj1=library('java','James Gosling')

print('choose the below options..')
print('1. choose 1 for see books present in library..')
print('2. choose 2 for add books  in library..')
print('3. choose 3 for see the author details..')

choice=int(input('enter your choice'))
match choice:
     case 1:
          obj.Book()
     case 2:
           name=input('enter the book name :')
        #    name1=input('enter the book name and author:')
           obj.addbooks(name)
          #  name1=input('enter the book name and author:')
          #  obj.new_author(name1)
     case 3: 
           print('choose 1  for python book details:')
           print('choose 2 for java book details:')
           c=int(input('enter your choice'))
           match c:
                case 1:
                     obj.authornames()
                case 2:
                      
                      obj.java()
#=====================================================================================
print('boom')