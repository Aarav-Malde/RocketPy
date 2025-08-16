# ROCKETPY

from rocketpy import Environment, SolidMotor, Rocket, Flight    
# RocketPy is structured into four main classes, each one with its own purpose:
# Environment - Keeps data related to weather.
# Motor - Subdivided into SolidMotor, HybridMotor and LiquidMotor. Keeps data related to rocket motors.
# Rocket - Keeps data related to a rocket.
# Flight - Runs the simulation and keeps the results.



#ENVIRONMENT
env = Environment(latitude= 21.1702, longitude= -72.8311, elevation=1000)  #approximately the location of Surat, Gujarat

#First we must set the date of the simulation. 
#The date must be given in a tuple with the following format: (year, month, day, hour). 
#The hour is given in UTC time. Here we use the datetime library to get the date of tomorrow:
import datetime

tomorrow = datetime.date.today() + datetime.timedelta(days=1)

env.set_date(
    (tomorrow.year, tomorrow.month, tomorrow.day, 12)
)  # Hour given in UTC time

#now set an atmospheric model
env.set_atmospheric_model(type="Forecast", file="GFS")   #GFS being the global forecast system

env.info() #fetch data of how the weather will look like

