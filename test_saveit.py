import saveit



def run_functionality_tests() -> None:
    # should be filled with assertions and other function calls
    test_query = "pasteurize"
    test_search_list = ["the", "their", "anthem", "rhetoric", "theorize", "cheat", "should", "hat", "cans"]
    search_results = saveit.search(test_search_list, test_query)
    print(search_results)
    print("best match: " + search_results[search_results["best match"]][0])
    print("all functionality tests passed")

def run_timing_test(subject: function, iterations: int) -> None:
    # run the subject function the number of times specified
    # print out the total time of the timing test, as well as the average for each run of the function
    pass


def main() -> None:
    run_functionality_tests()

    # uncomment this if you want to run the timing test function
    # run_timing_test()

if __name__ == "__main__":
    main()