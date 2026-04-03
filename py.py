#hashtag per commento; ctrl u accentata per commentare tutto
#indentazione-> codice strutturato con spazi tabulazione tipo html

msg=input("inserisci ...")

print(msg)

if 1>5:
    print("ciao") #indentazione

citta=['roma','napoli','milano']

x,y,z=5.5,100,987
c=h=f=100
q,w,e=citta

print(x,y,z)
print(c,h,f)
print(q,w,e)

#per visualizzare il tipo di dato

print(type(x)) #se scrivo type da solo non succede nulla con print mi da il tipo di dato
#boolean è True e False con la prima lettera maiuscola non minuscola

#casting->per trasformare tipo la stringa in intero o viceversa
#int(); str(); float()-> la somma tra un numero intero e un numero float funziona invece

x=5.4
y=5

print(x+y)

#valori booleani
print(11<10) #da come risultato true o false

if 5<10:
    print("m")
else:
    print("M")


#variabili che danno sempre false
    #bool(False)
    #bool(none)
    #bool(0) invece bool(1) da come risutato true
    #bool("")
    #bool(())
    #bool([])
    #bool({})

#es

pane=0

if pane:
    print("pane c'è a casa") # questo viene scritto se pane è true ma in questo caso è 0 quindi è false e passo alla condizione sotto e viene svolto l'else
else:
    print("pane da comprare")