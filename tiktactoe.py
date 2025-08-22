import tkinter as tk
from tkinter import messagebox
class TicTacToe:
    def __init__(self,root):
        self.root=root
        self.root.geometry("300x300")
        self.root.title("Tic Tac Toe")
        self.current_player = "❌"
        self.buttons=[[None]*3 for _ in range(3)]
        for row in range(3):
            for col in range(3):
                btn =tk.Button(root,text=(""),font=("Arial",18),width=7,height=3, command=lambda r=row,c=col:self.btn_click(r,c))
                btn.grid(row=row,column=col)
                self.buttons[row][col]=btn 
    def btn_click(self,row,col):
        if self.buttons[row][col]['text']=="":
            self.buttons[row][col]['text']=self.current_player
            if self.current_player=="❌":
               self.current_player='⭕️'
            else: self.current_player="❌"
        self.buttons[row][col]['state']='disabled'
        self.check_win()
    def check_win(self):
        for row in self.buttons:
            if row[0]['text']!="" and row[0]['text']==row[1]['text']==row[2]['text']:
                messagebox.showinfo("Game Over", f"{row[0]['text']} wins!")
                self.root.destroy()
                return
        for col in range(3):
            if self.buttons[0][col]['text']!=""and self.buttons[0][col]['text']==self.buttons[1][col]['text']==self.buttons[2][col]['text']:
                messagebox.showinfo("Game Over", f"{self.buttons[0][col]['text']} wins!")
                self.root.destroy()
                return
        if self.buttons[0][0]['text']!="" and self.buttons[0][0]['text']==self.buttons[1][1]['text']==self.buttons[2][2]['text']:
            messagebox.showinfo("Game Over", f"{self.buttons[0][0]['text']} wins!")
            self.root.destroy()
            return
        if self.buttons[0][2]['text']!="" and self.buttons[0][2]['text']==self.buttons[1][1]['text']==self.buttons[2][0]['text']:
            messagebox.showinfo("Game Over", f"{self.buttons[0][2]['text']} wins!")
            self.root.destroy()
            return
        if all(self.buttons[r][c]['text']!="" for r in range(3) for c in range(3)):
            messagebox.showinfo("Game Over","This is DRAW")
            self.root.destroy()
            return
if __name__=="__main__":
    root=tk.Tk()
    game=TicTacToe(root)
    root.mainloop()
