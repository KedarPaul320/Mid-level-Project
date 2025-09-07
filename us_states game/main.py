import turtle
import pandas as pd 

data = pd.read_csv("50_states.csv")
pen = turtle.Turtle()
screen = turtle.Screen()
screen.title("US-States game")
image = "blank_states_img.png"
screen.bgpic(image)
screen.setup(750, 510)

all_states = data['state'].to_list()
correct_guess = []
i=1 
while i != 50 :
    answer_state = screen.textinput(title= f"{len(correct_guess)}/50 Correct Guesses" , prompt="What's another state's name ?").title()
    if answer_state == "Exit":
        missing_states = []
        for state in all_states:
            if state not in correct_guess:
                missing_states.append(state)
        print(missing_states)
        break
    if data["state"].isin([answer_state]).any():
    # if answer_state in all_states:
        x = data[data.state == answer_state].iloc[0]['x']
        y = data[data.state == answer_state].iloc[0]['y']
        correct_guess.append(answer_state)

        # state_data = data[data.state == answer_state]
        # pen.goto(state_data.x.item(), state_data.y.item())

        pen.penup()
        pen.goto(x,y)
        pen.hideturtle()

        # Write the text
        pen.write(answer_state, align="center", font=("Arial", 8, "normal"))
    else:
        pass

    i+=1



# def get_mouse_click_coor(x,y):
#     print(x,y)
# turtle.onscreenclick(get_mouse_click_coor)
# turtle.mainloop()




