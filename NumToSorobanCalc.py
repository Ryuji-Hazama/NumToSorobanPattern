import MapleTree

# Prepare

try:

    # Logging objects

    Logger = MapleTree.Logger("NumToSorobanCalc")
    logger = Logger.logWriter
    logLevel = Logger.LogLevel

    # Color objects

    consoleColor = MapleTree.ConsoleColors()
    bYellow = consoleColor.bYellow
    Yellow = consoleColor.Yellow
    Red = consoleColor.Red
    Magenta = consoleColor.bMagenta
    cReset = consoleColor.Reset

    # Constants

    ON_POSI = f"{bYellow}<{Yellow}|{bYellow}>{cReset}"
    ON_NEG = f"{Red}<{Yellow}|{Red}>{cReset}"
    OFF = f" {Yellow}|{cReset} "
    END = " "

except Exception as e:

    print(f"Error during preparation: {e}")
    exit(1)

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

try:

    logger(logLevel.INFO, "NumToSorobanCalc module loaded.")

    try:

        numStr = input("Enter a number to convert to Soroban representation:\n")
        num = eval(numStr)

        if not isinstance(num, (int, float)):

            raise ValueError("Input must be a numeric value.")

        elif num < 0:

            logger(logLevel.WARN, "Resulting number is negative; taking absolute value.")
            num = abs(num)
            ON = ON_NEG

        else:

            ON = ON_POSI

        numStrFixed = f"{int(num):0>8}"  # Pad with leading zeros to ensure 8 digits

    except Exception as e:

        Logger.ShowError(e, f"Invalid input provided: {numStr}", True)
        exit(1)

    logger(logLevel.INFO, f"Input number: {num}")
    logger(logLevel.DEBUG, f"Input number fixed to 8 digits: {numStrFixed}")

    # Create separator line

    try:

        logger(logLevel.INFO, "Creating separator line for Soroban representation.")

        numDigits = len(numStrFixed)

        if numDigits > 8:

            logger(logLevel.WARN, f"Input number has more than 8 digits ({numDigits} digits).")

        separatorBuilder = f"{Yellow} ="

        for i in range(numDigits):

            separatorBuilder += "==="

            if (numDigits - i) % 4 == 1 and i != numDigits - 1:

                separatorBuilder += f"{Magenta}+{Yellow}"

            else:

                separatorBuilder += "="

        SEPARATOR = separatorBuilder + cReset

    except Exception as e:

        Logger.ShowError(e, "Could not create separator line.")
        SEPARATOR = "" + cReset

    # Output Soroban representation

    try:

        logger(logLevel.INFO, "Displaying Soroban representation on console.")

        # Outline of Soroban representation

        print(f"\n{SEPARATOR.replace('+', '=')}")

        # First 2 rows (representing number of fives)

        logger(logLevel.DEBUG, "Displaying rows for fives.")

        for i in range(2):

            print(f"{Yellow}|{cReset}", end=END)
            displayRowOfFives(numStrFixed, firstRow=(i == 0))
            print(f"{Yellow}|{cReset}")  # New line after each row

        # Separator row

        print(SEPARATOR.replace('=', '-'))

        # Last 5 rows (representing units)

        logger(logLevel.DEBUG, "Displaying rows for units.")

        for i in range(1, 6):

            print(f"{Yellow}|{cReset}", end=END)
            displayOnConsole(numStrFixed, i)
            print(f"{Yellow}|{cReset}")  # New line after each row

        # Final outline of Soroban representation

        print(SEPARATOR.replace('+', '='))

    except Exception as e:

        Logger.ShowError(e, "Error occurred while displaying Soroban representation.", True)
        exit(1)

except Exception as e:

    Logger.ShowError(e, "An unexpected error occurred in the NumToSorobanCalc module.", True)
    exit(1)