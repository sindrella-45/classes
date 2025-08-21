
 #using dynamic concept of classes, identify at least 7 classes with at least 7 attributes
# and create at least 7 objects.

#represent soil and it's details
class Soil:
     #properties of soil
     def __init__(self, type,texture,colour,particles, weight, structure,porosity):
          #type of soil
          self.type = type
          #texture of soil
          self.texture = texture
          #the soil colour
          self.colour = colour
          #size of soil particles
          self.particles = particles
          #how heavy the soil is
          self.weight = weight
          #how packed the soil is
          self.structure = structure
          #how spacious the soil is
          self.porosity = porosity

#example of sol
soil1 = Soil("loam","rough","brown","big","heavy","blocky","large")


#represent a leaf and it's details
class Leaf:
     #properties of the leaf
     def __init__(self,type,venation,colour,size,shape,margin,texture):
          #leaf's type
          self.type = type
          #leaf's venation
          self.venation = venation
          #leaf's colour
          self.colour = colour
          #size of the leaf
          self.size = size
          #the leaf shape
          self.shape = shape
          #margin of the leaf
          self.margin = margin
          #the leaf's texture
          self.texture = texture
#example of a leaf
leaf1 = Leaf("broad","network","Green","large","oval","wavy","hairy")


#represent a school and it's details
class School:
     #properties of the school
     def __init__(self,occupants,positions,bulidings,identity,facilities,rules,management):
          #people found at school
          self.occupants = occupants
          #positions in the school
          self.positions = positions
          #school buildings
          self.buildings = bulidings
          #school identity
          self.identify = identity
          #school facilities
          self.facilities = facilities
          #school rules and regulations
          self.rules = rules
          #committees in the school management
          self.management = management

#example of a school
school1 = School("students","headteacher","classroom","badge","desk","no fighting","PTA")



#represent a book and it's details
class Book():
     #properties
     def __init__(self,title,author,pages,publisher,price,isbn,language):
          #book title
          self.title = title
          #author of the book
          self.author = author
          #number of pages in the book
          self.pages = pages
          #publisher name
          self.publisher = publisher
          #price of the book
          self.price = price
          #international standard book number
          self.isbn = isbn
          #language of the book
          self.language =language

#example of a book
book1 = Book("python programming"," Mr ozzy","300","Tech Book Ltd","35000","978-3-16-148410-0","English")


# a teacher and their details
class Teacher:
     def __init__(self,name,age,subject,employeeid,email,experience,salary,attandence):
          #teacher's name
          self.name = name
          #age of the teacher
          self.age = age
          #subject taught by the teacher
          self.subject = subject
          #employee id
          self.employeeid = employeeid
          #teacher's email
          self.email = email
          #teaching experience in years
          self.experience = experience
          #salary amount
          self.salary = salary
          #whether the teacher is a full timer or not
          self.attandence = attandence


#example of a teacher
teacher1 = Teacher("Mr.peter","38","Biology","T9876","peter@example.com","10","800000","active")



#a hospital with facilities and staff details
class Hospital:
     # properties of a hospital
     def __init__(self,name,location,capacity,doctors_count,nurses_count,departments,owner):
          #hospital name
          self.name = name
          #where the hospital is located
          self.location = location
          # the capacity of beds in the hospital
          self.capacity = capacity
          #number of doctors at the hospital
          self.doctors_count = doctors_count
          #number of nurses at the hospital
          self.nurses_count = nurses_count
          #medical departments avialable in the hospital
          self.departments = departments
          #whether the hospital is public or private
          self.owner = owner


#example of a hospital
hospital1 = Hospital("city Hospital","Back street","200","50","100","pediatrics","private")



# represents a movie and it's details
class Movie:
     # properties of the movie
     def __init__(self,title,director,genre,duration,rating,release_year,availability):
          #movie title
          self.title = title
          #director's name
          self.director = director
          #movie genre
          self.genre = genre
          #duration in minutes
          self.duration = duration
          #IMDb rating
          self.rating = rating
          #year of release
          self.release_year = release_year
          #whether is online
          self.availability = availability


#an example of a movie and it's properties
movie1 = Movie("Geostorm","Christopher Nolan","Sci-Fi","180","8.8","2013","streaming")
        


 