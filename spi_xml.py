# file for testing XML handling

import xml.etree.ElementTree as ET

tree = ET.parse('HALDFIRS.xml')
root = tree.getroot()

index_tag = root[0]
get_tag = root[1]
primary_tag = root[2]

index = {}
weblinks = {}
primary = {}
crew = {}
cargo = {}

for pair in index_tag:
    if pair.tag == 'title':
        index['title'] = pair.text
    if pair.tag == 'crew' and pair.attrib['is'] == 'author':
        index['author'] = (pair.text, pair.attrib['id'])
    if pair.tag == 'cargo':
        index['cargo'] = (pair.text, pair.attrib['id'])

for pair in get_tag:
    if pair.tag == 'webpage':
        if pair.attrib:
            weblinks[pair.text] = pair.attrib
        else:
            weblinks[pair.text] = ''


for pair in primary_tag:
    if pair.tag == 'crew':
        crew[pair.attrib['id']] = (pair.text,pair.attrib['is'])
    else:
        primary[pair.tag] = pair.text

print('INDEX:',index)
print('GET:',weblinks)
print('PRIMARY:',primary)
print('CREW:',crew)