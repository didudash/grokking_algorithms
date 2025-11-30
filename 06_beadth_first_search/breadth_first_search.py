from collections import deque

GRAPH = {
    "You": ["Alice", "Bob", "Claire"],
    "Bob": ["Anuj", "Peggy"],
    "Alice": ["Peggy"],
    "Claire": ["Thom", "Jonny"],
    "Anuj": [],
    "Peggy": [],
    "Thom": [],
    "Jonny": [],
}


def person_is_seller(person: str) -> bool:
    sellers = ["Anuj"]
    if person in sellers:
        return True
    else:
        return False


def simple_bf_search(name: str) -> None:
    search_queue: deque = deque()
    search_queue += GRAPH[name]
    searched = []

    while search_queue:
        person = search_queue.popleft()
        if not person in searched:
            if person_is_seller(person):
                print(f"{person} is a mango seller")
            else:
                search_queue += GRAPH[person]
                searched.append(person)
    return


def bf_search_with_degree_of_separation(name: str) -> None:
    search_queue: deque = deque()

    # Add initial neighbors with degree 1
    for neighbor in GRAPH[name]:
        search_queue.append((neighbor, 1))

    searched = []

    while search_queue:
        person, degrees_of_separation = search_queue.popleft()

        if person not in searched:
            if person_is_seller(person):
                print(
                    f"{person} is a mango seller, with {degrees_of_separation}"
                    f" degree/s of separation from {name}"
                )
                return
            else:
                for neighbor in GRAPH[person]:
                    search_queue.append((neighbor, degrees_of_separation + 1))
                searched.append(person)

    print(f"No mango seller found starting from {name}")


simple_bf_search("Bob")
bf_search_with_degree_of_separation("You")
