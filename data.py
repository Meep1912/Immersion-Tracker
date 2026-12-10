# Only file which should touch files
import sqlite3

# constants
LOGS_FILE = "logs.db"


# --------------------------- CONNECT TO DATABASE -------------------------------------

database_connection = sqlite3.connect(LOGS_FILE)
database_cursor = database_connection.cursor()

# -------------------------- CREATE TABLES --------------------------------------------

# cumulative table, media logs increment the time spent on each title
database_connection.execute("""CREATE TABLE IF NOT EXISTS cumulative (
                                    TITLE TEXT,
                                    MEDIA_TYPE TEXT,
                                    TIME_SPENT INTEGER,
                                    CHARACTERS INTEGER)""")

# specific table, records every log ever made (should join continius reccords)

database_connection.execute("""CREATE TABLE IF NOT EXISTS specific (
                                    MediaID INTEGER,
                                    TIME_SPENT INTEGER,
                                    DATE TEXT,
                                    TIME_START TEXT,
                                    TIME_END TEXT,
                                    CHARACTERS TEXT)""")

def new_entry(Title,Media_Type):
    database_cursor.execute("INSERT INTO cumulative VALUES (TITLE, MEDIA_TYPE)",(Title,Media_Type))
    database_cursor.commit()

def get_key(Text):
    # search the title field for words which contain the given text i.e. "HEL" would return "HEllO WORLD" and "HELL"
    database_cursor.execute("SELECT TITLE, rowid FROM cumulative WHERE TITLE LIKE %"+ Text + "%")

def append_entry(key, New_Title, New_Key):
    pass

def log(mediaID, time_spent, date, time_start, time_end, characters):
    database_cursor.execute("INSERT INTO specific VALUES (MediaID, TIME_SPENT, DATE TIME_START, TIME_END)", (mediaID, time_spent, date, time_start, time_end, characters))
    # get current time+chars spent
    cumulative_time_spent, cumulative_characters = database_cursor.execute("SELECT TIME_SPENT, CHARACTERS FROM cumulative WHERE rowid = "+mediaID)
    # increment values
    cumulative_time_spent += time_spent
    cumulative_characters += characters
    # set values in cumulative
    database_cursor.execute("INSERT INTO cumulative VALUES (TIME_SPENT, CHARACTERS)",(cumulative_time_spent,cumulative_characters))

    




