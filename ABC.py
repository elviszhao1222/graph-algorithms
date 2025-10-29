import math
import matplotlib.pyplot as plt

# Constants (example values)
rho_air = 1.225       # kg/m^3 (air density)
Cd_raindrop = 0.47  # Drag coefficient (sphere)
raindrop_radius = 0.002  # meters (example)
A_raindrop = math.pi * raindrop_radius**2  # Cross-sectional area
g = 9.81           # m/s^2
rho_rain = 1000    # kg/m^3

# Rainfall Rate (mm/hr) -  Adjust this to change rainfall intensity
rainfall_rate = 10  # Moderate rain

# Block dimensions - REPRESENTATIVE of a person
l = 0.3           # meters (torso width)
h = 1.0           # meters (torso height)
head_height = 0.25 #meters (head height)
head_width = 0.2  #meters (head width)


# Environment
V_wind = 2         # m/s (wind speed)

# Calculate raindrop mass
raindrop_volume = (4/3) * math.pi * raindrop_radius**3
m_raindrop = rho_rain * raindrop_volume

# Calculate terminal velocity
V_rain = math.sqrt((2 * m_raindrop * g) / (rho_air * Cd_raindrop * A_raindrop))

# Person speeds to test
V_person_range = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def calculate_rain_exposure(V_person, V_rain, V_wind, rainfall_rate, l, h, head_height, head_width):
    """
    Calculates the effective rain exposure for a person moving at a given speed.

    Args:
        V_person (float):  Person's speed (m/s).
        V_rain (float): Terminal velocity of rain (m/s).
        V_wind (float): Wind speed (m/s).
        rainfall_rate (float): Rainfall rate (mm/hr).
        l (float): Torso width (m).
        h (float): Torso height (m).
        head_height (float): Head height (m).
        head_width (float): Head width (m).

    Returns:
        float: Estimated rain exposure in grams per second.
    """

    # Relative velocity of rain with respect to the person (vector addition)
    V_relative_horizontal = V_person + V_wind  # Assuming wind is headwind. Adjust if needed.
    V_relative_vertical = V_rain

    # Angle of the rain relative to the person (using arctangent)
    angle = math.atan2(V_relative_horizontal, V_relative_vertical)  # Angle in radians

    # Effective areas exposed to rain. We project the torso and head
    # onto a plane perpendicular to the relative rain direction.
    effective_torso_area = l * h * math.sin(angle)
    effective_head_area = head_width * head_height * math.sin(angle) #Consider the head as a rectangle

    # Total effective area
    total_effective_area = effective_torso_area + effective_head_area

    # Convert rainfall rate from mm/hr to m/s
    rainfall_rate_ms = (rainfall_rate / 1000) / 3600

    # Volume of rain hitting the person per second
    rain_volume_per_second = total_effective_area * V_rain * math.cos(angle) + total_effective_area * V_relative_horizontal * math.sin(angle) #V_relative_horizontal component

    # Mass of rain hitting the person per second
    rain_mass_per_second = rain_volume_per_second * rho_rain

    return rain_mass_per_second

def calculate_total_rain_exposure(distance, V_person, V_rain, V_wind, rainfall_rate, l, h, head_height, head_width):
    """
    Calculates the total rain exposure (in grams) for a person traveling a certain distance.

    Args:
        distance (float): Distance traveled (meters).
        V_person (float): Person's speed (m/s).
        V_rain (float): Terminal velocity of rain (m/s).
        V_wind (float): Wind speed (m/s).
        rainfall_rate (float): Rainfall rate (mm/hr).
        l (float): Torso width (m).
        h (float): Torso height (m).
        head_height (float): Head height (m).
        head_width (float): Head width (m).

    Returns:
        float: Total rain exposure in grams.
    """
    rain_mass_per_second = calculate_rain_exposure(V_person, V_rain, V_wind, rainfall_rate, l, h, head_height, head_width)

    # Calculate the time taken to travel the distance
    time = distance / V_person if V_person > 0 else 0  # Avoid division by zero

    # Total rain exposure
    total_rain_exposure = rain_mass_per_second * time

    return total_rain_exposure

def plot_rain_exposure(distances, V_person_range, V_rain, V_wind, rainfall_rate, l, h, head_height, head_width):
    """
    Plots the total rain exposure for different person speeds using Matplotlib.

    Args:
        distances (list): A list of distances to calculate rain exposure for (in meters).
        V_person_range (list): A list of person speeds (m/s).
        V_rain (float): Terminal velocity of rain (m/s).
        V_wind (float): Wind speed (m/s).
        rainfall_rate (float): Rainfall rate (mm/hr).
        l (float): Torso width (m).
        h (float): Torso height (m).
        head_height (float): Head height (m).
        head_width (float): Head width (m).
    """

    #Create Plot
    plt.figure(figsize=(10, 6))  # Adjust figure size for better readability

    #Loop for the distance
    for distance in distances:

        # Calculate total rain exposure for each speed
        rain_exposures = [calculate_total_rain_exposure(distance, V_person, V_rain, V_wind, rainfall_rate, l, h, head_height, head_width) * 1000 for V_person in V_person_range]  # Convert to grams

        # Plot the data
        plt.plot(V_person_range, rain_exposures, marker='o', linestyle='-', label = f'Distance: {distance} meters')

    # Add labels and title
    plt.xlabel("Person Speed (m/s)")
    plt.ylabel("Total Rain Exposure (g)")
    plt.title("Rain Exposure vs. Person Speed")
    plt.grid(True)
    plt.legend()
    # Show the plot
    plt.show()

# Main Execution
distances = [50, 100, 150]  #Distances to plot
print(f"Distances: {distances} meters\n")

#Call the plot
plot_rain_exposure(distances, V_person_range, V_rain, V_wind, rainfall_rate, l, h, head_height, head_width)
