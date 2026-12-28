# Functions with input
def greet_with(name, location, greeting):
    print(f"Hello {name}!")
    print(f"What is it like in {location}?")
    print(f"By the way, Today the weather looks {greeting}")

# greet_with_name("Jack Bauer", "Tokyo", "Beautiful")
# greet_with_name("Tokyo", "Beautiful", "jack Bauer")# positional arguments

#Keyword Argument

greet_with(location = "Chennur",name = "Asif",  greeting = "Beautiful")
