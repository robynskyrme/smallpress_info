import xml.etree.ElementTree as ET
import id.py

tree = ET.parse('HALDFIRS.xml')
root = tree.getroot()

print(root.tag)