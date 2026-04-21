import matplotlib.pyplot as plt
import serial #for the serial connections
#import streamlit as st
import csv
import time   
import pandas as pd  # for data handling managing time-series data  # for data analysis and plotting 
from matplotlib.animation import FuncAnimation  # for interactiveness
from datetime import datetime
from collections import deque


Port= "COM5"
BaudRate=115200
MaxPoints=50 


# Setup 

serialport= serial.Serial(Port,BaudRate,timeout=1)
DataLog=[]
distances= deque(maxlen=MaxPoints)
plt.ion()  # makes it interactive 


#functions 

def ReadLine():
    line=serialport.readline().decode().strip()
    return line


def ProcessData(line):
    try: 
        distance = float(line)
        return distance

    except:
        return None
    
def LogData(distance):
    entries={
        "time": datetime.now(),
        "distance": distance
    }
    DataLog.append(entries)

    if len(DataLog)%20 == 0 :
        df = pd.DataFrame(DataLog)
        df.to_csv("dataLog.csv",index=False)
        print("Saved to a CSV file.")


def updatePlot(distance):
    distances.append(distance)
    

    df= pd.DataFrame(list(distances),columns=["distance"])
    smooth =df["distance"].rolling(5).mean() 

    plt.clf()
    plt.plot(list(distances),color="blue",linewidth=2,label = "RAW")
    plt.plot(smooth,color="red",linewidth=2,label="Smoothed")

    plt.title(f"Live distances: {distance} cm ")
    plt.xlabel("Samples")
    plt.ylabel("Distanc (cm)")
    plt.ylim(0,300)

    plt.pause(0.001)

    


#Main loop 

while True:
    line = ReadLine()

    if not line:
        continue

    print(f"RAW: {line}")

    distance = ProcessData(line)

    if distance is None:
        continue

    print(f"Distance : {distance}")


    if distance <20:
        print("Object is to close")

    LogData(distance)

    updatePlot(distance)

