Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dictionary methods
#dict{}
... a={"name":"Dinesh","Year":2026,"month":"may"}
... print(a)
... {'name': 'Dinesh', 'Year': 2026, 'month': 'may'}
... type(a)
... <class 'dict'>
... a.keys()
... dict_keys(['name', 'Year', 'month'])
... a.values()
... dict_values(['Dinesh', 2026, 'may'])
... a.items()
... dict_items([('name', 'Dinesh'), ('Year', 2026), ('month', 'may')])
SyntaxError: multiple statements found while compiling a single statement
>>> 
>>> a={"date":19,"month":"may","day":"tuesday"}
>>> a.update({"year":2026})
>>> a
{'date': 19, 'month': 'may', 'day': 'tuesday', 'year': 2026}
>>> a.update({"name":"dinesh"},{"city":"vij"})
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    a.update({"name":"dinesh"},{"city":"vij"})
TypeError: update expected at most 1 argument, got 2
>>> a.update({"name":"dinesh","city":"vij"})
>>> a
{'date': 19, 'month': 'may', 'day': 'tuesday', 'year': 2026, 'name': 'dinesh', 'city': 'vij'}
>>> 
>>> 
>>> #setdefault()
a={"city":"vij"}
a.setdefault("name","Dinesh")
'Dinesh'
a
{'city': 'vij', 'name': 'Dinesh'}


#pop(_
#pop()

a{"college":"klu","branch":"cse"}
SyntaxError: invalid syntax
a={"college":"klu","branch":"cse"}
a.pop()
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.pop("branch")
'cse'
a
{'college': 'klu'}

#popitem()
a={"name":"dinesh","maild":"dinesh@codegnan.com"}
a.popitem()
('maild', 'dinesh@codegnan.com')
a
{'name': 'dinesh'}

#copy(),#clear(),#get(),#update()

a={"college":"klu","branch":"cse"}
a.copy()
{'college': 'klu', 'branch': 'cse'}
a.get()
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    a.get()
TypeError: get expected at least 1 argument, got 0
a.get("college")
'klu'
a
{'college': 'klu', 'branch': 'cse'}
a.clear()
a
{}
b={}
b.update({"name":"dinesh","maild":"dinesh@codegnan.com"})
b
{'name': 'dinesh', 'maild': 'dinesh@codegnan.com'}



a={"idnos":[1,2,3],"names":["ganesh","dinesh","mahesh"],"marks":[50,60,90]}
print(a)
{'idnos': [1, 2, 3], 'names': ['ganesh', 'dinesh', 'mahesh'], 'marks': [50, 60, 90]}
type(a)
<class 'dict'>
a.keys()
dict_keys(['idnos', 'names', 'marks'])
a.values()
dict_values([[1, 2, 3], ['ganesh', 'dinesh', 'mahesh'], [50, 60, 90]])
a.items()
dict_items([('idnos', [1, 2, 3]), ('names', ['ganesh', 'dinesh', 'mahesh']), ('marks', [50, 60, 90])])
a={"name":"dinesh","maild":"dinesh@codegnan.com","name":"dinesh"}
print(a)
{'name': 'dinesh', 'maild': 'dinesh@codegnan.com'}
