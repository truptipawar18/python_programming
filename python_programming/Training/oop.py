'''
class student:
    name="Trupti"
    id= 3238
    mobile=7219187437

    def play(self):
          print("Hello")
    
    def study(self):
         print("Hi")  
    
    def issue_book(self):
          print("welcome")          

s1=student()
print(s1.name)  
print(s1.id)  
print(s1.mobile)  

s1.play()
s1.study() ,
s1.issue_book()
print(s1) '''
'''
class student:
    def __init__(self,name):
         print("Hello")
         self.name=name
          
       

s1=student("trupti")
print(s1.name)   '''

'''
class parrot:
     def __init__(self,name,age):
      self.name=name
      self.age=age

     def sing(self,song):
          self.song=song
          return "{} sings {}".format(self.name,self.song)
     
     def dance(self,sing):
          self.sing=sing
          return "{} is now dancing".format(self.name,self.sing)
     
     def show_age(self):
     
          return "{} is {} years old".format(self.name,self.song)
     
blu= parrot ("blu",10)
print(blu.sing("happy"))
print(blu.show_age()) '''


     

      
    
   

   



def dance(self):
    return "{} is now dancing".format(self.name.song)   
     
    


     