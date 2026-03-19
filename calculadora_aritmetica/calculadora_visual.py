import tkinter

# criando a janela e configurando suas propriedades
page = tkinter.Tk()
page.title('Calculadora')
page.geometry('236x320')
page.resizable(False, False)
page.config(bg = '#000')

# cria o frame para o display onde aparecerão as operações
frame_display = tkinter.Frame(page, width = 236, height = 50, bg = '#1E1E1E')
frame_display.grid(row = 0, column = 0)

# cria o frame para a grade de dígitos
frame_digits = tkinter.Frame(page, width = 236, height = 270, bg = '#000')
frame_digits.grid(row = 1, column = 0)

# função para adicionar os valores e realizar os cálculos
values = ''

def addValue(event):
    global values
    values += str(event)

    # faz o valor aparecer no display
    string_value.set(values)

def calc():
    global values
    try:
        result = eval(values)
        values = str(result)
        string_value.set(values)
    # except ZeroDivisionError:
    #     division_position = values.find(' / ')
    #     if division_position > 0:

    #     if  == '0':
            
    #     values = ''
    except:
        values = ''
        string_value.set('Erro.')

def clear():
    global values
    values = ''
    string_value.set('')

def altern_mol():
    global values
    try: 
        num = float(values)
        altern = -int(num) if num.is_integer() else -num
        values = str(altern)
        string_value.set(values)
    except:
        values = ''
        string_value.set('Erro.')

# criando o display
string_value = tkinter.StringVar()
color_white = '#FFFFFF'
display = tkinter.Label(frame_display, textvariable = string_value, font = ('Monocraft 16'), bg = '#1E1E1E', fg = color_white, width = 16, height = 2, anchor = 'e', justify = 'right', padx = 7, relief = 'flat')
display.place(x = 0, y = 0)

# criando os botões
main_button_color = '#044FC2'
action_button_color = '#121212'
digit_button_color = '#060606'

# linha 1
clear = tkinter.Button(frame_digits, text = 'C', command = clear, width = 11, height = 2, bg = main_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
clear.place(x = 0, y = 10)

mol = tkinter.Button(frame_digits, text = '+/-', command = altern_mol, width = 5, height = 2, bg = action_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
mol.place(x = 118, y = 10)

division = tkinter.Button(frame_digits, text = '/', command = lambda: addValue(' / '), width = 5, height = 2, bg = action_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
division.place(x = 177, y = 10)

# linha 2
seven = tkinter.Button(frame_digits, text = '7', command = lambda: addValue('7'), width = 5, height = 2, bg = digit_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
seven.place(x = 0, y = 62)

eight = tkinter.Button(frame_digits, text = '8', command = lambda: addValue('8'), width = 5, height = 2, bg = digit_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
eight.place(x = 59, y = 62)

nine = tkinter.Button(frame_digits, text = '9', command = lambda: addValue('9'), width = 5, height = 2, bg = digit_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
nine.place(x = 118, y = 62)

multiplication = tkinter.Button(frame_digits, text = 'x', command = lambda: addValue(' * '), width = 5, height = 2, bg = action_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
multiplication.place(x = 177, y = 62)

# linha 3
four = tkinter.Button(frame_digits, text = '4', command = lambda: addValue('4'), width = 5, height = 2, bg = digit_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
four.place(x = 0, y = 114)

five = tkinter.Button(frame_digits, text = '5', command = lambda: addValue('5'), width = 5, height = 2, bg = digit_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
five.place(x = 59, y = 114)

six = tkinter.Button(frame_digits, text = '6', command = lambda: addValue('6'), width = 5, height = 2, bg = digit_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
six.place(x = 118, y = 114)

subtraction = tkinter.Button(frame_digits, text = '-', command = lambda: addValue(' - '), width = 5, height = 2, bg = action_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
subtraction.place(x = 177, y = 114)

# linha 4
one = tkinter.Button(frame_digits, text = '1', command = lambda: addValue('1'), width = 5, height = 2, bg = digit_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
one.place(x = 0, y = 166)

two = tkinter.Button(frame_digits, text = '2', command = lambda: addValue('2'), width = 5, height = 2, bg = digit_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
two.place(x = 59, y = 166)

three = tkinter.Button(frame_digits, text = '3', command = lambda: addValue('3'), width = 5, height = 2, bg = digit_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
three.place(x = 118, y = 166)

addition = tkinter.Button(frame_digits, text = '+', command = lambda: addValue(' + '), width = 5, height = 2, bg = action_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
addition.place(x = 177, y = 166)

# linha 5
zero = tkinter.Button(frame_digits, text = '0', command = lambda: addValue('0'), width = 11, height = 2, bg = digit_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
zero.place(x = 0, y = 218)

float_point = tkinter.Button(frame_digits, text = '.', command = lambda: addValue('.'), width = 5, height = 2, bg = digit_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
float_point.place(x = 118, y = 218)

equal = tkinter.Button(frame_digits, text = '=', command = calc, width = 5, height = 2, bg = main_button_color, fg = color_white, font = ('Ivy 13 bold'), relief = 'raised', overrelief = 'ridge')
equal.place(x = 177, y = 218)

# inicia a página
page.mainloop()
