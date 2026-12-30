# C,R,D basics done -- 11.12.2026

import xml.etree.ElementTree as ET
import sqlite3
import id

connection = sqlite3.connect('ocean.db')

class Edition:
    def __init__(self,edID,created,title,authindex,authfore,pp,width,height,format,isbn10,isbn13,year,month,day,crew,cargo):
        self.edID = edID
        self.created = created
        self.title = title
        self.authindex = authindex
        self.authfore = authfore
        self.pp = pp
        self.width = width
        self.height = height
        self.format = format
        self.isbn13 = isbn10
        self.isbn10 = isbn13
        self.year = year
        self.month = month
        self.day = day
        self.crew = crew
        self.cargo = cargo



                            # function to create new edition record
def create_record(edn):
    edn.edID = id.generate_record_id(edn.title,edn.authindex,edn.authfore)

    cur = connection.cursor()

    cur.execute(
        "INSERT INTO editions (edID,title,authindex,authfore,pp,width,height,format,isbn13,isbn10,year,month,day)"
        " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);",
        (edn.edID,edn.title,edn.authindex,edn.authfore,edn.pp,edn.width,edn.height,edn.format,
         edn.isbn10,edn.isbn13,edn.year,edn.month,edn.day)
    )


    connection.commit()


def read_record(edID):
    cur = connection.cursor()
    cur.execute(
        f"SELECT * FROM editions WHERE edID = {edID};"
    )

    for row in cur:
        edn = Edition(*row)

    return edn

def delete_record(edID):
    cur = connection.cursor()

    cur.execute(
        f"DELETE FROM editions WHERE edID = {edID};"
    )

    connection.commit()

def count_crew_links(edID):
    cur = connection.cursor()

    cur.execute(
        f"SELECT * FROM crew WHERE aboard = {edID};"
    )

    for row in cur:
        print(row)

def create_crewlink(edID,n_id,capacity):
    cur = connection.cursor()
    cur.execute(
        f"SELECT * FROM crew WHERE aboard = {edID} AND n_id = {n_id};"
    )

    cur.execute(
        f"INSERT INTO crew (aboard,n_id,capacity) VALUES (?, ?, ?);",
        (edID,n_id,capacity)
    )

    connection.commit()

# tree = ET.parse('HALDFIRS.xml')
# root = tree.getroot()


if __name__ == "__main__":

    ed_test = {"title":"First Nettles","authindex":"Hale","weight":"222"}

    query = "authindex"

    print(ed_test[query])

    # below is all testing
    #
    # crew={}
    # cargo=[]
    #
    #edn = Edition(None,None,'Hares on the mountain','Cassels','Imogen',94,140,214,'Perfect bound',None,9781917304160,2026,7,5,crew,cargo)
    #create_record(edn))

    # print(edn.authfore,edn.authindex,"   ",edn.title)
    # print(id.get_data_from_id(edn.edID))

    # crewlink.create_link(16718127690941,167181142,"AUTH")