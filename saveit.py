# TODO import CSV library
# TODO import JSON library

from datetime import datetime

# TODO learn how the JSON library works
# TODO learn about the csv library classes




def gen_ID() -> str: # TODO
    # use a hashing function to generate a unique ID
    pass

def find_dtype() -> str:
    pass

def gen_metadata(data) -> dict: # TODO
    # should return a dictionary of each of the pieces of metadata
    metadata = dict()
    metadata["date_and_time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    metadata["datatype"] = type(data) # TODO make this more robust, use find_dtype()

    return metadata

def create_csv_save() -> None:
    pass

def clear_csv_save(filename: str) -> None:
    pass

def save_to_csv(data, filename: str) -> None:
    # should take dicts, lists, and most other datatypes, and be able to save them

    # if there isn't a file with the filename yet, call create_csv_save() first
    if type(data) == dict:
        data_to_save = data
    else:
        # convert data to a dict, then put that in data_to_save
        pass

    # save data_to_save


def string_match_level(entry: str, query: str) -> float:
    # returns a value between 0 and 1 inclusive
    if query == entry:
        return 1.0
    elif query.casefold() == entry.casefold():
        return 0.99
    elif query in entry:
        return len(query) / len(entry)
    elif entry in query:
        return len(entry) / (1.5 * len(query))

    iterated_match_level = 0.0
    entry_list = list(entry)
    query_list = list(query)
    for char in query_list:
        if char in entry_list:
            entry_list.remove(char)
            iterated_match_level += 0.10

    return min(0.9, iterated_match_level)
def search(entries: list, query: str) -> dict:
    # returns a dictionary with match levels as keys, lists of entries of that match level as values
    # also returns best match level under key "best match"
    # this is to allow the user to access the list of best results easily
    '''
    for query: "the", entry "the" should have highest match level, "their", "anthem", and "theorize" should be lower,
    "rhetoric" should be lower, "cheat" should be lower, "hat" should be lower, and "should" should be the lowest of them all
    '''
    match_values = dict()

    best_match_level = 0

    for entry in entries:
        entrys_match_level = string_match_level(query, entry)
        if entrys_match_level > best_match_level:
            best_match_level = entrys_match_level
        try:
            match_values[entrys_match_level].append(entry)
        except KeyError:
            match_values[entrys_match_level] = [entry]


    match_values["best match"] = best_match_level
    return match_values


def main() -> None:
    pass

if __name__ == "__main__":
    main()