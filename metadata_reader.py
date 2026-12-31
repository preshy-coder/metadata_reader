import os
import sys

from PIL import ExifTags, Image


def read_metadata(path):
    with Image.open(path) as image:
        exif = image.getexif()
        details = dict(exif)                        
        details.update(exif.get_ifd(0x8769))       
        gps = exif.get_ifd(0x8825)                 

        print("Size:", image.size)
        print("File size:", os.path.getsize(path), "bytes")
        for number, value in details.items():
            name = ExifTags.TAGS.get(number, number)
            if name not in ("ExifOffset", "GPSInfo", "MakerNote", "UserComment"):
                print(f"{name}: {value}")

        if gps:
            print("\nWARNING: this photo contains location data")
            for number, value in gps.items():
                print(f"{ExifTags.GPSTAGS.get(number, number)}: {value}")
        elif not details:
            print("No EXIF data found")


if len(sys.argv) != 2:
    print("Usage: python metadata_reader.py photo.jpg")
else:
    read_metadata(sys.argv[1])