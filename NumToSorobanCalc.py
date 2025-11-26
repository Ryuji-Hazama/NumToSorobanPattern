import MapleTree

# Logging objects

Logger = MapleTree.Logger("NumToSorobanCalc")
logger = Logger.logWriter
logLevel = Logger.LogLevel

# Constants

ON = "<|>"
OFF = " | "
END = " "

def displayOnConsole(numStrList: str, representInt: int) -> None:
    """
    Displays a row of the Soroban representation of a number on the console.
    """

    for num in numStrList:

        numInt = int(num) % 5

        if numInt >= representInt:

            print(ON, end=END)

        elif numInt == representInt - 1:

            print(OFF, end=END)
        else:

            print(ON, end=END)

def displayRowOfFives(numStrList: str, firstRow: bool = True) -> None:
    """
    Displays the two rows representing the number of fives in each digit.
    """

    for num in numStrList:

        if firstRow:

            if int(num) >= 5:

                print(OFF, end=END)

            else:

                print(ON, end=END)

        else:

            if int(num) >= 5:

                print(ON, end=END)

            else:

                print(OFF, end=END)

####################################
# Main methods

logger(logLevel.INFO, "NumToSorobanCalc module loaded.")

numStr = input("Enter a number to convert to Soroban representation:\n")
num = eval(numStr)
logger(logLevel.INFO, f"Input number: {num}")
numStrFixed = f"{num:0>8}"  # Pad with leading zeros to ensure 8 digits
logger(logLevel.DEBUG, f"Input number fixed to 8 digits: {numStrFixed}")

# First 2 rows (representing number of fives)

for i in range(2):

    displayRowOfFives(numStrFixed, firstRow=(i == 0))
    print()  # New line after each row

# Separator row

print("-" * 31)

# Last 5 rows (representing units)

for i in range(1, 6):

    displayOnConsole(numStrFixed, i)
    print()  # New line after each row