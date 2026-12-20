# Amarnath Pohanerkar
# Date - 11-01-2026
# Program for Streaming Service Shows Demonstrates classes, inheritance, and exception handling.

# Declaration of a list for genres.
GENRES = ["romance", "drama", "sci-fi", "horror", "comedy"]

# Declaration of list for ratings.
RATINGS = ["G", "PG", "PG-13", "M", "R"]

# Superclass holding data common to all shows.
class Show:

    def __init__(self, name, genre, rating):
        self.name = name
        self.genre = genre
        self.rating = rating

    # Function to print shows.
    def print_show(self):
        print("-" * 40)
        print(f"Name:   {self.name}")
        print(f"Genre:  {self.genre.title()}")
        print(f"Rating: {self.rating}")


# Movie adds a director and length in minutes.
class Movie(Show):

    def __init__(self, name, genre, rating, director, length):
        super().__init__(name, genre, rating)
        self.director = director
        self.length = length

    # Function to print shows.
    def print_show(self):
        print("\nType:   Movie")
        super().print_show()
        print(f"Director: {self.director}")
        print(f"Length:   {self.length} minutes")
        print("-" * 40)

# Series adds the number of seasons and episodes per season.
class Series(Show):

    def __init__(self, name, genre, rating, num_seasons, episodes):
        super().__init__(name, genre, rating)
        self.num_seasons = num_seasons
        self.episodes = episodes  # list: episodes[0] = season 1's count

    # Function to print shows.
    def print_show(self):
        print("\nType:   Series")
        super().print_show()
        print(f"Seasons:  {self.num_seasons}")
        for season, count in enumerate(self.episodes, start=1):
            print(f"  Season {season}: {count} episodes")
        print(f"Total episodes: {sum(self.episodes)}")
        print("-" * 40)

# Ask until the user enters one of the options.
def get_choice(prompt, options):

    while True:
        answer = input(f"{prompt} ({', '.join(options)}): ").strip()
        for option in options:
            if answer.lower() == option.lower():
                return option
        print(f"Please choose one of: {', '.join(options)}")


# Ask until the user enters a positive whole number.
def get_number(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Please enter a number greater than 0.")
            else:
                return value
        except ValueError:
            print("That is not a number. Please enter digits only.")

# Gather the data common to every show.
def get_show_basics():
    name = input("Enter the name: ")
    genre = get_choice("Enter the genre", GENRES)
    rating = get_choice("Enter the rating", RATINGS)
    return name, genre, rating



kind = get_choice("Are you adding a series or a movie?", ["series", "movie"])
name, genre, rating = get_show_basics()

# Check Whether choice entered by user movie or seasons.
if kind == "movie":
    director = input("Enter the director: ")
    length = get_number("Enter the length in minutes: ")
    show = Movie(name, genre, rating, director, length)
else:
    num_seasons = get_number("Enter the number of seasons: ")
    episodes = []
    for season in range(1, num_seasons + 1):
            count = get_number(f"Enter the number of episodes in season {season}: ")
            episodes.append(count)
    show = Series(name, genre, rating, num_seasons, episodes)

show.print_show()