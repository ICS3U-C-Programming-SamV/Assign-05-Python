#!/usr/bin/env python3
# Created by: Sam Vergara
# Created on: December 30th 2026
# This program calculates the volume of a rectangular prism using functions.


def calc_volume(length: float, width: float, height: float) -> float:
    # Process: Calculate and return the volume
    volume = length * width * height
    return volume


def main():
    # Input: Ask the user for dimensions as strings
    length_str = input("Enter the length of the rectangular prism (cm): ")
    width_str = input("Enter the width of the rectangular prism (cm): ")
    height_str = input("Enter the height of the rectangular prism (cm): ")

    try:
        # Convert inputs to floats
        length = float(length_str)
        width = float(width_str)
        height = float(height_str)

        # Check for zero or negative dimensions
        if length <= 0 or width <= 0 or height <= 0:
            print("\nError: Dimensions must be positive numbers greater than 0.")
        else:
            # Call the calculation function
            prism_volume = calc_volume(length, width, height)

            # Output: Display the result
            print(f"\nThe volume of the rectangular prism is: {prism_volume:,.2f} cm³")

    except ValueError:
        # Handle non-numeric inputs
        print("\nError: Invalid input. Please enter valid numbers.")


if __name__ == "__main__":
    main()
