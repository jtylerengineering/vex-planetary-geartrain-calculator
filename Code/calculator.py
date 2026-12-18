#teeth number vars for getting ring teeth
planet_number = None
planet_teeth = None
sun_teeth = None
ring_teeth = None

#gear size input vars
sun_diameter = None
planet_diameter = None

#Vex gear pitch diameters (mm); goes up to 60 teeth for now;
twelve = 14.732
twenty_four = 25.4
thirt_six = 31.72
sixty = 61.22

#input error string
input_error = "Sorry. I don't Understand. Please input a valid value"
#input string
input_string = "User: "

def Get_Ring_Teeth(s, p):
    #gets you the ring gear teeth number; based on S + 2P;
    r = s + (2 * p)
    return r

def Get_gear_Size(t):
    if t == 12:
        d = twelve
    elif t == 24:
        d = twenty_four
    elif t == 36:
        d = thirt_six
    elif t == 60:
        d = sixty
    #else:
        #d = input_error

    return d

def Get_Ring_Size(s, p):
    d = s + (2 * p)
    return d

def Ring_Gear_Math():
    #getting required ring_teeth
    print("How many teeth for your planetary gears? (12, 24, 36, 60)")
    planet_teeth = input(input_string)
    print("")
    print("How many teeth for your sun gear? (12, 24, 36, 60)")
    sun_teeth = input(input_string)
    print("")
    ring_teeth = Get_Ring_Teeth(sun_teeth, planet_teeth)

    #getting ring pitch diameter
    sun_diameter = Get_gear_Size(sun_teeth)
    planet_diameter = Get_gear_Size(planet_teeth)
    ring_diameter = Get_Ring_Size(sun_diameter, planet_diameter)
    print(f"your ring gear needs to have {ring_teeth} number of teeth and a pitch diameter of {ring_diameter} mm")


def Main():
    print("Alrighty then! How can I help you?")
    print("Do you want to:")
    print("   - get ring gear values? (ring)")
    print("   - get carrier values? (carrier)")
    mode = input("")
    if mode.lower() == "ring":
        Ring_Gear_Math()
    else:
        print(input_error)

while True:
    print("Welcome to my calculator")
    script_start = input("Would you like to proceed? (y/n)")
    if script_start.lower() == "y":
        Main()
   # elif script_start.lower() == "n":
    #    exit()
    else:
        print(input_error)