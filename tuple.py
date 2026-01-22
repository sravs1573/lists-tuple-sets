Python 3.12.8 (tags/v3.12.8:2dc476b, Dec  3 2024, 19:30:04) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #tuple()
>>> a=(4,5.7,"python",4+9j,True,False)
>>> print(a)
(4, 5.7, 'python', (4+9j), True, False)
>>> type(a)
<class 'tuple'>
>>> len(a)
6
>>> a.count("python")
1
>>> a.index(True)
4
