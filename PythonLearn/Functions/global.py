def spam():
    global name #Declared as global even if it is in a diff block
    name = 'Azooz'
name = 'Hamid'
spam()
print(name)# it will use Azooz since it was declared first 
#and both use name,So avoid using same names for sucha confusion 
#Diff code to show you what happens
"""global eggs #if declared after fn it won't work.cuz py will think
#it is local and won't change it to global after 
eggs = 'GLOBAL'
def spam():
    eggs = 'spam'
    print('spam: '+eggs)
def bacon():
    eggs = 'bacon'
    print('bacon: '+eggs)
def ham():
    print('ham: '+eggs)
spam()
print(eggs)
bacon()
ham()"""

