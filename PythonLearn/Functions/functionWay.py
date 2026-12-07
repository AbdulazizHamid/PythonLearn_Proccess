def spam():
    eggs = 99 
    bacon()
    print(eggs)
def bacon():
    ham=101
    eggs = 0
spam()
#We can call a funtion even if it is declared after 
#we called bacon in spam where spam is created before
#each local variable have its own value even when having identical declarations
#When we run this code it will print 99 not 0 since the eggs is spam = 0

#You can also have the same declaration with local and global variables
#Not good to use but technically you can use it
