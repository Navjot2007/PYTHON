#tuple -> es: y=('roma','napoli','milano')
#non modificabili (si può ma con un escamotage) quando sono state create, permette anche duplicati

x=("milano","roma")
print(type(x)) #da classe tuple
#per creare una tuple con un singolo valore
y=("milano")
print(type(y)) #questo da come print non una tuple ma una stringa
#per avere una singolo valore in una tuple devo avere una virgola
y=("milano",) #pe run singolo valore così mi mette un singolo valore in una tuple
print(type(y))

#x[0]="verona" non posso modificarla

#per printare la lunghezza
print(len(x))

#posso creare anche una tuple con la funzione:
#stessa cosa che si faceva con list
z=tuple(("latina","milano","genova"))
print(type(z))

#accedere elementi di una tuple:
print(x[:2]) # ecc

#per vedere se un elemento esiste: (vale la stessa cosa anche per le liste)
#uguale alle liste
if "milano" in x:
    print("milano è presente nella lista")

#allora normalmente non posso andare a modificare gli elementi
#tranne se uso un escamotage
#ovvero: prendo la tuple la trasformo in una lista poi la ritrasformo in una tuple

q=("sardegna","sicilia","lombardia")
r=list(q) #assegno la tuple come una lista ad un altra variabie
r[0]="emilia-romagna"
q=tuple(r)
print(q)

#per cancellare, non posso farlo direttamente sulla tupple ma devo fare sulla lista poi la lista
#diventa una tuple e posso printarlo
#r.remove("sicilia")
#print(r)

#oppure posso usare la funzione (del) che però rimuove tutti gli elementi non solo uno 
del(q) #cancella tutti gli elementi se dopo però facci print ovviamente mi da errore

#prendere una tuple e spachettare gli elementi 

citta=("venezia","catania","padova")
(x,y,z)=citta
print(x)
print(y)
print(z)

#se la nostra tuple ha più elementi di quelli che io voglio tirare fuori non come nel primo caso

citta=("venezia","catania","padova","piacenza")
(x,y,*z)=citta
print(x) #singola varibialie prende venezia
print(y) #singola variabile prende catania
print(z) #prende tutto il resto cioè padova e piacenza 
#z->è uguale a una lista e quindi posso fare: 
print(z[0])

#ciclare elementi di una tuple
for c in citta:
    print(c)
print("-------------------------")
#oppure
for i in range(len(citta)):
    print(citta[i])

print(len(citta))

#stessa cosa con il while
i=0
while i < len(citta):
    print(citta[i])
    i+=1

#unire più tuple con il +

lista_citta=("venezia","catania","padova","piacenza")
lista_citta2=("bologna","torino","palermo","firenze")

#in questo caso abbiamo creato una nuova tuple
liste_citta=lista_citta + lista_citta2
print(liste_citta)

#posso usare la funzione count()
#questo mi conta tipo in specifico se c'è una città o meno
#e mi da indietro un numero 
x=liste_citta.count("milano")
print(x)

