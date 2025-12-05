def create_database(filename):
    """
    Opens and creates a list from a file.
    :param filename: The name of the file to be opened.
    :return: Contents from the file in list-form.
    """
    data_file = open(filename, 'r')
    data_lines = data_file.readlines()

    database = {}
    for row in range(1, len(data_lines)): # iterates each row in the database skipping the header (first) line
        line = data_lines[row]
        entries = line.split(',') # creates individual strings between each ',' in the database
        db_entry = {"name": entries[11], "date": entries[1], "armed_with": entries[4], "age": entries[12],
                    "gender": entries[13], "race": entries[14], "state": entries[7]}
        # returns each row as a dictionary with these specified keys/values
        entry_id = int(entries[0])
        database[entry_id] = db_entry # enters the newly organized information into the database dictionary

    return database


def main():
    db = create_database('fatal-police-shootings-data.csv')
    print(db[1694]["name"]) # ID 1694
    for j in db: # searches for the state in the row
        if db[j]["state"] == "MN": # determines if the incident was in MN
            print(db[j]["name"]) # prints the name of the person


    race_counts = {} # creates an empty dictionary
    for entry in db.values(): # iterates over each row in the database's values only
        race = entry["race"] # creates a variable to become a key for entering each race into the empty dictionary
        race_counts[race] = race_counts.get(race, 0) + 1 # creates an accumulator for the # of times each race
                                                         # occurs in the data

    sum_race_counts = sum(race_counts.values())
    print(f"The fraction of unarmed fatal police shootings with a black subject is: {race_counts.get('B', 0) / sum_race_counts:.2f}")



if __name__ == "__main__":
    main()
