#condizione if
x=11
y=5

#per verifica che 2 variabili sono uguali si usa il doppio uguale che sta a dire tipo in questo caso:
#x è uguale a 10
#diverso viene fatto come negli altri linguaggi con !=
if x==y:
    print("sono uguali")

#elif else(normale come gli altri linguaggi di progrmmazione)
#elif viene usato se una cosa non va bene nell'if per fare un ulteriore condizione nell'else
#al posto di elif si può usare anche else if ma richiede molto spazio allora meno usato
if x==y:
    print("sono uguali")
elif x<y:
    print("x minore di y")


#operatori logici and (&) (tutti e 2 condizioni verificate) or (||) (una condizione verificata)

if 10<x<20: #questa sintassi non si può usare in altri linguaggi
    print("x compreso tra 10 e 20")

#stessa cosa posso scriverla con and
if 10<x and x<20:  #al posto di and posso scrivere anche &
    print("x compreso tra 10 e 20")

if 10<x or x<20: 
    print("x compreso tra 10 e 20")

#operatore logico not
if not(x<10): #normalmente con x=11 non intrerebbe nell'if facendo il print sotto ma visto che non deve essere x minore di 10 quindi entra trasforma il false in true e entra e printa il print
    print("condizione verificata")

#short end di if
#questo possbile farlo solo se c'è una solo istruzione dopo l'if quindi se dopo voglio mettere 2 if non posso farlo 
if x>10: print("è maggiore di 10")

print("x è maggiore di 10") if x>10 else print("è minore di 10") # il primo print si riferisce all'if

#if innestati o annidati serie di if


#ciclo while

i=0

# while i<6:
#     print(i)
#     i+=1

#break,continue,else
#break usato normalmente come negli altri linguaggi

#break
# i=0
# while i<6:
#     if(i==3):
#         break
#     i+=1

#continue
i=0
while i<6:
    i+=1 #i++ da mettere sopra pk se no i resterà sempre uguale a 3 pk se i==3 non svolge la parte sotto e resta in un loop
    if(i==3):
        continue #salta il 3 e printa prima il 2 e poi il 4
        #con continue si salta subito alla prossima iterazione cioè non fa più quello che c'è sotto tipo in questo caso print non viene svolto e passa direttamente al while
    print(i)

#else ->identico dell'if

i=0
while i<6:
    print(i)
    i+=1
else: #uguale identico all'if tipo alla fine dell'iterazione serve per fare qualcosa quando finisce
    print("finito") 
    
#FOR

lista_citta=["milano","roma","napoli"]
stringa="anguria"
for citta in lista_citta:
    print(citta)

#per fare tipo il for classico che itera su numeri
#stessa cosa con else ,continue e break stessa cosa con while
for x in range(6):
    if x==3:
        break #la parte sotto non viene più fatta neanche else
    print(i)
else:
    print("for finito")

