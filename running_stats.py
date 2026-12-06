
from matplotlib import pyplot as plt
import numpy as np
from datetime import datetime


class Race: # A class for each race 

    def __init__(self, id, date, distance, unit, time, place, name):
        """Initializes the following:
            self.id (int): The unique id of the race.
            self.date (datetime)): The date of the race.
            self.distance (float): The distance of the race.
            self.units (str): The unit of the race distance.
            self.time (float): The finish time.
            self.place (int): The finish place.
            self.name (str): The name of the race.
            self.comments (dict: str->str): Comments written to the race
        
        """
        self.id = id
        self.date = date
        self.distance = distance
        self.unit = unit
        self.time = time
        self.place = place
        self.name = name
        self.comments = {}

class Running_Data:

    def __init__(self):
        """Initializes the infile name as 'None.'"""
        self.infile = None # Infile name initialized as 'None'
        self.race_data = [] # Initializes a list of all of the races
        self.dates = [] # Initializes lists for the dates, distances, units, mile distances, times, places, and names
        self.distances = []
        self.units = []
        self.meter_distances = []
        self.times = []
        self.places = []
        self.names = []

    def get_user_name(self):
        """
        Prompts the user to give their name so it can be used in future graphs and other data.

        Saves self.user_name (str) as an attribute.
        """
        self.user_name = input("What's your name? ") # Ask for the user's name


    def get_file_data(self):
        """ Reads the file and saves the data into lists that are saved as attributes. These lists include:

            dates (list): A list of the dates of all of the races.
            distances (list): A list of the distances of each race.
            times (list): A list of the chip times of each race.
            places (list): A list of the finishing place of each race.
            races (list): A list of the name of each race.
        """
        while True:
            try:
                self.infile = input("Please enter the filename of the file containing your race data: ")
                with open(self.infile, "r") as file:
                    data = file.readlines() # Read the file and get the data
                    break
            except(OSError): # If the filename is invalid, catch the exception and ask for another one
                print(f"{self.infile} is an invalid filename.")

        print("Successfully accessed the file!\n")

        id = 0 # Initializes the race id

        # Creates a new race node
        for line in data:
            data_points = line.split(",") # Splits the line by the comma
            stripped_data_points = [item.strip() for item in data_points] # Strips each data point in the line
            date, joined_distance, chip_time, place, name = stripped_data_points
            distance, unit = joined_distance.split() # Separate the distance from the units
            distance = float(distance) # Convert the distance to a float
            if place == "Unknown": # If the place is unknown, set to None. Otherwise, convert to an integer
                place = None
            else:
                place = int(place)
            minutes, seconds = chip_time.split(":")
            time = (float(minutes) * 60) + float(seconds) # Convert the race time to seconds
            if unit == "miles":
                meter_distance = distance * 1609.34
            else:
                meter_distance = distance
            date = datetime.strptime(date, "%m/%d/%Y") # Convert the date to a datetime object
            new_race = Race(id, date, distance, unit, time, place, name)
            self.race_data.append(new_race)
            id += 1 # Adds one more to the id

            # Adds each new data point to its respective list
            self.dates.append(date)
            self.distances.append(distance)
            self.units.append(unit)
            self.meter_distances.append(meter_distance)
            self.times.append(time)
            self.places.append(place)
            self.names.append(name)

        self.get_prs() # Get the PRs


    def get_prs(self):
        """ Using the race data just pulled from the datafile, find the fastest times from the 400m, the 800m, the 1500m,
            the 1600m, the mile, the 3000m, the 3200m, the 3 mile, the 5000m, the 6000m and the 10000m, add them to a dictionary, and
            save an an attribute (self.prs).
        """
        prs = {400: np.inf, 800: np.inf, 1500: np.inf, 1600: np.inf, 1609.34: np.inf, 3000: np.inf,
                    3200: np.inf, 4828.02: np.inf, 5000: np.inf, 6000: np.inf, 10000: np.inf} # Initialize all of the PRs as np.inf

        for race in self.race_data: # Go through the list of distances, find the right races, and compare to the current PR
            if race.distance == 400 and race.unit == "meters": # Check for 400m
                if race.time < prs[400]:
                    prs[400] = race.time

            elif race.distance == 800 and race.unit == "meters": # Check for 800m
                if race.time < prs[800]:
                    prs[800] = race.time

            elif race.distance == 1500 and race.unit == "meters": # Check for 1500m
                if race.time < prs[1500]:
                    prs[1500] = race.time

            elif race.distance == 1600 and race.unit == "meters": # Check for 1600m
                if race.time < prs[1600]:
                    prs[1600] = race.time

            elif race.distance == 1 and race.unit == "miles": # Check for 1 mile
                if race.time < prs[1609.34]:
                    prs[1609.34] = race.time

            elif race.distance == 3000 and race.unit == "meters": # Check for 3k
                if race.time < prs[3000]:
                    prs[3000] = race.time

            elif race.distance == 3200 and race.unit == "meters": # Check for 3200
                if race.time < prs[3200]:
                    prs[3200] = race.time

            elif race.distance == 3 and race.unit == "miles": # Check for 3 mile
                if race.time < prs[4828.02]:
                    prs[4828.02] = race.time

            elif race.distance == 5000 and race.unit == "meters": # Check for 5k
                if race.time < prs[5000]:
                    prs[5000] = race.time

            elif race.distance == 6000 and race.unit == "meters": # Check for 6k
                if race.time < prs[6000]:
                    prs[6000] = race.time

            elif race.distance == 10000 and race.unit == "meters": # Check for 10k
                if race.time < prs[10000]:
                    prs[10000] = race.time

        self.prs = prs # Save the PRs as an attribute


    def race_plot(self):
        """
        Plots the race data from recent races.
        """

        while True:
            print("I can plot several different kinds of graphs:")
            print("1. A graph of all of your PRs plotted against the distances.")
            print("2. A graph of all of your race times plotted against the distances.")
            print("3. A graph of all times from a certain distance of race plotted against the date.")
            action = input("Which one would you like to do? Please enter the number: ") # Get the action

            if action == "1" or action == "1.": # Option 1 - PRs plotted against the distances
                x_values = list(self.prs.keys())
                y_values = list(self.prs.values())
                plt.scatter(x_values, y_values)
                plt.xlabel("Distance (Meters)")
                plt.ylabel("Time (Seconds)")
                plt.title(f"{self.user_name}'s PRs")
                plt.tight_layout()
                plt.savefig(f"{self.user_name.lower()}_pr_graph.png")
                plt.show()
                return

            elif action == "2" or action == "2.": # Option 2 - All races plotted against the distances
                plt.scatter(self.meter_distances, self.times)
                plt.xlabel("Distance (Meters)")
                plt.ylabel("Time (Seconds)")
                plt.title(f"{self.user_name}'s Races")
                plt.tight_layout()
                plt.savefig(f"{self.user_name.lower()}_race_graph.png")
                plt.show()
                return

            elif action == "3" or action == "3.": # Option 3 - Graph of date plotted against the time of all races of a certain distance
                print("\n")
                graph_distance = float(input("Which distance would you like to graph? Please enter the distance in meters. "))
                graph_times = []
                graph_dates = []
                for i in range(len(self.distances)):
                    if self.distances[i] == graph_distance:
                        graph_times.append(self.times[i])
                        graph_dates.append(self.dates[i])
                if graph_times == []:
                    print("Sorry, there are no races with that distance.")
                    return
                plt.scatter(graph_dates, graph_times)
                plt.xlabel("Date")
                plt.ylabel("Time (Seconds)")
                plt.title(f"{self.user_name}'s {graph_distance} Meter Races Over Time")
                plt.tight_layout()
                plt.savefig(f"{self.user_name.lower()}s_{str(graph_distance)}_races.png")
                plt.show()
                return

            elif action == "exit": # If the action is exit, return to the main menu
                return

            else: # Otherwise, ask to try again
                print("\n")
                print("I don't recognize that action. Let's try again.\n")


    def add_comments(self):
        self.get_comments() # First read the comments file

        while True:
            print("Here are the comment options:")
            print("1. Create a new comment to add to a race.")
            print("2. Edit an existing comment.")
            print("3. View existing comments.")
            action = input("Which would you like to do? Please enter the number: ") # Get the action

            # Action 1 - Add Comment
            if action == "1" or action == "1.":
                date = input("Please enter the date of the race, formated MM/DD/YYYY: ")
                search = input("Please enter the name of the race: ")
                date = datetime.strptime(date, "%m/%d/%Y")
                found = False
                for i in range(len(self.dates)):
                    if self.dates[i] == date:
                        if search in self.names[i]:
                            found = True
                            id = i
                            break
                if found is True:
                    comment = input("Please enter your comment: ")
                    date = datetime.now().strftime("%m/%d/%Y")
                    self.race_data[id].comments[date] = comment
                    print("\n")
                    print("Comment added!")
                    print("\n")
                else:
                    print("\n")
                    print("Sorry, I was unable to find that race. Let's try again.")
                    print("\n")

            # Action 2 - Edit an existing comment
            elif action == "2" or action == "2.":
                race_date = input("Please enter the date of the race, formated MM/DD/YYYY: ")
                search = input("Please enter the name of the race: ")
                race_date = datetime.strptime(race_date, "%m/%d/%Y")
                found = False
                for i in range(len(self.dates)):
                    if self.dates[i] == race_date:
                        if search in self.names[i]:
                            found = True
                            id = i
                            break
                if found is True:
                    for date, comment in self.race_data[id].comments.items():
                        print("\n")
                        print(f"On {date}, you wrote:\n")
                        print(comment)
                        print("\n")
                    comment_date = input("Please enter the date of the comment that you would like to edit: ")
                    new_comment = input("Please enter your new comment: ")
                    self.race_data[id].comments[comment_date] = new_comment
                    print("\n")
                    print("Comment successfully edited!")
                    print("\n")
                else:
                    print("\n")
                    print("Sorry, I was unable to find that race. Let's try again.")
                    print("\n")


            # Action 3 - View an existing comment
            elif action == "3" or action == "3.":
                date = input("Please enter the date of the race, formated MM/DD/YYYY: ")
                search = input("Please enter the name of the race: ")
                date = datetime.strptime(date, "%m/%d/%Y")
                found = False
                for i in range(len(self.dates)):
                    if self.dates[i] == date:
                        if search in self.names[i]:
                            found = True
                            id = i
                            break
                if found is True:
                    for date, comment in self.race_data[id].comments.items():
                        print("\n")
                        print(f"On {date}, you wrote:\n")
                        print(comment)
                        print("\n")
                else:
                    print("\n")
                    print("Sorry, I was unable to find that race. Let's try again.")
                    print("\n")


            # If action is "exit"
            elif action == "exit":
                with open(f"{self.user_name.lower()}s_running_comments.txt", "w") as outfile:
                    for i in range(len(self.race_data)):
                        race = self.race_data[i]
                        if race.comments:
                            for date, comment in race.comments.items():
                                outfile.write(str(i) + ", " + date + ", " + comment + "\n")
                return



    def get_comments(self):
        """
        Reads the comments file if it exists. Otherwise, create one.
        """
        try:
            with open(f"{self.user_name.lower()}s_running_comments.txt", "r") as outfile: # Try to read the comments file
                comments = outfile.readlines()
                for comment in comments:
                    unstripped_comment_data = comment.split(",")
                    comment_data = [data.strip() for data in unstripped_comment_data]
                    id, date, writing = comment_data
                    self.race_data[int(id)].comments[date] = writing # Add the comments to each race
        except(FileNotFoundError):
            with open(f"{self.user_name.lower()}s_running_comments.txt", "w") as outfile: # If the file does not exist, create it
                pass




if __name__ == "__main__":
    # Initializes the running data class
    user_running_data = Running_Data()
    # Greets the user and lists the things that can be done
    print("Hello! My name is Laney! I can help you analyze different running data!")
    user_running_data.get_user_name()
    print(f"Hello {user_running_data.user_name}!")
    print("\n")
    user_running_data.get_file_data()

    # Gets the action choice from the user
    action = None
    while action != "exit":
        print("Here are all of the things I can do:")
        print("1. Plot your races and show you your trajectory.")
        print("2. Add comments to races and read former comments.")
        print("3. Calculate your PRs.")
        print("What would you like to do today? Enter 'exit' to exit.")
        action = input("Please enter the number of the action you would like me to perform: ")

        # Action 1 - Race Plot
        if action == "1" or action == "1.":
            print("\n")
            user_running_data.race_plot()

        # Action 2 - Comments
        elif action == "2" or action == "2.":
            print("\n")
            user_running_data.add_comments()

        # Exit
        elif action == "exit":
            break

        # Otherwise, try again
        else:
            print("I don't recognize that action. Let's try again.")

        print("\n")

    # When the program is done, say goodbye
    print("\nThanks for coming! See you later!")