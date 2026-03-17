import os
import csv
import re

def to_file_name(name):
    """Convert the given card name to a name representable as a file name.

    File names are alphanumeric with underscores and hyphens. Spaces are replaced with underscores. Everything else gets stripped.
    """
    name = re.sub(r"\s+", "_", name)
    name = re.sub(r"[^a-zA-Z0-9_-]", "", name)
    return name.lower()

images = {}
for n in os.listdir('.'):
    if n.endswith(".png"):
        # image
        images[os.path.splitext(n)[0]] = n

colonies = []
homeworlds = []
spacecraft = []
megastructures = []
treaties = []
espionage = []
with open('card-listing.csv', newline='') as csvfile:
    r = csv.DictReader(csvfile, delimiter=',', quotechar='"')
    for row in r:
        if row['colonies']:
            colonies.append(row['colonies'])
        if row['homeworlds']:
            homeworlds.append(row['homeworlds'])
        if row['spacecraft']:
            spacecraft.append(row['spacecraft'])
        if row['megastructures']:
            megastructures.append(row['megastructures'])
        if row['treaties']:
            treaties.append(row['treaties'])
        if row['espionage']:
            espionage.append(row['espionage'])

page = "<html><head><link rel='stylesheet' type='text/css' href='index.css' /></head><body>\n"

page += "<h1>Colonies</h1>\n"
page += "<div class='gallery'>\n"
for n in colonies:
    page += "<img src='" + images[to_file_name(n)] + "' />\n"
page += "</div>\n"

page += "<h1>Homeworlds</h1>\n"
page += "<div class='gallery'>\n"
for n in homeworlds:
    page += "<img src='" + images[to_file_name(n)] + "' />\n"
page += "</div>\n"

page += "<h1>Spacecraft</h1>\n"
page += "<div class='gallery'>\n"
for n in spacecraft:
    page += "<img src='" + images[to_file_name(n)] + "' />\n"
page += "</div>\n"

page += "<h1>Megastructures</h1>\n"
page += "<div class='gallery'>\n"
for n in megastructures:
    page += "<img src='" + images[to_file_name(n)] + "' />\n"
page += "</div>\n"

page += "<h1>Treaties</h1>\n"
page += "<div class='gallery'>\n"
for n in treaties:
    page += "<img src='" + images[to_file_name(n)] + "' />\n"
page += "</div>\n"

page += "<h1>Espionage</h1>\n"
page += "<div class='gallery'>\n"
for n in espionage:
    page += "<img src='" + images[to_file_name(n)] + "' />\n"
page += "</div>\n"

page += "</body></html>"

with open('index.html', 'w') as file:
    file.write(page)
