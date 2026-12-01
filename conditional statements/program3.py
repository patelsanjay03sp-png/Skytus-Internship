#Simulate a traffic light: Red = Stop, Yellow = Wait, Green = Go.
light = input("Enter the traffic light color (Red, Yellow, Green): ")
if light == "Red":
    print("Stop")
elif light == "Yellow":
    print("Wait")
elif light == "Green":
    print("Go")
else:
    print("Invalid color")