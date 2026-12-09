import random

                            # function to generate unique ID from title and author name
                            # titles are stripped of spaces and of initial "The"

def generate_record_id(title,authindex,authfore):
    id = 0

    title = striptitle_spaces_the(title)

    title = title[:4]
    auth = authindex.upper()[:3] + authfore.upper()[0]

    id = str(base27(title)).rjust(6,'0')+ str(base27(auth)).rjust(6,'0') + str(random.randint(0,99)).rjust(2,'0')

    return id


                            # function returns tuple (authfore,authindex,title) in uppercase of decoded record ID
                            # authfore is 1 letter; authindex 3 letters, title 4 letters

def get_title_auth_from_id(id):

    titleenc = id[:6]
    authenc = id[6:12]
    title = base27(titleenc)
    auth = base27(authenc).ljust(4,' ')
    authindex = auth[:3]
    authfore = auth[3]
    return (authindex,authfore,title)


def striptitle_spaces_the(title):
    title = title.upper()
    if title[:3] == "THE":
        title = title[3:]
    title = title.replace(' ','')
    if len(title) < 4:
        title = title.ljust(4,' ')
    print(title)
    return title

                            # function takes in uppercase strings, or integers,  and encodes them
                            # in and out of base 27 (" ", used for a blank character, is 0; 1-26 are A-Z)
def base27(input):
    input = str(input).replace(' ','')
    blankchar = " "

    if input.isnumeric():
        input = int(input)
        output = ""

        while input:
            char = input % 27
            if char > 0:
                output = chr(char+64) + output
            else:
                output = blankchar + output
            input = (input - char) // 27
        return output

    elif all(char.isalpha() or char.isspace() for char in input):
        output = 0
        power = 0

        while input:
            number = 0
            char = input[-1]
            if char is not blankchar:
                number = ord(input[-1])-64
            output += number * (27 ** power)
            input = input[:-1]
            power += 1
        return output

    else:
        print(input)
        return False



                            # tests below:

id = generate_record_id("Shapeshifting","Skyrme","Robyn")

print("ID:",id)

indexing = get_title_auth_from_id(id)
print(indexing)
