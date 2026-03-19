import tkinter
from datetime import datetime, date
from dateutil.relativedelta import relativedelta
# necessário pip install tkcalendar
from tkcalendar import Calendar, DateEntry

# configurações da janela
page = tkinter.Tk()
page.title('')
page.geometry('310x400')

# cores
main_color = "#FDB435"
bg_color = '#333333'
bg_color2 = '#3B3B3B'
white_color = '#FFF'

# criando frames
frame_top = tkinter.Frame(page, width = 310, height = 140, pady = 0, padx = 0, relief = 'flat', bg = bg_color)
frame_top.grid(row = 0, column = 0)

frame_bottom = tkinter.Frame(page, width = 310, height = 300, pady = 0, padx = 0, relief = 'flat', bg = bg_color2)
frame_bottom.grid(row = 1, column = 0)

# criando título
label_title_calc = tkinter.Label(frame_top, text = 'CALCULADORA', width = 25, height = 1, anchor = 'center', padx = 3, relief = 'flat', bg = bg_color, font = 'Ivy 15 bold', fg = white_color)
label_title_calc.place(x = 0, y = 30)

label_title_age = tkinter.Label(frame_top, text = 'DE IDADE', width = 11, height = 1, anchor = 'center', relief = 'flat', bg = bg_color, font = 'Arial 35 bold', fg = main_color)
label_title_age.place(x = 0, y = 70)

# criando input
label_date_birth = tkinter.Label(frame_bottom, text = 'Data de nascimento: ', height = 1, padx = 0, pady = 0, relief = 'flat', anchor = 'nw', font = 'Ivy 11 bold', bg = bg_color2, fg = white_color)
label_date_birth.place(x = 30, y = 30)

today = date.today()
input_calendar = DateEntry(frame_bottom, maxdate = today, width = 13, bg = 'darkblue', justify = 'center', fg = white_color, borderwidth = 2, date_patter = 'dd/mm/y')
input_calendar.place(x = 180, y = 30)

# executando o cálculo
def calc_age():
    str_date_birth = input_calendar.get()
    date_birth = datetime.strptime(str_date_birth, '%d/%m/%Y').date()

    years = relativedelta(today, date_birth).years
    months = relativedelta(today, date_birth).months
    days = relativedelta(today, date_birth).days

    # verificação para adicionar um 0 à esquerda
    if years < 10:
        years = '0' + str(years)
    if months < 10:
        months = '0' + str(months)
    if days < 10:
        days = '0' + str(days)

    # mostrando o resultado
    global years_result, label_years, label_months, label_days, months_result, days_result
    years_result.config(fg = white_color, text = str(years))
    months_result.config(fg = white_color, text = str(months))
    days_result.config(fg = white_color, text = str(days))
    label_days.config(fg = white_color)
    label_months.config(fg = white_color)
    label_years.config(fg = white_color)

# botão para calcular
button_calc = tkinter.Button(frame_bottom, command = calc_age, text = 'Calcular idade', width = 20, height = 1, relief = 'raised', overrelief = 'ridge', font = 'Ivy 10 bold', bg = main_color, fg = white_color)
button_calc.place(x = 70, y = 85)

# mostrando o resultado
# anos
years_result = tkinter.Label(frame_bottom, text = '18', height = 1, padx = 0, pady = 0, relief = 'flat', anchor = 'center', font = 'Ivy 25 bold', bg = bg_color2, fg = bg_color2)
years_result.place(x = 60, y = 135)

label_years = tkinter.Label(frame_bottom, text = 'Anos', height = 1, padx = 0, pady = 0, relief = 'flat', anchor = 'center', font = 'Ivy 11 bold', bg = bg_color2, fg = bg_color2)
label_years.place(x = 62, y = 175)

# meses
months_result = tkinter.Label(frame_bottom, text = '18', height = 1, padx = 0, pady = 0, relief = 'flat', anchor = 'center', font = 'Ivy 25 bold', bg = bg_color2, fg = bg_color2)
months_result.place(x = 140, y = 135)

label_months = tkinter.Label(frame_bottom, text = 'Meses', height = 1, padx = 0, pady = 0, relief = 'flat', anchor = 'center', font = 'Ivy 11 bold', bg = bg_color2, fg = bg_color2)
label_months.place(x = 137, y = 175)

# dias
days_result = tkinter.Label(frame_bottom, text = '18', height = 1, padx = 0, pady = 0, relief = 'flat', anchor = 'center', font = 'Ivy 25 bold', bg = bg_color2, fg = bg_color2)
days_result.place(x = 220, y = 135)

label_days = tkinter.Label(frame_bottom, text = 'Dias', height = 1, padx = 0, pady = 0, relief = 'flat', anchor = 'center', font = 'Ivy 11 bold', bg = bg_color2, fg = bg_color2)
label_days.place(x = 225, y = 175)

# executa o aplicativo
page.mainloop()