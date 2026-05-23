import csv 
#csv is a module to read/write excel files
import os
#OS module helps us interact with pc files
from difflib import get_close_matches
#diff lab is a fuzzy matcher.It can match jhaukhel with jhaukhal
from bs4 import BeautifulSoup
#parses html code
import time
import re 
# finds patterns in text 
import random 
#generates random numbers 
import statistics
from datetime import datetime
#handling dates and times 

class NepalHousePredictor:
    def __init__(self):
        self.location_data=[] # empty list.csv file will fill this list
        self.address_history=[] # stores previous predicitons made by software
        self.load_address_data()#calling function that loads data from files 

    #Loading saved data 
    def load_address_data(self):
        if not os.path.exists('path/path/file.csv'):
            self.create_sample_location_data()
            #if file doesnot exist create one.
