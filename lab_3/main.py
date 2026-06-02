import tkinter as tk

def cancel():
    window.destroy()



window = tk.Tk()
window.title('My app')
window.geometry('300x300')


def choose_word():
    from random import sample
    words_f = open('lab_works/lab_3/words.txt')
    words = [i for i in words_f]
    words_f.close()
    return sample(words, 1)[0][:6]

word_to_guess = choose_word()
word_to_show = '-----'
turns = 10
used_lt = ''

used_letters = tk.Label(window, 
                      text = f'Буквы:', 
                      font=("verdana", 10))


def guess():
    global word_to_show
    global used_lt
    letter = letter_entry.get()
    letter = letter.upper()
    letter_entry.delete(-1)

    used_lt += f'{letter}'
    used_letters.configure(text = f'буквы: {used_lt}')

    if letter in  word_to_guess:
        word_buf = word_to_show
        word_to_show = ''
        for i in range(5):
            if word_to_guess[i] == letter:
                word_to_show+=letter
            else:
                word_to_show+=word_buf[i]
    word_label.configure(text=word_to_show)


word_label = tk.Label(window, 
                    text = '-----',
                    font = ('Consolas', 50), 
                    bg = 'red', 
                    fg = 'white')

word_label.place(x = 0, y = 0, relwidth = 1)

letter_label = tk.Label(window, 
                      text = 'Введите букву:', 
                      font=("verdana", 16),)
letter_label.place(relx = 0.07, rely = 0.35)

letter_entry = tk.Entry(window, width=5,
                        font=("Consolas", 16))

letter_entry.place(relx = 0.7, rely = 0.35)

label_text = tk.Label(window, 
                      text = 'text', 
                      font=("Arial", 50), 
                      bg='red', 
                      fg='green')
#label_text.pack()

user_entry= tk.Entry(window, width=10)
#user_entry.pack()

turns_label = tk.Label(window,
                      text = 'Осталось ходов: 10', 
                      font=("verdana", 14),)
turns_label.place(relx = 0.07, rely = 0.5)

bt_guess = tk.Button(window,
                     width = 15,
                     text = 'OK',
                     command = guess)
bt_guess.place(relx = 0.1, rely = 0.7)
bt_exit = tk.Button(window,
                    width = 15,
                    text = 'exit',
                    command = cancel)
bt_exit.place(relx = 0.55, rely = 0.7)


used_letters.place(relx = 0.5, rely = 0.85, anchor='center')

window.mainloop()