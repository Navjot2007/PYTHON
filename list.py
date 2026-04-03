#list -> es: y=['roma','napoli','milano'] 
#permette di avere anche duplicati


#dict -> es: y={"nome":"luca, "eta": 25"}
#set -> es: y={'roma','napoli','milano'}

#list 
x=["milano","roma","napoli"]
y=["ciao",909,False] #permette anche di avere valori di tipo diverso quindi non solo stringhe ecc

print(len(y))

#possibile creare lista anche con funzione list
z=list(("milano","roma","napoli","brescia"))
#per printare
print(z[:-2])#dal primo che non lo prende come riferimento fino alla fine; 
#da notare che [1:2]->non prende il primo prendere il prossimo e il 2 non lo printa
for lista in z:
    print(lista)

#modificare elementi della lista: come si fa negli altri linguaggi di programmazione normalmente
x[0]="udine"
#per printare gli elementi della lista posso fare direttamente print della lista senza fare per forza il for
#print(x)

#cambiare i numeri in range
x[1:3]=["brescia","udine","milano"]
print(x)

#posso fare anche tipo:
x[1:3]=["brescia"] #così mi da come risultato ['milano', 'brescia', 'milano'] mette solo una volta brescia e la prossima eventuale città la cancella
print(x)

#inserire nuovi elementi
#append, insert,extend

x.append("mondo") #lo mette all'ultimo 
print(x)

#scelgo la posizione dove inserire la città es
x.insert(1,"mondo2") #lo mette nella posizione che gli indico prima
print(x)

#extend a aggiunge dati a una lista gia esistente
y=["delhi","mumbai"]

x.extend(y)
print(x)

#rimuovere elementi
z=["udine","latina","fireze","venezia"]
#z.remove("fireze") #specificando la città
#z.pop()#è l'append della rimozione in questo caso togli l'ultimo 
#ma posso anche inserire tipo un indice
#z.pop(1)
#print(z)

#oppure posso usare anche
del z[0] #posso usare ----del z---- per rimuovere tutta la lista
#però quando faccio il print avrò sicuramente dei problemi in quanto voglio printare una cosa che ho cancellato
print(z)

#per pulire tutta la lista
#in questo caso z esiste cmq però è vuota            m
z.clear()

for citta in x :
    print (citta)

#posso anche usare il range

for i in range(len(z)):
    print(z[i])


#list comprehension
[print(citta) for citta in x]
#posso anche mettere un if dopo; per mettere una eventuale condizione
[print(citta) for citta in x if citta!='mumbai'] 

#per ogni citta presente in x lui mi inserisce come la sua citta milano 
y=["roma","latina"]
citta2= ["milano" for citta in y]
#se città è diversa da roma allora mi mette come città milano se no non fa nulla cioè tipo in questo caso roma non me lo printa neanche
citta2= ["milano" for citta in y if citta!="roma"]
print(citta2)

#modificare l'ordine
#asc, desc, reverse

#ordina in modo alfabetico, numerico gli elementi della lista
y.sort()
print(y)

#si può fare anche al contrario in in modo decrescente alfanumerico
y.sort(reverse=True)
print(y)

#copiare una lista
lista_citta1=["udine", "bari", "napoli", "ancona"]
lista_citta2=lista_citta1 #così non la copio ma metto solo un riferimeto a citta1
print(lista_citta2)
#se vado a cambiare la lista 2 nell'indice zero lui mi cambia 
#automaticamente anche la lista 1
lista_citta2[0]="mosca"
print(lista_citta1)

#se invece io voglio creare prorpio delle copie distinte così che se modifico una non mi modifica l'altra allora
#copy, o list
lista_citta2=lista_citta1.copy() # uguali
lista_citta2=list(lista_citta1) # uguali

#per unire insieme più liste: 
# +, append(), extend()
print(lista_citta1 + lista_citta2)

#con append sono constretto a usare il for 
for citta in lista_citta1:
    lista_citta2.append(citta)

#extend()
lista_citta1.extend(lista_citta2)
print(lista_citta1)