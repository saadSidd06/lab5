# =================================================================
# CMPUT 175 - Introduction to the Foundations of Computation II
# Lab 5 - Music Queue
#
# ~ Created by CMPUT 175 Team ~
# =================================================================

# Install ytmusicapi using pip or pip3
from ytmusicapi import YTMusic
from structures import MusicQueue, Song, time_to_seconds
import os

NO_OF_RESULTS = 5

def clear():
    """
    Input: None
    Returns: None
    Working:
    This function clears terminal screen
    """
    if os.name == "posix":
        os.system('clear')
    else:
        os.system('cls')

def extract_artists(song_info):
    """
    Input: Data of the song as originally retrieved (dictionary format)
    Returns: All artists involved in the song as a string or "NA" if no artist info is available.
    Working:
    This function makes sure that all artists involved in a song show up in the final 
    representation.
    """
    # TODO: Implement this function
    text = ''
    index = 0
    # We loop through the list here because song_info is a list containing dictionaries
    for artist in song_info:
        name = artist.get('name', "NA").replace("\n", '') #if there is no information provided, then we simply default to NA
        if index == len(song_info) - 1: # last index
            text = text + name
            index += 1
        else:
            text = text + ", " + name
            index += 1
    return text

def song_search(query):
    """
    Input: Search query
    Returns: Top 5 results from the retrieved data
    Working:
    This function invokes the search method on YTMusic object with required arguments
    and returns the top "NO_OF_RESULTS" results.
    """
    # TODO: Implement this function
    ytmusic = YTMusic()
    results = ytmusic.search(query = query, limit = NO_OF_RESULTS, filter = "songs", ignore_spelling = False)
    return results

def filter_info(results):
    """
    Input: Search results in a JSON like format
    Returns: List of Song Objects
    Working:
    This function is supposed to extract the required information from the JSON,
    create Song objects and append them to a list. If an error occurs, raise an
    exception.
    """
    # TODO: Implement this function
    song_search_list = []
    for n in range(0, NO_OF_RESULTS, 1):
        try:
            title = results[n].get("title")
            name_id = (results[n].get("artists"))
            duration = (time_to_seconds(results[n].get("duration")))
            instance = Song((title).replace('\n', ''), extract_artists(name_id), duration)
            song_search_list.append(instance)
        except KeyError as e:
            raise Exception(f"Missing expected field {e} in search result {n+1}")
        except Exception as e:
            raise Exception(f"Error processing search result {n+1}: {e}")
    return song_search_list

def print_song_results(results):
    """
    Input: List containing "Song" objects
    Returns: None
    Working:
    This function is reponsible for printing the song results with a serial number beside them.
    """
    assert type(results[0]) == Song, "The list to be printed doesn't have the items of type 'Song'"

    print("RESULTS:")
    for i in range(len(results)):
        print(f"{i+1}. {results[i]}")

def search():
    """
    Input: None
    Return: A Song object representing the song the user wants to add into the Queue, or None if the user wants to go back
    Working:
    1. This function takes search query from the user
    2. Searches for the song using songSearch function
    3. Filters the information using filterInfo function
    4. Prints the song results using printSongResults function
    5. Asks for user choice
    6. Returns the chosen song information
    7. If the user wants to go back, it returns None
    """
    # TODO: Implement this function
    query = input("Search: ")
    unformatted_songs = song_search(query)
    songs = filter_info(unformatted_songs)
    print_song_results(songs)
    print("Choose one of the following options: ")
    x = (f"Enter a number (1-{NO_OF_RESULTS}) to add a song to playlist").ljust(9)
    y = ("Enter '0' to search again").ljust(9)
    z = ("Enter 'q' to go back").ljust(9)
    print(x)
    print(y)
    print(z)
    choice = input(">> ")
    while True:
        if choice == 'q':   # run string validation first
            return None
        elif choice == '0':
            return search()
        elif choice.isnumeric() and 1 <= int(choice) <= NO_OF_RESULTS:    # I don't want to deal with decimals, so convert to int
            return songs[int(choice)-1]
        else:
            print('Invalid input.')
            choice = input(">> ")

#def test_pipeline():
#    query = "Kendrick Lamar"  # any artist or song
#    print(f"Searching for: {query}\n")
#
#    # Step 1: Get raw results from your function
#    results = song_search(query)
#    print("Raw results from song_search():")
#    for r in results:
#        print(r)
#    print("\n")
#
#    # Step 2: Filter into Song objects
#    songs = filter_info(results)
#    print("Song objects after filter_info():\n")
#    for idx, song in enumerate(songs, 1):
#        print(f"{idx}. {song.name} | Artists: {song.artist} | Duration: {song.duration} sec")

def main():
    """
    Drive Function
    """
    queue = MusicQueue()
    clear()
    print("WELCOME\n")
    choice_str = """Choose one of the following options:
                    \t1. Add Song
                    \t2. Next Song
                    \t3. Show Queue
                    \t4. Clear Queue
                    \t5. Quit
                    \tEnter the choice (eg: 2)
                """
    contBuild = True
    try:
        while contBuild:

            print('Currently playing:')
            if queue.is_empty() == False: 
                print('  ',queue.peek(),'\n')
            else: 
                print('  ',"None",'\n')

            print(choice_str)
            choice = input('>> ')
            while choice not in ['1','2','3','4','5']:
                print('Invalid Input.')
                choice = input('>> ')
            
            if choice == '1':
                song = search()
                if song != None:
                    if queue.is_empty():
                        queue.enqueue_b(song)
                    else:
                        place = input("Where would you like to add the song:\n\t1. Top\n\t2. End\n>> ")
                        while place not in ['1','2']:
                            print('Invalid Input.')
                            place = input('>> ')
                        
                        if place == '1':
                            queue.enqueue_f(song)
                        elif place == '2':
                            queue.enqueue_b(song)
                    print("Song added successfully!")
                    input("\nPress enter key to continue...")

            elif choice == '2':
                clear()
                queue.dequeue()
                print('Now playing:')
                if queue.size() > 0:
                    print("  ",queue.peek())
                else:
                    print("   None")
                input("\nPress enter key to continue...")

            elif choice == '3':
                clear()
                try:
                    print(queue)
                    input("\nPress enter key to continue...")
                except Exception as e:
                    print(e)
            
            elif choice == '4':
                clear()
                queue.clear()
                print('The queue has been cleared!')
                input("\nPress enter key to continue...")

            elif choice == '5':
                contBuild = False
            
            clear()

    except Exception as e:
        print(e)

    print("Thanks for listening!")

if __name__ == "__main__":
    main()