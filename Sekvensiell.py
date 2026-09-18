#Lenkelister 
#Disse algortimene tar ikke hensyn til oppdatering av L.first og L.last, det tas
#helle ikke hensyn til om listen er tom 

#L er lenket list, i er indeks
#Enkelt lenket liste
class Node:
    def __init__(self, element):
        self.e = element
        self.next = None
        self.prev = None

def FindNode(L, i):
    it = L.first
    for j in range(0, i-1):
        it = it.next
    return it

def InsertAfter(v, e):
    u = Node(e)
    u.next = v.next
    v.next = u

def RemoveAfter(v):
    temp = v.next.e
    v.next = v.next.next
    return temp 


#Dobbelt lenkeliste
def InsertAfterDo(v,e):
    u = Node(e)
    u.prev = v
    u.next = v.next
    v.next.prev = u
    v.next = u

def InsertBefore(v, e):
    InsertAfterDo(v.prev, e)

def Remove(v):
    v.prev.next = v.next
    v.next.prev = v.prev
    return v.element 

#Er vanlig med første og siste pekere i slike lister som peker på første og siste element 
#L.first og L.last må tas hensyn til hvis de eksisterer, for å gjøre dette i algortimene over trenger man
#masse if tester slik at pekere kan oppdateres eller evt settes til null
#Vanligvis isteden for selve noden så får man indeksen som noden ligger på, da blir kjøretidskomplekistet O(n), men 
#ovenfor er det ikke slik, her får vi noden som parameter som gir kjøretidskompleksitet O(1)

#Dynamisk Array
class D:
    def __init__(self, A, n):
        self.A = A #array
        self.n = n #plasser 

def EnsureCapacity(D):
    if D.n < len(D.A):
        return
    A = list()
    for i in range(0, 2*D.n):
        A.append(0)
    for j in range(0, D.n):
            A[j] = D.A[j]
    D.A = A

def PushBack(D, e):
    EnsureCapacity(D)
    D.A[D.n] = e
    D.n += 1

def RemoveAr(D, i):
    for j in range(i, D.n - 2):
        D.A[i] = D.A[i+1]
    D.A[D.n-1] = None 
    D.n = D.n - 1


#PushBack har amortisert kjøretidskompleksitet O(1) fordi EnsureCapacity dobler kapasiteten hver gang
#den kalles - kallene skjer sjeldnere og sjeldnere (ved n, 2n, 4n, ... elementer), dette blir toalt 2*O(n)
#og som vi alle vet er 2*O(n) = O(n), så totalkostnaden 
#av alle resize-operasjoner over n PushBack-kall blir O(n), altså O(1) i snitt per kall















