from chunkers import pack

SENTS = [(0, 400), (400, 700), (700, 900), (900, 1150), (1150, 1450), (1450, 1600)]
print("overlap 200:", pack(SENTS, size=1000, overlap=200))
print("overlap 0:  ", pack(SENTS, size=1000, overlap=0))
print("long sent:  ", pack([(0, 300), (300, 1800), (1800, 2000)], size=1000, overlap=200))