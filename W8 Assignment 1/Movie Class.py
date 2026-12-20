# Amarnath Pohanerkar
# Date - 10-24-2026
# Collect movie information, validate input,create a Movie object, and display its details.

# Exception handling to see whether user entered invalid genre.
class InvalidGenreError(Exception):
    # Raised when the entered genre is not valid.
    pass

# Exception handling to see whether user entered invalid rating.
class InvalidRatingError(Exception):
# Raised when the entered rating is not valid.
    pass

# Define the Movie class.
class Movie:
    def __init__(self, name, director, length, genre, rating):
        self.name = name
        self.director = director
        self.length = length
        self.genre = genre
        self.rating = rating
    # function to print the movie information.
    def print_movie(self):
        print("MOVIE INFORMATION")
        print(f"{'Name:':<12} {self.name}")
        print(f"{'Director:':<12} {self.director}")
        print(f"{'Length:':<12} {self.length:g} minutes")
        print(f"{'Genre:':<12} {self.genre}")
        print(f"{'Rating:':<12} {self.rating}")


# Genre list.
valid_genres = ["romance", "drama", "sci-fi", "horror", "comedy"]
# Rating list.
valid_ratings = ["G", "PG", "PG-13", "M", "R"]

# Prompt user to enter the movie name.
name = input("Enter the movie name: ")

# Prompt user to enter the director's name.
director = input("Enter the director's name: ")

# Repeat only the length prompt if conversion fails.
while True:
        try:
            length = float(input("Enter the length in minutes: "))
            break
        except ValueError:
            print("Invalid length. Please enter a numeric value.")

# Repeat only the genre prompt if the genre is invalid.
while True:
        try:
            print("\nValid genres:", ", ".join(valid_genres))
            genre = input("Enter the genre: ")

            if genre not in valid_genres:
                raise InvalidGenreError(
                    "Invalid genre. Choose a genre from the list."
                )

            break
        except InvalidGenreError as error:
            print(error)

# Repeat only the rating prompt if the rating is invalid.
while True:
        try:
            print("\nValid ratings:", ", ".join(valid_ratings))
            rating = input("Enter the rating: ")

            if rating not in valid_ratings:
                raise InvalidRatingError(
                    "Invalid rating. Choose a rating from the list."
                )

            break
        except InvalidRatingError as error:
            print(error)

# Defined the object of Movie class.
movie = Movie(name, director, length, genre, rating)

movie.print_movie()


