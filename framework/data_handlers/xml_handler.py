import xml.etree.ElementTree as ET

class XMLHandler:
    def parse_xml(self, file_path: str):
        tree = ET.parse(file_path)
        return tree.getroot()
