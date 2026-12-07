from heapq import heappop, heappush
#Huffman handler om å representere symbolder med binære tall, dette skal optimaliseres
#symbolene har også en frekvens som sier noe om hvor ofte de forekommer
#Huffman tærer er lagd for å komprimere data
#Kjøretid er O(n*log(n))

#Bruk indekser - Alex
#C er biblotek med symbol og frekvens

class NodeOld:
    def __init__(self, freq, symbol, left_child, right_child):
        self._freq = freq
        self._symbol = symbol
        self._left = left_child
        self._right = right_child


def huffman(C):
    queue = []
    for (s,f) in C:
        heappush(queue, NodeOld(f, s, None, None))
    
    while len(queue) > 1:
        v1 = heappop(queue)
        v2 = heappop(queue)
        f = v1.freq + v2.freq
        heappush(queue, NodeOld(f, None, v1, v2)) 

    #returnerer rooten til treet 
    return heappop(queue)

# Pensum har endret seg litt huffman algortimen ser litt anerledes ut 
class NodeNew:
    def __init__(self, freq, symbol):
        self._freq = freq
        self._symbol = symbol
        self._left = None
        self._right = None

def Huffman(C):
    Q = []
    for (s,f) in C:
        heappush(Q, NodeNew(f, s)) #Insert
    while len(Q) > 1:
        v1 = heappop(Q) #RemoveMin
        v2 = heappop(Q) #RemoveMin
        f = v1.freq + v2.freq
        v = NodeNew(None, f)
        v.left = v1
        v.right = v2
        heappush(Q, v)
    
    return heappop(Q)

def Decode(v, code):
    for b in code:
        if b == 0:
            v = v.left
        else: 
            v = v.right
    return v.symbol

def Encode(v, D, code):
    if v.left is None and v.right is None:
        D[v.symbol] = code
        return D

    Encode(v.left, D, code + [0])
    Encode(v.right, D, code + [1])
    return D

    