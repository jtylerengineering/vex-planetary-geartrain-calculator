import math
import webbrowser

#teeth number vars for getting ring teeth
planet_number = None
planet_teeth = None
sun_teeth = None
ring_teeth = None
ratio_type = None



#Vex gear pitch diameters (mm); Here for reference
twelve = 14.732
twenty_four = 25.4
thirt_six = 31.72
sixty = 61.22

#input error string
input_error = "Sorry. I don't Understand. Please input a valid value"

#input string
input_string = "User: "

#gear tooth range
gears = [12, 24, 36, 60]

def Get_Ring_Teeth(s, p):
    #gets you the ring gear teeth number; based on S + 2P;
    r = s + (2 * p)
    return r

def Get_gear_Size(t):
    if t == 12:
        a = 14.732
        return a
    elif t == 24:
        a = 25.4
        return a
    elif t == 36:
        a = 31.72
        return a
    elif t == 60:
        a = 61.22
        return a
    else:
        print(input_error)  
    
#various gear ratio functions0
def carrier_ratio(f, s, r): 
    if f.lower() == "ring":
        ratio = 1 / (1 + (r / s))
        return round(ratio, 3)
    elif f.lower == "sun":
        ratio = 1 / (1 + (s / r))
        return round(ratio, 3)
    else:
        print("Sorry, but you can't have a driven part be fixed. If you do, then you have a problem")
    

def sun_ratio(f, s, r): #'f' for fixed, 'r' for ring, 's' for sun
    if f.lower() == "ring":
        ratio = 1 + (r / s)
        return round(ratio, 3)
    elif f.lower() == "carrier":
        ratio = -(r / s)
        return round(ratio, 3)
    else:
        print("Sorry, but you can't have a driven part be fixed. If you do, then you have a problem")

def Ring_Ratio(f, s, r):
    if f.lower() == "sun":
        ratio = 1 + (s / r)
        return round(ratio, 3)
    elif f.lower() == "carrier":
        ratio = -(s / r)
        return round(ratio, 3)

def Ring_Gear_Math():
    #getting required ring_teeth
    print("How many teeth for your planetary gears? (12, 24, 36, 60)")
    planet_teeth = int(input(input_string))
    print(" ")
   
    print("How many teeth for your sun gear? (12, 24, 36, 60)")
    sun_teeth = int(input(input_string))
    
    print(" ")
    ring_teeth = Get_Ring_Teeth(sun_teeth, planet_teeth)

    #getting ring pitch diameter
    sun_diameter = Get_gear_Size(sun_teeth)
    planet_diameter = Get_gear_Size(planet_teeth)
    ring_diameter = Get_Ring_Teeth(int(sun_diameter), int(planet_diameter)) #the formula is the same, so I don't need a separate function



    print(f"your ring gear needs to have {ring_teeth} teeth and a pitch diameter of {ring_diameter} mm")

    print("-----------------------------------------------------------------------------------------------------")
    print("")
    print("")

def Ratio_Math():
    gear_ratio = 0.0
    print("Alrighty then!")
    #gathering needed teeth count
    print("what's your ring teeth?")
    print("")
    ring_teeth = input(input_string)
    print("")
    print("what's your sun teeth?")
    sun_teeth = input(input_string)
    print("")
    #deciding which formula type to use
    print("what's you input component?-")
    print("   - Carrier (carrier)")
    print("   - Sun Gear (sun)")
    print("   - Ring Gear (ring)")
    driven = input(input_string)
    print("")
    print("what is your fixed componet?")
    print("   - Ring Gear (ring)")
    print("   - Sun Gear (sun)")
    print("   - Carrier (carrier)")
    print("")
    fixed = input(input_string)
    #calculate gear ratios based on inputs
    if driven.lower() == "carrier":
        gear_ratio = carrier_ratio(fixed, int(sun_teeth), int(ring_teeth))
    elif driven.lower() == "sun":
        gear_ratio = sun_ratio(fixed, int(sun_teeth), int(ring_teeth))
    elif driven.lower() == "ring":
        gear_ratio = Ring_Ratio(fixed, int(sun_teeth), int(ring_teeth))
    else:
        print(input_error)
        return None
    
    print(f"Your current drivetrain has a ratio of {gear_ratio}")
    print("--------------------------------------------------------------------------------------------------------")
    print("")
    return gear_ratio

def Get_Carrier_Radius(s, p):
    r = (s/2) + (p/2)
    return r

def Carrier_Math():
    #needed local vars
    sun_diameter = None
    planet_diameter = None
    #begin function
    print("Alrighty then!")
    #print("How many planets will you have? (2-4)")
    #planet_number = input(input_string)
    #print("")
    print("what is your planet gears' tooth count?(12, 24, 36, 60)")
    planet_teeth = input(input_string)
    print("")
    print("what is your sun gear's tooth count?(12, 24, 36, 60)")
    sun_teeth = input(input_string)
    print("")
    #get the diameters for the gears
    planet_diameter = Get_gear_Size(planet_teeth)
    sun_diameter = Get_gear_Size(sun_teeth)
    #get the radius for each spoke of the carrier; currently assuming 2 planets to simplify the math
    radius = Get_Carrier_Radius(int(sun_diameter), int(planet_diameter))
    #display result
    print(f"the radius from the center to the shaft of you planet gears is {radius}")

def Access_Repo():
    webbrowser.open("https://github.com/jtylerengineering/vex-planetary-geartrain-calculator", new=2, autoraise=True)

def Main():
    print("Alrighty then! How can I help you?")
    print("Do you want to:")
    print("   - get ring gear values? (ring)")
    print("   - get carrier values? (carrier)")
    print("   - get gear ratio? (ratio)")
    print("   - visit the repo (repo)")
    print("")
    mode = input(input_string)

    if mode.lower() == "ring":
        Ring_Gear_Math()
    elif mode.lower() == "ratio":
        Ratio_Math()
    elif mode.lower == "carrier":
        Carrier_Math()
    elif mode.lower() == "repo":
        Access_Repo()
    else:
        print(input_error)
    


while True:
    print("Welcome to my calculator")
    print("Would you like to proceed? (y/n)")
    script_start = input(input_string)
    if script_start.lower() == "y":
        Main()
   # elif script_start.lower() == "n":
    #    exit()
    else:
        print(input_error)