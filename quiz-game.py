import random
print('welcome to my quiz game')
score = 0
permission = input('do u want to play my game?(yes/no) ')
if permission == 'no':
    print('okay no problem,have a nice day')
    quit()
elif permission =='yes':
    print('alright lets play')

questions = [
    ["What does CPU stand for? ", "central processing unit"],
    ["What does GPU stand for? ", "graphics processing unit"],
    ["What is the main circuit board called? ", "motherboard"],
    ["Which component is the 'brain' of the computer? ", "cpu"],
    ["Who is considered the father of computers? ", "charles babbage"],
    ["What does RAM stand for? ", "random access memory"],
    ["What does ROM stand for? ", "read only memory"],
    ["What is the permanent memory in a computer called? ", "hard drive"],
    ["What do you call the 'brain' of a smartphone? ", "processor"],
    ["What part of the computer do you use to type? ", "keyboard"],
    ["What is the most popular search engine? ", "google"],
    ["What does 'WWW' stand for? ", "world wide web"],
    ["What is the name of the Apple operating system? ", "macos"],
    ["What is the name of the Microsoft operating system? ", "windows"],
    ["What do you call a portable computer? ", "laptop"],
    ["What is the name of the robot icon for phone software? ", "android"],
    ["What does USB stand for? ", "universal serial bus"],
    ["What do you call a small picture on your screen? ", "icon"],
    ["What is the brain of a robot or machine called? ", "microchip"],
    ["What do you call a computer program that can 'think'? ", "artificial intelligence"]
]
#randomising questions, this code makes the questions shuffle everythime u play my game
#using [:5]: to get 5 questions out of 20 questions that i made
random.shuffle(questions)
for q, a in questions[:5]:
#using .lower() and strip() for cappital letter answers
  user_answer = input(q).lower().strip()

  if user_answer == a:
    print('good job, thats the right answer')
    score = score + 1
  else:
      print('oops wrong, the answer was ' + a)

print("CONGRATULATION! YOU FINISHED THE QUIZ GAME")
print('you got ' + str(score) + ' correct answers' )
if score >=4:
    print('PERFECT SCORE! You’re officially a tech genius!.')
else:
    print("Not bad, but there's room for improvement! Review your tech basics and try again.")



