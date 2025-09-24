from turtle import Screen, Turtle
import pandas as pd

# --------------------- Setup the screen and turtle ---------------------
screen = Screen()  # Create the main screen for the game
turtle_img = Turtle()  # Turtle used to display the map image
writer = Turtle()  # Turtle used to write state names on the map
writer.hideturtle()  # Hide the turtle cursor for writing
writer.penup()  # Lift the pen so it doesn't draw lines when moving

# Screen setup
screen.title("U.S. States Quiz.")  # Set the title of the window
image = "blank_states_img.gif"  # File name of the blank U.S. map image
screen.addshape(image)  # Add the image as a shape to the turtle screen
turtle_img.shape(image)  # Set the turtle shape to the image so it displays

# --------------------- Load state data ---------------------
data = pd.read_csv("50_states.csv")  # Read CSV containing state names and coordinates
states_not_guessed = data["state"].tolist()  # Convert states column to a Python list

# --------------------- Game variables ---------------------
number_of_states_guessed = 0  # Counter for the number of correct guesses
game_is_on = True  # Boolean to control the game loop

# --------------------- Main game loop ---------------------
while game_is_on:
    # Prompt user to enter a state name
    answer_state = screen.textinput(title=f"{number_of_states_guessed}/50 states.",
                                    prompt="What's another state's name?").title()  # Capitalize first letters

    # Exit game if user types "Exit"
    if answer_state == "Exit":
        break

    # Check if the entered state is in the CSV data
    if answer_state in data.state.values:
        # Get the row corresponding to the guessed state
        state_data = data[data["state"] == answer_state]

        # Extract x and y coordinates
        x_cor = int(state_data.x.iloc[0])
        y_cor = int(state_data.y.iloc[0])

        # Move writer turtle to the coordinates and write the state name
        writer.goto(x_cor, y_cor)
        writer.write(arg=answer_state, align="center", font=("Arial", 12, "normal"))

        # Increment the number of correct guesses
        number_of_states_guessed += 1

        # Remove the guessed state from the list of states not guessed
        states_not_guessed.remove(answer_state)

# --------------------- Save states not guessed ---------------------
states_not_guessed_series = pd.DataFrame(states_not_guessed)  # Convert list to DataFrame
states_not_guessed_series.to_csv("states_to_learn.csv")  # Save to CSV for learning
print(f"Your score is {number_of_states_guessed}/50. \nStates to learn: \n{states_not_guessed_series}")

