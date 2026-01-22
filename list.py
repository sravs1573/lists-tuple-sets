Python 3.12.8 (tags/v3.12.8:2dc476b, Dec  3 2024, 19:30:04) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#list[]
a=[1,4.5,"python",6+9j,true,flase]
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    a=[1,4.5,"python",6+9j,true,flase]
NameError: name 'true' is not defined. Did you mean: 'True'?
a=[1,4.5,"python",6+9j,True,Flase]
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    a=[1,4.5,"python",6+9j,True,Flase]
NameError: name 'Flase' is not defined. Did you mean: 'False'?
a=[1,4.5,"python",6+9j,True,False]
print(a)
[1, 4.5, 'python', (6+9j), True, False]
type(a)
<class 'list'>
a.append("java")
print(a)
[1, 4.5, 'python', (6+9j), True, False, 'java']
a.append("ml","dl")
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    a.append("ml","dl")
TypeError: list.append() takes exactly one argument (2 given)
a.append(["ml","dl"])
print(a)
[1, 4.5, 'python', (6+9j), True, False, 'java', ['ml', 'dl']]
a.extend("dsa")
print(a)
[1, 4.5, 'python', (6+9j), True, False, 'java', ['ml', 'dl'], 'd', 's', 'a']
a.extend("dsa")
print(a)
[1, 4.5, 'python', (6+9j), True, False, 'java', ['ml', 'dl'], 'd', 's', 'a', 'd', 's', 'a']
a.extend(["dsa"])
print(a)
[1, 4.5, 'python', (6+9j), True, False, 'java', ['ml', 'dl'], 'd', 's', 'a', 'd', 's', 'a', 'dsa']
a.extend(["dsa","r"])
print(a)
[1, 4.5, 'python', (6+9j), True, False, 'java', ['ml', 'dl'], 'd', 's', 'a', 'd', 's', 'a', 'dsa', 'dsa', 'r']
#insert()
a=["dsa","ai","ml","c"]
print(a)
['dsa', 'ai', 'ml', 'c']
a.insert(0,"java")
print(a)
['java', 'dsa', 'ai', 'ml', 'c']
#index
a=["apple","mango","grapes"]
a.index("apple")
0
#sort()
a.sort()
a
['apple', 'grapes', 'mango']
>>> #reverse()
>>> a=["hi","hey","good","bad"]
>>> a.reverse()
>>> a
['bad', 'good', 'hey', 'hi']
>>> #pop()
>>> a=["java","python","c","ds"]
>>> a.pop(1)
'python'
>>> a
['java', 'c', 'ds']
>>> #remove()
>>> a=["pooja","sravani","isha"]
>>> a.remove()
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    a.remove()
TypeError: list.remove() takes exactly one argument (0 given)
>>> a.remove(1)
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    a.remove(1)
ValueError: list.remove(x): x not in list
>>> #clear()
>>> a.clear()
>>> a
[]
>>> a.append("pooja")
>>> #len()
>>> a["isha","sravs","romii"]
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    a["isha","sravs","romii"]
TypeError: list indices must be integers or slices, not tuple
>>> a=["isha","sravs","romii"]
>>> len(a)
3
>>> b="sravani"
>>> len(b)
7
>>> #count()
>>> a=["black","white"]
>>> a.count("black")
1
>>> #lists are mutable mean we can change  we can update
