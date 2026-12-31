import tkinter as tk
from tkinter import messagebox

def game():
    def check_winner():
        nonlocal winner
        for combo in [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]:
            
            if buttons[combo[0]]["text"]==buttons[combo[1]]["text"]==buttons[combo[2]]["text"]!="":
                winner=True
                buttons[combo[0]].config(bg="green")
                buttons[combo[1]].config(bg="green")
                buttons[combo[2]].config(bg="green")
                play_again =messagebox.askyesno("Tic-Tac-Toe Game Over",f"Player {current_player} wins!🥳🎉🎊\n\nWant To play another Round ?")

                if play_again:
                    reset_game()

                else:
                    root.quit()
    

    def button_click(index):
        if buttons[index]["text"]=="" and not winner:
            buttons[index]["text"]= current_player 
            check_winner()
            if not winner:
                check_draw()
            if not winner:
                toggle_player()


    def toggle_player():
        nonlocal current_player

        current_player = "X" if current_player =="O" else "O"
        lable.config(text=f"Player {current_player}'s turn")


    def reset_game():    
        nonlocal current_player,winner
        current_player="X"
        winner=False

        for button in buttons:
            button.config(text="", bg="lightblue")

        lable.config(text="Player X's turn")

    def check_draw():
        if all(button["text"]!="" for button in buttons )and not winner:
             play_again =messagebox.askyesno("Tic-Tac-Toe Game Over",f"It's a Draw. \n\nWant To play another Round ?")
            
             if play_again:
                reset_game()
            
             else:
                root.quit()

        

    root = tk.Tk()         
    root.title("Tic-Tac-Toe created by Divyanshu 😎")  

    buttons= [tk.Button(root,text="",bg="lightblue",font=("normal",25),width=6,height=2,command=lambda i=i: button_click(i)) for i in range(9)]

    for i,button in enumerate(buttons):
        button.grid(row=i //3,column=i % 3)

    current_player="X"
    winner=False
    lable=tk.Label(root,text=f"Player {current_player}'s turn",font=("display serif",16))   
    lable.grid(row=3,column=0 ,columnspan=3)

    root.mainloop()             

game()    