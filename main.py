# 5-m
class Book:
    def __init__(self, title, auther, _pages, __code):
        self.title = title
        self.auther = auther
        self._pages = _pages
        self.__code = __code

    def read(self, pages):
        if pages <= self._pages:
            print(f"Reading {pages} pages")
        else:
            print(f"Error page")

    def bookmark(self, page):
        self._pages += page
        print(f"Bookmark at {page}")

    def info(self):
        print(f"title: {self.title}, auther: {self.auther}, _pages: {self._pages}, __code: {self.__code}")

b1 = Book("Python", "Nasiba", 100, "1234AB" )
b1.info()

b1.read(10)
b1.bookmark(50)
