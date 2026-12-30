# file for testing XML handling

import xml.etree.ElementTree as ET

tree = ET.parse('HALDFIRS.xml')
root = tree.getroot()

primary_tag = root[2]
primary = {}
crew = {}
cargo = {}

for pair in primary_tag:
    if pair.tag == 'crew':
        crew[pair.text] = pair.attrib
    else:
        primary[pair.tag] = pair.text

print(primary)
print(crew)