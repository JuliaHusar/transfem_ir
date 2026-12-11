import os
from bs4 import BeautifulSoup

def check_prefixes():
    xml_files = os.listdir("papers_annotated")
    i = 0
    prefix_dict = { "0": 0, "S": 0, "B": 0}
    for xml_file in xml_files[i:]:
       # convert_to_json(xml_file, i)
        if xml_file[0] not in prefix_dict:
            prefix_dict[xml_file[0]] = 0
        prefix_dict[xml_file[0]] += 1
        i += 1
    return prefix_dict

def check_matching_doi():
    """
    Checks if citation returned by crossref matches the doi of the paper itself
    :return:
    """

if __name__ == '__main__':
    print(check_prefixes())