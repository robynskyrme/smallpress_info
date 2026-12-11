# C,R,D basics done -- 11.12.2026

import xml.etree.ElementTree as ET
import id
import sqlite3

connection = sqlite3.connect('ocean.db')

class Edition:
    def __init__(self,edn_id,created,title,authindex,authfore,press,pp,width,height,format,isbn10,isbn13,year,month,day):
        self.edn_id = edn_id
        self.created = created
        self.title = title
        self.authindex = authindex
        self.authfore = authfore
        self.press = press
        self.pp = pp
        self.width = width
        self.height = height
        self.format = format
        self.isbn13 = isbn10
        self.isbn10 = isbn13
        self.year = year
        self.month = month
        self.day = day


                            # function to create new edition record
def create_record(edn):
    edn.edn_id = id.generate_record_id(edn.title,edn.authindex,edn.authfore)

    cur = connection.cursor()

    cur.execute(
        "INSERT INTO editions (edn_id,title,authindex,authfore,press,pp,width,height,format,isbn13,isbn10,year,month,day) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);",
        (edn.edn_id,edn.title,edn.authindex,edn.authfore,edn.press,edn.pp,edn.width,edn.height,edn.format,edn.isbn10,edn.isbn13,edn.year,edn.month,edn.day)
    )

    connection.commit()


def read_record(edn_id):
    cur = connection.cursor()
    cur.execute(f"SELECT * FROM editions WHERE edn_id = {edn_id};")

    for row in cur:
        edn = Edition(*row)

    return edn

def delete_record(edn_id):
    cur = connection.cursor()

    cur.execute(
        "DELETE FROM editions WHERE edn_id = " + str(edn_id) + ";"
    )

    connection.commit()




# tree = ET.parse('HALDFIRS.xml')
# root = tree.getroot()


if __name__ == "__main__":

    # below is all testing

#    edn = Edition(None,None,'Hares on the mountain','Cassels','Imogen','Tenement Press',94,140,214,'Perfect bound',None,9781917304160,2026,7,5)
#    create_record(edn)
#    delete_record(17690906718172)
#    edn = read_record(17690906718161)
#    print(edn.authfore,edn.authindex,"   ",edn.title)
#    print(id.get_data_from_id(edn.edn_id))