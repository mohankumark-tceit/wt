# xml_formatter.py

import xml.dom.minidom

# Example unformatted XML string
xml_string = """
<note><to>Mohank</to><from>Mohan</from><heading>Reminder</heading><body>Study BTech IT!</body></note>
"""

# Parse the XML string
dom = xml.dom.minidom.parseString(xml_string)

# Pretty print the XML with indentation
pretty_xml = dom.toprettyxml(indent="    ")

# Output formatted XML
print("Formatted XML:\n")
print(pretty_xml)

# Optionally, save to a file
with open("formatted_output.xml", "w") as f:
    f.write(pretty_xml)
