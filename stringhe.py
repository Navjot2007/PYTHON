#stringhe multilinee (multirighe) uso 3 doppi apici o 3 singoli apici; usando apici singoli non funziona non lo conta come stringhe

x=""" csdfs
    sdfafa"""

y="ciao"

print(y[0]) #stringhe da vedere come array

#capire la lunghezza di una stringa len() ->inquesto caso non si parte per contare da 0 ma da 1
print(len(x)) 

#prendere parti di stringhe [da dove voglio partirte:dove voglio arrrivare] lo zero all'inizio è implicito posso anche non scriverlo 
#funziona anche se supera la lunghezza delle stringhe
print(y[3:])
print(y[0:3])
print(y[2:6])
print(y[-3:]) #possibile usare gli indici negativi a partire dalla fine della stringa e si inzia da -1 andando in avanti

#metodi per stringhe
#stringa.upper() ->trasforma la stringa in tutto maiuscolo
#stringa.lower() ->trasforma la stringa in minuscolo
#stringa.strip() ->toglie gli eventuali spazi davnati o alla fine
#stringa.replace("o","w") ->trasformerà tutte le o della stringa in w
#print(x+y) -> concatenare le stringhe

#format() per combinare stringhe e numeri insieme
prova="ciao {1},{0}" #si possono mettere anche indici in modo che lui prende i valori inseriti nel print e prende gli indici e in base a quelli li mette dentro 

#print(prova.format(15)) 
# o  x=15 print(prova.format(x))

#per più di un valore
print(prova.format(15,12))

#escape caratteri

#prova1="ciao "caio"" così in caio da errore pk secondo lui i 2 apici si chuidono prima e poi c'è una cosa che non è presente nei 2 apici
prova1="ciao \"coap\"" #così con 2 backslash uno prima degli apici e uno dopo la parola risolvo tutto
prova2='sono all\'e\'' #esempio 2 quando voglio fare un apostrofo usando un solo apice
print(prova2)