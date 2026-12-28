a = 20
b = 50
print(a + b)


def Hello(greetings):
    print(greetings)

greetings = "Hello"

def display_movies(movies):
    if not movies:
        print("No movies found")
        return

    for movie in movies:
        print("Title:", movie["title"])
        print("Genre:", movie["genre"])
        print("Year:", movie["year"])
        print("Watched:", movie["watched"])
        print("Rating:", movie["rating"])
