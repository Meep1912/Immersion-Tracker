# Only file which should touch files
import sqlite3

# constants
LOGS_FILE = "logs.db"
LONGTERM_FILE = "longterm.db"


# --------------------------- CONNECT TO DATABASES -------------------------------------
global database_s_connection, data_base_c_connection
database_c_connection = sqlite3.connect(LONGTERM_FILE)
database_s_connection = sqlite3.connect(LOGS_FILE)


# -------------------------- CREATE TABLES --------------------------------------------

# cumulative table, media logs increment the time spent on each title
database_c_connection.execute("""CREATE TABLE IF NOT EXISTS cumulative (
                                    TITLE TEXT,
                                    MEDIA_TYPE TEXT,
                                    TIME_SPENT INTEGER,
                                    CHARACTERS INTEGER)""")

# specific table, records every log ever made (should join continius reccords)
database_s_connection.execute("""CREATE TABLE IF NOT EXISTS specific (
                                    MediaID INTEGER,
                                    TIME_SPENT INTEGER,
                                    DATE TEXT,
                                    TIME_START TEXT,
                                    TIME_END TEXT,
                                    CHARACTERS TEXT)""")

def new_entry(Title,Media_Type):
    global database_c_connection
    database_c_cursor.execute("INSERT INTO cumulative VALUES (TITLE, MEDIA_TYPE)",(Title,Media_Type))
    database_c_cursor.commit()

def get_key(Text):
    global database_c_connnection
    # search the title field for words which contain the given text i.e. "HEL" would return "HEllO WORLD" and "HELL"
    database_c_cursor.execute("SELECT TITLE, rowid FROM cumulative WHERE TITLE LIKE %"+ Text + "%")

def append_entry(key, New_Title, New_Key):
    pass

def log(mediaID, time_spent, date, time_start, time_end, characters):
    global database_c_cursor, database_s_cursor
    database_s_cursor.execute("INSERT INTO specific VALUES (MediaID, TIME_SPENT, DATE TIME_START, TIME_END)", (mediaID, time_spent, date, time_start, time_end, characters))
    # get current time+chars spent
    cumulative_time_spent, cumulative_characters = database_s_cursor.execute("SELECT TIME_SPENT, CHARACTERS FROM cumulative WHERE rowid = "+mediaID)
    # increment values
    cumulative_time_spent += time_spent
    cumulative_characters += characters
    # set values in cumulative
    database_c_cursor.execute("INSERT INTO cumulative VALUES (TIME_SPENT, CHARACTERS)",(cumulative_time_spent,cumulative_characters))

    




