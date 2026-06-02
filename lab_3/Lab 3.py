import tkinter as tk
import winsound
import threading

def cancel():
    stop_music()
    window.destroy()


music_file = r'Hudson Mohawke - Cbat.wav'      

winsound.PlaySound(music_file, winsound.SND_ASYNC | winsound.SND_LOOP)

def stop_music():
    winsound.PlaySound(None, winsound.SND_PURGE)
                       
window = tk.Tk()
window.title("Epic roblox adventure generator")
window.geometry("1280x720")        

bg_image = tk.PhotoImage(file="maxresdefault.gif")

background_label = tk.Label(window, image=bg_image)
background_label.place(x=0, y=0, relwidth=1, relheight=1)

range_entry = tk.Entry(window, width=5,
                        font=("Consolas", 16))
range_entry.place(relx=0.1, rely=0.6)

key_label = tk.Label(window,
                       text = 'key:',
                       font = ('Arial', 16),
                       bg = 'black',
                       fg = 'white')
key_label.place(relx=0.1, rely=0.4)

def index_generation():
    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    index_list = [[alphabet[i], i+1]for i in range(26)]
    return index_list

def generation():
    from random import sample
    rng = range_entry.get()
    range = [int(i) for i in rng.split('-')]
    while True:
        key_pt_1 = sample(index_generation(), 5)
        key_pt_2 = sample(index_generation(), 4)
        key_pt_3 = sample(index_generation(), 4)
        if range[0] <= sum(i[1] for i in key_pt_1)// 5<= range[1]:
            if range[0] <= sum(i[1] for i in key_pt_2)// 4<= range[1]:
                if range[0] <= sum(i[1] for i in key_pt_3)// 4<= range[1]:
                    part1 = ''.join(item[0] for item in key_pt_1)
                    part2 = ''.join(item[0] for item in key_pt_2)
                    part3 = ''.join(item[0] for item in key_pt_3)
                    key = f"{part1}-{part2}-{part3}"
                
                    break 
    key_label.configure(text = f'key:{key}')
    

range_label = tk.Label(window,
                       text = 'Введите числовой промежуток (в формате ХХ-ХХ, где ХХ<27)',
                       font = ('Arial', 16),
                       bg = 'black',
                       fg = 'white')
range_label.place(relx=0.1, rely=0.45)

generation_bt = tk.Button(window,
                          text = 'start generation',
                          font = ('Arial', 16),
                          command = generation)
generation_bt.place(relx=0.1, rely=0.7)

exit_bt = tk.Button(window,
                          text = 'exit',
                          font = ('Arial', 16),
                          command = cancel)
exit_bt.place(relx=0.1, rely=0.8)


window.mainloop()


