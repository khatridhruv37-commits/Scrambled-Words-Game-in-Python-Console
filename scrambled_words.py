

# scrambled words

import random
import pyttsx3

word_list=["apple","python","education","mathematics","statistics","trigonometry","matrix","queen",
           "umbrella","coding","computer","ball","file","game","condition","parameter","contradiction"
           ,"availability","science","data","physics","metaphysics","paranormal","institution",
           "delusion","king","dog","cat","foot","flower","rain","water","fire","jungle","time","keyboard"
           ,"animals","human","elephant","javascript","tautology","relationship","dance","art","song"
           ,"paranthesis","book","motivaiton","consistency","word","password","fan","air","tissue",
           "exorcism","logistics","endomorphism","physiological","psycological","physical","functional",
           "metamorphism","philosophy","constitution","photosynthesis","retina","intestine","brain"
           ,"conciousness","sugar","duality","programming","solution","question","answer","divine","spritual"
           ,"characterstics","neuromorphism","alpha","console","output","problematic","parallel","rhombus",
           "saxophone","explore","xerox","multinational","multiple","double","paracetamol","lips","pills"
           ,"friends","romantisizing","palindrome","neuroscience","tomato","cabbage","isolation","hyperrealism"
           ,"multidimensional","dimension","hypothermia","meosis","hypermetropia","myopia","convex","concave"
           ,"conventional","space","astrology","astrophysist","astronomy","aestronaut","washing","machine",
           "buqoite","tubelight","donkey","zebra","charger","uranus","neptune","blackhole","chalk","duster"]

a=random.choice(word_list)
d=list(a)
random.shuffle(d)
f="".join(d)
pyttsx3.speak("Guess the Scrambled word!")
print(f"Scrambled Word: {f}")
lives=5
while lives>0:
    n=input("Guess the word: ")
    if n==a:
        pyttsx3.speak((a))
        print(f"You Guessed '{a}' Right!")
        print("You Win!")
        pyttsx3.speak(f"You Guessed {a} Right!, YOU WIN!")
        break
    else:
        lives-=1
        print("❤️ "*lives)
        print("You lost a life!")
        pyttsx3.speak("You lost a life!")
        
if lives==0:
 print(f"You failed to guess '{a}' right")
 print("You lose!")
 pyttsx3.speak(f"You failed to guess '{a}' right, You Lose!")
 


