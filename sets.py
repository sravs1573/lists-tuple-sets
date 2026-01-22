Python 3.12.8 (tags/v3.12.8:2dc476b, Dec  3 2024, 19:30:04) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#sets
#sets{}-semi mutable,unordered collection,removes duplicate values
a={3,4.5,"python",5+9j,True,False}
print(a)
{False, True, (5+9j), 3, 4.5, 'python'}
type(a)
<class 'set'>
a={4,8,9,2,3,4,5}
print(a)
{2, 3, 4, 5, 8, 9}
#set methods-issubset
a={1,2,3,4,5,6,7,8,9}
b={3,4,5,6,7}
b.issubset(a)
True
#superset
a={1,2,3,4,5,6,7,8,9}
b={3,4,5,6,7}b.issubset(a
                        
SyntaxError: '(' was never closed
a={1,2,3,4,5,6,7,8,9}
                        
b={3,4,5,6,7}
                        
a.issuperset(a)
                        
True
#union()
                        
a={7,2,3,4,5,6,8,9}
                        
b={2,3,4,5,10,11,12,13}
                        
a.union(b)
                        
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
#intersection
                        
a={7,2,3,4,5,6,8,9}
                        
b={2,3,4,5,10,11,12,13}
                        
a.intersection(b)
                        
{2, 3, 4, 5}
#difference
                        
a={7,2,3,4,5,6,8,9}
                        
b={2,3,4,5,10,11,12,13}
                        
a.difference(b)
                        
{8, 9, 6, 7}
b.difference(a)
                        
{10, 11, 12, 13}
#update
                        
a={7,2,3,4,5,6,8,9}
                        
b={2,3,4,5,10,11,12,13}
                        
a.update(b)
                        
a.update(b)
                        


a.update(b)
                        
a={7,2,3,4,5,6,8,9}
                        
b={2,3,4,5,10,11,12,13}
                        
a.update(b)
                        












a
                        
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
b
                        
{2, 3, 4, 5, 10, 11, 12, 13}
b.update(a)
                        
b
                        
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}

a={10,20,30,40,50}
                        
b={80,90,70,60,50,30,20,10}
                        
a.symmetric_difference(b)
                        
{70, 40, 80, 90, 60}
b.symmetric_difference(a)
                        
{80, 70, 40, 90, 60}
#difference_update()
                        
a={10,20,30,40,50}
                        
b={20,90,40,60,70,80}
                        
a.difference_update(b)
                        
a
                        
{50, 10, 30}
b.differnce_update(a)
                        
Traceback (most recent call last):
  File "<pyshell#68>", line 1, in <module>
    b.differnce_update(a)
AttributeError: 'set' object has no attribute 'differnce_update'. Did you mean: 'difference_update'?
b.difference_update(a)
                        
b
                        
{80, 20, 70, 40, 90, 60}
a={5,6,7,8,9,10}
                        
b={2,3,4,5,6,7,8}
                        
a.intersection_update(b)
                        
a
                        
{8, 5, 6, 7}
#symmetric difference update()
                        
a={2,3,4,5,6,7}
                        
b={1,2,3,4,5,6,8,9,10}
                        
a.symmetric_difference_update(b)
                        
a
                        
{1, 7, 8, 9, 10}
b={1,2,3,4,5,6,8,9,10}
                        
b.pop()
                        
1
b.remove(8)
                        
b
                        
{2, 3, 4, 5, 6, 9, 10}
b={1,2,3,4,5,6,8,9,10}
                        
b,copy()
                        
Traceback (most recent call last):
  File "<pyshell#85>", line 1, in <module>
    b,copy()
NameError: name 'copy' is not defined. Did you forget to import 'copy'?
b.copy()
                        
{1, 2, 3, 4, 5, 6, 8, 9, 10}
a=b.copy()
                        
a
                        
{1, 2, 3, 4, 5, 6, 8, 9, 10}
a.clear()
                        
a
                        
set()
>>> b=set()
...                         
>>> a.add(70,20)
...                         
Traceback (most recent call last):
  File "<pyshell#92>", line 1, in <module>
    a.add(70,20)
TypeError: set.add() takes exactly one argument (2 given)
>>> a.add(20)
...                         
>>> 
>>> b.add(20)
...                         
>>> b
...                         
{20}
>>> a
...                         
{20}
>>> #in set count and index doesn,t work because it is un ordered and don,accept duplicates
...                         
>>> a={4,5,6,7,8}
...                         
>>> a.discard(6)
...                         
>>> a
...                         
{4, 5, 7, 8}
>>> a={10,11,12}
...                         
>>> b={30,40,50]
...                         
SyntaxError: closing parenthesis ']' does not match opening parenthesis '{'
>>> a={10,11,12}
...                         
>>> b={20,30,40}
...                         
>>> a.isdijoint(b)
...                         
Traceback (most recent call last):
  File "<pyshell#106>", line 1, in <module>
    a.isdijoint(b)
AttributeError: 'set' object has no attribute 'isdijoint'. Did you mean: 'isdisjoint'?
>>> a.isdisjoint(b)
...                         
True
