import xml.etree.ElementTree as ET

tree = ET.parse('HALDFIRS.xml')
root = tree.getroot()

print(root.tag)