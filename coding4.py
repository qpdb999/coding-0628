#코딩 기말고사 준비 (연습)
#복습겸코딩연습
#프로그래밍 책 코드 이해


#if , elif , else문 
score = 50
if score >= 90:
    print('A')
elif score >= 80:
    print('B')
elif score >= 70:
    print('C')
else:
    print('F')


#이중if 문
subject1 = 70
subject2 = 50
if (subject1+subject2)/2 >= 60:

    if subject1 < 40:
        print("불합격")
    elif subject2 < 40:
        print("불합격")
    else:
        print("합격")
else:
    print("불합격")


#for문 
s = 0
for i in range (1, 4):
    s += i
print(s)


#이중 for 문
for i in range(2, 4):
    for j in range(1, 3):
        print(i*j, end="")
    print('')


#for each문
li = [3, 6, 9]
for a in li:
    print(a)


#이중 for each문
li = [[1, 2], [3, 4, 5]]
for a in li:
    for b in a:
        print(b, end='')

#while문
i = 0
sum = 0
while i < 3:
    i += 1
    sum += i
print(sum)


#이중 while문 
i = 2   
while i < 4:
    j = 1
    while j < 3:
        print(i * j, end='')
        j += 1
    print()
    i += 1


#break문
for i in range(5):
    if i == 2:
        break    
    print(i)


#continue문
for i in range(5):
    if i == 2:
        continue
    print(i)


#함수
def hello():
    print('Hello, World')
hello()


#매개변수
def add(a, b):
    return a + b
x = add(1, 2)
print(x)


#함수의 결괏값 반환
def add_sub(a, b):
    return a+ b, a - b
x, y = add_sub(1, 2)

print(x)
print(y)