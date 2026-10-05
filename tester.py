from email.mime import image, text
import re
import subprocess
from urllib.parse import urlparse
import discord
from PIL import Image
import pytesseract
import datetime
import os
from dotenv import load_dotenv
rating=0
timedout=0
image = Image.open(f"sample")
gray_image = image.convert("L")
text = pytesseract.image_to_string(gray_image)
clean_text = text.replace("\x0c", "").strip()
nice_text=clean_text.lower()
if "mrbeast" in nice_text:
    rating = rating+1
if "joined april" in nice_text:
    rating = rating+1
if "follow me for a" in nice_text:
    rating = rating+1
if "beast games" in nice_text:
    rating = rating+1
if "crypto" in nice_text:
    rating = rating+2
if "media personality" in nice_text:
    rating = rating+1
if "kasowin" in nice_text:
    rating = rating+2
if "lacewin" in nice_text:
    rating = rating+2
if "haveawin" in nice_text:
    rating = rating+2
if "vip-club" in nice_text:
    rating = rating+2
if "vyro" in nice_text:
    rating = rating+1
if "gambwex" in nice_text:
    rating = rating+2
if "tuevox" in nice_text:
    rating = rating+2
if "bonus" in nice_text:
    rating = rating+1
if "withdraw" in nice_text:
    rating = rating+1
if "reward" in nice_text:
    rating = rating+1
if "beastgames" in nice_text:
    rating = rating+2
if "cenat" in nice_text:
    rating = rating+1
if "casino" in nice_text:
    rating = rating+1
if "casino" in nice_text:
    rating = rating+1
print(f'sample score: {rating}')