#!/usr/bin/env python3

import sys
import math

# Constants
DENSITY_STEEL_KG_M3 = 7850
INCH_TO_METER = 0.0254
POUND_TO_NEWTON = 4.44822
A4_FREQ = 440.0

# Note to semitone mapping from C0
NOTE_MAP = {
    'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5,
    'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11
}

def pitch_to_semitones(pitch):
    """Converts a pitch in standard notation (e.g., A4) to semitones from A4."""
    note_name = pitch[:-1].upper()
    octave = int(pitch[-1])
    
    # Semitones from C0
    semitones_from_c0 = NOTE_MAP[note_name] + octave * 12
    
    # Semitones from A4 (A4 is 57 semitones from C0)
    return semitones_from_c0 - 57

def calculate_frequency(semitones_from_a4):
    """Calculates frequency from semitones relative to A4."""
    return A4_FREQ * (2**(semitones_from_a4 / 12.0))

def calculate_diameter_m(length_m, tension_n, frequency_hz):
    """Calculates the string diameter in meters."""
    linear_density = tension_n / ((2 * length_m * frequency_hz)**2)
    diameter_m = math.sqrt((4 * linear_density) / (math.pi * DENSITY_STEEL_KG_M3))
    return diameter_m

def main():
    if len(sys.argv) < 4:
        print("Usage: strga.py <length_in> <tension_lbs> <pitch1> [pitch2] ...")
        print("Example: strga.py 25.5 18.5 E2 A2 D3 G3 B3 E4")
        sys.exit(1)

    try:
        length_in = float(sys.argv[1])
        tension_lbs = float(sys.argv[2])
        pitches = sys.argv[3:]
    except ValueError:
        print("Error: Invalid length or tension value.")
        sys.exit(1)

    # Convert inputs to SI units
    length_m = length_in * INCH_TO_METER
    tension_n = tension_lbs * POUND_TO_NEWTON

    print(f"{'Pitch':<10} {'Frequency (Hz)':<20} {'Diameter (in)':<20} {'Diameter (mm)':<20}")
    print("-" * 70)

    for pitch in pitches:
        try:
            semitones = pitch_to_semitones(pitch)
            frequency = calculate_frequency(semitones)
            diameter_m = calculate_diameter_m(length_m, tension_n, frequency)
            
            # Convert diameter for output
            diameter_in = diameter_m / INCH_TO_METER
            diameter_mm = diameter_m * 1000

            print(f"{pitch:<10} {frequency:<20.2f} {diameter_in:<20.4f} {diameter_mm:<20.4f}")

        except (KeyError, IndexError):
            print(f"Error: Invalid pitch format '{pitch}'. Use format like 'A4', 'C#3', etc.")
        except Exception as e:
            print(f"An error occurred processing pitch {pitch}: {e}")

if __name__ == "__main__":
    main()
