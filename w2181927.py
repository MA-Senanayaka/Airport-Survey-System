"""
****************************************************************************
Additional info
 1. I declare that my work contins no examples of misconduct, such as
 plagiarism, or collusion.
 2. Any code taken from other sources is referenced within my code solution.
 3. Student ID: 
 4. Date: 
****************************************************************************
"""
from graphics import *
import csv
import math

#Airline and airport codes 
airport_codes= {
    "LHR": "London Heathrow",
    "MAD": "Madrid Adolfo Suárez-Barajas", 
    "CDG": "Charles De Gaulle International",
    "IST": "Istanbul Airport International",
    "AMS": "Amsterdam Schiphol",
    "LIS": "Lisbon Portela",
    "FRA": "Frankfurt Main",
    "FCO": "Rome Fiumicino",
    "MUC": "Munich International",
    "BCN": "Barcelona International"
}


airline_codes = {
    'BA': 'British Airways',
    'AF': 'Air France',
    'AY': 'Finnair',
    'KL': 'KLM',
    'SK': 'Scandinavian Airlines',
    'TP': 'TAP Air Portugal',
    'TK': 'Turkish Airlines',
    'W6': 'Wizz Air',
    'U2': 'easyJet',
    'FR': 'Ryanair',
    'A3': 'Aegean Airlines',
    'SN': 'Brussels Airlines',
    'EK': 'Emirates',
    'QR': 'Qatar Airways',
    'IB': 'Iberia',
    'LH': 'Lufthansa'
}

def load_csv(CSV_chosen):
    """
    This function loads any csv file by name (set by the variable 'selected_data_file') into the list "data_list"
    YOU DO NOT NEED TO CHANGE THIS BLOCK OF CODE
    """
    data_list = []  
    with open(CSV_chosen, 'r') as file:
        csvreader = csv.reader(file)
        header = next(csvreader)
        for row in csvreader:
            data_list.append(row)
    return data_list

def write_text_file(output_list, loop_program):
    
    if loop_program == 'N':
        with open('results.txt', 'w') as text:
            for line in output_list:
                text.write(line)
                text.write('\n')
    elif loop_program == 'Y':
        with open('results.txt', 'a') as text:
            for line in output_list:
                text.write(line)
                text.write('\n')

def flights_per_hour(data_list, airline_code):
    
    flight_list = [0,0,0,0,0,0,0,0,0,0,0,0]  
    for i in data_list:
        if i[1][:2] == airline_code:  
            hour = int(i[2].split(':')[0])  
            flight_list[hour] += 1
    return flight_list

#************************************************************************************************************


loop_program = 'N' 

while True:
    
    data_list = []
    data_for_text = []
    
    print("\n" + "=" * 60)
    print("AIRPORT DATA ANALYSIS PROGRAM")
    print("=" * 60)

    #Getting Inputs 
    while True:
       c_code = input("please enter a three-letter city code: ")
       c_code = c_code.upper()
       if len(c_code) == 3:
           if c_code in airport_codes:
               break
           else:
               print("Unavailable city code - ", end="") 
       else:
           print("Wrong length Code - ", end="")

    while True:
        try:
            year = int(input("Please enter the year required in the format YYYY: "))
            if year >= 2000 and year <= 2025:
                break
            else:
                print("Out of range - please enter a value from 2000 to 2025") 
        except ValueError:
            print("Invalid input - please enter a valid year in YYYY format")

    #Create the filename and load the data
    selected_data_file = f"{c_code}{year}.csv"
    data_list = load_csv(selected_data_file) 

    
    print("\n" + "*" * 60)
    print(f"{selected_data_file} selected - Planes departing {airport_codes[c_code]} {year}")
    print("*" * 60)

   
    data_for_text.append("*" * 60)
    data_for_text.append(f"{selected_data_file} selected - Planes departing {airport_codes[c_code]} {year}")
    data_for_text.append("*" * 60)

    

    #Total number of flights
    total_flights = len(data_list)
    print("1. The total number of flights from this airport was:", total_flights)
    data_for_text.append(f"The total number of flights from this airport was {total_flights}")

    #Flights from Terminal 2
    terminal_flights = 0
    for flight in data_list:
        if flight[8] == "2":  
            terminal_flights += 1
    print("2. The total number of flights departing Terminal Two was:", terminal_flights)
    data_for_text.append(f"The total number of flights departing Terminal Two was {terminal_flights}")

    #Flights under 600 miles 
    short_flights = 0
    for flight in data_list:
        try:
            distance = int(flight[5])  
            if distance < 600:
                short_flights += 1
        except ValueError:
            continue
    print("3. The total number of departures on flights under 600 miles was:", short_flights)
    data_for_text.append(f"The total number of departures on flights under 600 miles was {short_flights}")

    #Number of Air France Flights 
    france_flights = 0
    for flight in data_list:
        if flight[1].startswith("AF"):
            france_flights += 1
    print("4. There were", france_flights, "Air France flights from this airport.")
    data_for_text.append(f"There were {france_flights} Air France flights from this airport")

    #Flights in temperatures below 15°C
    cold_flights = 0
    for flight in data_list:
        weather = flight[10]  
        
        temp_str = weather.split('°C')[0]
        try:
            temperature = int(temp_str)
            if temperature < 15:
                cold_flights += 1
        except ValueError:
            continue
    
    print("5.There were",cold_flights,"flights departing in temperatures below 15 degrees.")
    data_for_text.append(f"There were {cold_flights} flights departing in temperatures below 15 degrees")

    #Average BA flights per hour
    ba_flights = 0
    for flight in data_list:
        if flight[1].startswith("BA"):
            ba_flights += 1

    avg_ba_per_hour = round(ba_flights / 12, 2)  
    
    print("6. There was an average of",avg_ba_per_hour,"British Airways flights per hour from this airport.")
    data_for_text.append(f"There was an average of {avg_ba_per_hour} British Airways flights per hour from this airport")

    #Percentage of BA flights
    ba_percentage = round((ba_flights / total_flights) * 100, 2)
    
    print("7. British Airways planes made up",ba_percentage,"% of all departures.")
    data_for_text.append(f"British Airways planes made up {ba_percentage}% of all departures")

    #Percentage of delayed Air France flights
    delayed_air_france = 0
    for flight in data_list:
        if flight[1].startswith("AF"):
            if flight[2] != flight[3]: 
                delayed_air_france += 1

    delayed_af_percentage = 0
    if france_flights > 0:
        delayed_af_percentage = round((delayed_air_france / france_flights) * 100, 2)
    
    print("8.",delayed_af_percentage, "% of Air France departures were delayed.")
    data_for_text.append(f"{delayed_af_percentage}% of Air France departures were delayed")

    #Hours with rain
    rain_hours = set()
    for flight in data_list:
        weather = flight[10].lower()
        if "rain" in weather:
            
            hour = flight[2][:2]
            rain_hours.add(hour)
            
    total_rain_hours = len(rain_hours)
    print("9. There were",total_rain_hours,"hours in which rain fell.")
    data_for_text.append(f"There were {total_rain_hours} hours in which rain fell")

    #Least common destination
    destination_count = {}
    for flight in data_list:
        dest_code = flight[4]  
        if dest_code in destination_count:
            destination_count[dest_code] += 1
        else:
            destination_count[dest_code] = 1

    #Find the minimum frequency
    if destination_count:
        min_count = min(destination_count.values())
        least_common = [airport_codes[code] for code, count in destination_count.items() if count == min_count]
        print("10. The least common destination are:",least_common)
        data_for_text.append(f"The least common destination(s) are {least_common}")
    else:
        print("10. No destination data found")
        data_for_text.append("No destination data found")

    print("=" * 50)
    data_for_text.append("=" * 50)

    #Save results to file
    write_text_file(data_for_text, loop_program)
    print("\n✓ Results have been saved to 'results.txt'")

    #Histogram 
    print("\n" + "=" * 50)
    print("HISTOGRAM")
    print("=" * 50)

    
    while True:
        airline_code = input("Enter a two-character Airline code to plot a histogram: ")
        airline_code = airline_code.upper()
        if airline_code not in airline_codes:
            print("Unavailable Airline code please try again.")
        else:
            break

    #Getting the flights per hour
    flight_list = flights_per_hour(data_list, airline_code)

    #Drawing the histogram
    win = GraphWin("Histogram", 600, 600)
    win.setBackground("white")

    
    airline_title = f"Departures by hour for {airline_codes[airline_code]} from {airport_codes[c_code]} {year}"
    header = Text(Point(300, 40), airline_title)
    header.setSize(12)
    header.setTextColor("black")
    header.draw(win)

    #Drawing the x axis
    x_axis = Line(Point(60, 560), Point(560, 560))
    x_axis.setFill("blue")
    x_axis.setWidth(3)
    x_axis.draw(win)

    #Drawing the y axis
    y_axis = Line(Point(60, 80), Point(60, 560))
    y_axis.setFill("blue")
    y_axis.setWidth(3)
    y_axis.draw(win)

    
    max_flights = max(flight_list) if flight_list else 1
    line_width = 430 / max_flights  

    
    y_position = 540 

    for hour in range(12):
        
        point1 = Point(60, y_position)
        point2 = Point(60 + line_width * flight_list[hour], y_position)
        bar = Line(point1, point2)
        bar.setWidth(30)  
        bar.setFill("blue")
        bar.setOutline("darkblue")
        bar.draw(win)
        
        
        hour_label = Text(Point(40, y_position), f"{hour:02d}:00")
        hour_label.setSize(10)
        hour_label.draw(win)
        
        
        count_label = Text(Point(70 + line_width * flight_list[hour], y_position), str(flight_list[hour]))
        count_label.setSize(10)
        count_label.setStyle("bold")
        count_label.draw(win)
        
        y_position -= 40 

    print("Histogram displayed. Click on the window to close it.")

    
    win.getMouse()
    win.close()

    print("Histogram closed.")

    
    while True:
        loop_choice = input("\nDo you want to select a new data file? Y/N: ").upper()
        if loop_choice == 'Y':
            loop_program = 'Y'  
            print("\n" + "=" * 50)
            print("STARTING NEW ANALYSIS")
            print("=" * 50)
            break  
        elif loop_choice == 'N':
            print("Thank you. End of run.")
            exit()
        else:
            print("Invalid input. Please enter Y or N.")