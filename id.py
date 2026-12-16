import random

                            # function to generate unique ID from title and author indexname and initial
                            # title (first 4 chars) = 6 digits; 3 chars of name + initial = 6 digits
                            # e.g. 'First Nettles' by Dom Hale encoded as HALD | FIRS
                            #                                         = 176740 | 139291
                            # encoding used is base 28 with 0 and 27 = @, [
                            #           @ is used for null, or any non-alpha character (ascii 64 = 64 + 0)
                            #           A-Z are themselves (ascii 64 + 1 through 64 + 26)
                            # (whitespace is stripped)

def generate_record_id(title,authindex,authfore):
    id = 0

    title = prepare_text(title)

    title = title[:4]

    auth = generate_name_id(authindex,authfore)

    id = generate_name_id(authindex,authfore) + str(base28(title)).rjust(6,'0') + str(random.randint(1,99)).rjust(2,'0')

    return id


def generate_name_id(authindex,authfore):
    authindex = prepare_text(authindex)
    if not authfore:
        authfore = '@'
    auth = authindex.upper()[:3] + authfore.upper()[0]
    auth = str(base28(auth)).rjust(6,'0')
    return auth



                            # function returns tuple (authfore,authindex,title) in uppercase of decoded record ID
                            # authfore is 1 letter; authindex 3 letters, title 4 letters

def get_data_from_id(id):

    if len(str(id)) != 14:
        return False

    id = str(id)

    titleenc = id[6:12]
    authenc = id[:6]
    title = base28(titleenc).ljust(4,'_')
    auth = base28(authenc).ljust(4,'_')
    authindex = auth[:3]
    authfore = auth[3]
    return (authindex,authfore,title)



                            # function to 1) uppercase string;
                            # 2) remove initial "The " if present;
                            # 3) strip all whitespace;
                            # 4) convert ANY non-alpha (including numerals) to '[';
                            # 5) if resulting string is empty, convert to null-characters to '@';

def prepare_text(input):
    input = input.upper()
    if input[:4] == 'THE ':
        input = input[3:]
    input = input.replace(' ','')

    output = ''

    for char in input:
        if char.isalpha():
            output += char
        else:
            output += '['


    if len(output) < 4:
        output = output.ljust(4,'@')
    return output

                            # function takes in strings, or integers, and encodes them
                            # in and out of base 28 (1-26 are A-Z; '@' (0) is space; '[' (27) = non-alpha chars)
def base28(input):
    input = str(input)

    if input.isnumeric():
        input = int(input)-100000
        output = ''

        while input:
            char = input % 28
            output = chr(char+64) + output
            input = (input - char) // 28

        return output

    else:
        output = 0
        power = 0

        while input:
            number = 0
            char = input[-1]
            number = ord(input[-1]) - 64
            output += number * (28 ** power)
            input = input[:-1]
            power += 1
        return output + 100000




                            # tests below:
# #
# editions = [('First Nettles','Hale','Dom'),
#            ('Shapeshifting','Skyrme','Robyn'),
#            ('Night Waters','Pratyushka',''),
#            ('The T(y)ranny','Rumfitt','Alison'),
#            ('A','Zukofsky','Louis'),
#            ('101','The Winter Olympics','')]
# #
# for edition in editions:
#      id = generate_record_id(edition[0],edition[1],edition[2])
#      print('ID:',id)
#      indexing = get_data_from_id(id)
#      print(indexing,'\n')
# #
if __name__ == "__main__":
    print(generate_name_id("Cassels","Imogen"))
#
#
#      print(generate_name_id("YYY","Y"))
#      print(generate_record_id("Hares on the mountain","Cassels","Imogen"))
#      print(generate_record_id("First Nettles","Hale","Dom"))
#
#      print(get_data_from_id("06718117690958"))

