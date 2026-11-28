
from matplotlib import pyplot as plt
import numpy as np


class Race: # A class for each race 

    def __init__(self, date, distance, unit, time, place, name):
        """Initializes the following:
            self.date (str): The date of the race.
            self.distance (str): The distance of the race.
            self.units (str): The unit of the race distance.
            self.time (str): The finish time.
            self.place (str): The finish place.
            self.name (str): The name of the race.
        
        """
        self.date = date
        self.distance = distance
        self.unit = unit
        self.time = time
        self.place = place
        self.name = name

class Running_Data:

    def __init__(self):
        """Initializes the filename as 'None.'"""
        self.filename = None # Filename initialized as 'None'
        self.race_data = [] # Initializes a list of all of the races
        self.dates = [] # Initializes lists for the dates, distances, units, mile distances, times, places, and names
        self.distances = []
        self.units = []
        self.mile_distances = []
        self.times = []
        self.places = []
        self.names = []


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
                self.filename = input("Please enter the filename of the file containing your race data: ")
                with open(self.filename, "r") as file:
                    data = file.readlines() # Read the file and get the data
                    break
            except(OSError): # If the filename is invalid, catch the exception and ask for another one
                print(f"{self.filename} is an invalid filename.")

        print("Successfully accessed the file!")

        # Creates a new race node
        for line in data:
            data_points = line.split(",")
            stripped_data_points = [item.strip() for item in data_points]
            date, joined_distance, chip_time, place, name = stripped_data_points
            distance, unit = joined_distance.split()
            distance = float(distance)
            minutes, seconds = chip_time.split(":")
            time = (float(minutes) * 60) + float(seconds)
            if unit == "meters":
                mile_distance = distance / 1609.34
            else:
                mile_distance = distance
            new_race = Race(date, distance, unit, time, place, name)
            self.race_data.append(new_race)

            # Adds each new data point to its respective list
            self.dates.append(date)
            self.distances.append(distance)
            self.units.append(unit)
            self.mile_distances.append(mile_distance)
            self.times.append(time)
            self.places.append(place)
            self.names.append(name)

        self.get_prs()


    def get_prs(self):
        """ Using the race data just pulled from the datafile, find the fastest times from the 400m, the 800m, the 1500m,
            the 1600m, the mile, the 3000m, the 3200m, the 3 mile, the 5000m, and the 10000m, add them to a dictionary, and
            save an an attribute (self.prs).
        """
        prs = {"400m": np.inf, "800m": np.inf, "1500m": np.inf, "1600m": np.inf, "mile": np.inf, "3k": np.inf,
                    "3200m": np.inf, "3mile": np.inf, "5k": np.inf, "10k": np.inf} # Initialize all of the PRs as np.inf

        for race in self.race_data: # Go through the list of distances, find the right races, and compare to the current PR
            if race.distance == 400 and race.unit == "meters": # Check for 400m
                if race.time < prs["400m"]:
                    prs["400m"] = race.time

            elif race.distance == 800 and race.unit == "meters": # Check for 800m
                if race.time < prs["800m"]:
                    prs["800m"] = race.time

            elif race.distance == 1500 and race.unit == "meters": # Check for 1500m
                if race.time < prs["1500m"]:
                    prs["1500m"] = race.time

            elif race.distance == 1600 and race.unit == "meters": # Check for 1600m
                if race.time < prs["1600m"]:
                    prs["1600m"] = race.time

            elif race.distance == 1 and race.unit == "miles": # Check for 1 mile
                if race.time < prs["mile"]:
                    prs["mile"] = race.time

            elif race.distance == 3000 and race.unit == "meters": # Check for 3k
                if race.time < prs["3k"]:
                    prs["3k"] = race.time

            elif race.distance == 3200 and race.unit == "meters": # Check for 3200
                if race.time < prs["3200m"]:
                    prs["3200m"] = race.time

            elif race.distance == 3 and race.unit == "miles": # Check for 3 mile
                if race.time < prs["3mile"]:
                    prs["3mile"] = race.time

            elif race.distance == 5000 and race.unit == "meters": # Check for 5k
                if race.time < prs["5k"]:
                    prs["5k"] = race.time

            elif race.distance == 10000 and race.unit == "meters": # Check for 10k
                if race.time < prs["10k"]:
                    prs["10k"] = race.time

        self.prs = prs


    def race_plot(self):
        """
        Plots the race data from recent races.
        """
        if self.filename is None:
            self.get_file_data()
        print("I can plot several different kinds of graphs.")
        print("1. A graph of all of my PRs plotted against the distances.")
        print("2. A graph of all of my races plotted against the distances.")
        print("3. A graph of all times from a certain distance of race plotted against the date.")
        action = input("Which one would you like to do? Please enter the number: ")

        if action == "1" or action == "1.": # Option 1 - PRs plotted against the distances
            x_values = list(self.prs.keys())
            y_values = list(self.prs.values())
            print(y_values)
            plt.scatter(x_values, y_values)
            plt.show()



if __name__ == "__main__":
    # Initializes the running data class
    user_running_data = Running_Data()
    # Greets the user and lists the things that can be done
    print("Hello! My name is Laney! I can help you analyze different running data! Here are some of the things I can do:")

    # Gets the action choice from the user
    action = None
    while action != "exit":
        print("1. Plot your recent races and show you your trajectory.")
        print("2. Search former races and add comments.")
        print("What would you like to do today? Please enter 'exit' to exit.")
        action = input("Please enter the number of the action you would like me to perform: ")

        # Action 1 - Race Plot
        if action == "1" or action == "1.":
            user_running_data.race_plot()

        if action == "exit":
            break