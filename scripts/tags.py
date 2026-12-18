import sys
import xml.etree.ElementTree as ET

root = ET.parse(sys.argv[1]).getroot()
# print(sorted({el.tag for el in root.iter()}))
print([child.tag for child in root])