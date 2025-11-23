'''# писать в команд.строку

q = float(input())  #1.3
w = float(input())
qw = q + w
print(qw)

умножение
q = input() + " "
print(q * 1000000000)


задача
q = 83.59
w = float(input("введите значение в рублях:"))
qw = w/q
print("по текущему  курсу:",q, "конвертация составит: ", qw)

e = 98.88
r = float(input("введите значение в рублях:"))
er = r/e
print("по текущему  курсу:",e, "конвертация составит(в евро): ", er)

задача:
q = 750
w = 10
qw = q/100
wq = w * qw
er = q-wq
print(er,"руб")

if
q = input("How are yoy?:")
if q == "sleepy":
    print("sleep in")
else:
    print("start your day!")

задача
q = float(input())
if q >= 18:
    print("ты уже не сосунок ")
else:
    print("ты ещё мал ")

рандом
import random
i = random.randint(0, 10)

векторина
import  random
q = random.randint(0,10)
w = random.randint(0,10)
print(q,"*",w,"=")
e = int(input())
qw = q*w
if e == qw:
    print("верно")
else:
    print("неверно")
mport random
светофор
q = input()
w = input()
e = input()
if q == "3" and w == "2" and e == "1" or q == "кр" and w == "жёл" and e == "зел" :
    print("go")
else:
    print("stop")
города
q = input()
w = input()
if (q == 'берлин' and w == 'париж') or (w == 'париж' and q == 'берлин'):
    print('не подходит')
elif q == w:
    print('не подхотит')
else:
    print("подходит")

 print("1 = каень, 2 = ножницы, 3 = бумага")
 q = input('первый:')
 w = input('второй:')
 if q == w :
     print('нечья')
 elif (q == '1' and w == '2') or (q == '2' and w == '3') or (q == '3' and w == '1'):
     print('первый победил')
 elif (q == '2' and w == '1') or(q == '3' and w == '2') or (q == '1' and w == '3'):
     print('второй победил')
 else:
     print('ошибка')

 Даётся три стороны треугольника. Определить существует ли такой треугольник, равносторонний, равнобедренный, прямоугольный.
q = int(input())
w = int(input())
e = int(input())
if q == w and q == e and w == e:
    print('равностороний')
elif q == w or q == e or w == e:
    print('равнобёдренный')
elif q*q + w*w == e*e or e*e + q*q == w*w or w*w + e*e == q*q:
    print('прямоугольный')
else:
    print('error')
дз
while True:
    q = input('первое слово: ')
    w = input('второе слово: ')
   if q[-1].lower() != w[0].lower():
        print('не совподает')
        break

#for цыкл
for i in range(0,10,1):
    print(i)
for q in range(1,11,1):
    print(' ')
    for i in range(0,11,1):
        print(q,'*',i,'=',q * i,' # ',q+1,'*',i,'=',(q+1) * i)

срезы строк
q = 'qoejeupo'
for i in range(len(q)) :
    print(q[i], end=' ')

    for letter in  q:
        print(letter, end=' ')

print(q[0:4:1])
print(q[4:0:-1])
print(q[:])
print(q[::-1])

#кадеровка,ютеев
print(chr(125))
print(ord('.'))
print(chr(ord('a') + 1))

#шифр цезаря
q = input('')
for letter in q:
    if ord(letter) != 1103:
       print(chr(ord(letter) + 3 ), end = '')
    else:
        print('а',end='')


q = 'YOU ARE AN ADIOT'
print(q.isupper()) #проверяет маленькии ли буквы
w = 'We are Venom'
print(w.islower()) #проверяет большие ли буквы
e = 'i am aronman'
print(e.upper()) #увеличивает буквы
r = 'COLL'
print(r.lower()) #уменьшает буквы

#список
list_jo_meat = ['veg.','chicken','cola']
print(list_jo_meat)
list_jo_meat.pop() #pop удаляет последнию строчку
print(list_jo_meat)
list_jo_meat.append('water') #appent добовляеет
print(list_jo_meat)
print('#'* 30)
for i in range(len(list_jo_meat)):
    print(list_jo_meat[i])
print('#'* 30)
for item in list_jo_meat :
    print(item)
print('#'*30)


#задача
q = []
w = input()
w = w.split()
for i in range(len(w)):
    w[i] = int(w[i])
    if w[i] >= 160  and w[i] <= 180:
        q.append(w[i])
print(q)


q = []
w = input()
w = w.split()
for i in range(len(w)):
    w[i] = int(w[i])
    print('*'* w[i])

#функция
def print_sum_two_nums(num_1,num_2):
    result = num_1 + num_2
    return result
summa = print_sum_two_nums(123,321)
print(summa)

x = int(input())
y = int(input())
def wer():
    if x > 0 and y > 0:
        print("I")
    elif x < 0 and y > 0:
        print('II')
    elif x < 0 and y < 0:
        print("III")
    elif x > 0 and y < 0:
        print("IV")
wer()

#задача
def ask_passoword():
    a = False
    for i in range(0,3,1):
        q = int(input('пароль '))
        if q == 123:
            print('верно')
            a = True
            break
    if a == False:
        print('отказано')
ask_passoword()
'''