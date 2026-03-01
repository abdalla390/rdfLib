#Graph interface example mapping connections between Bob and kcl
from rdflib import Graph, Literal, Namespace, URIRef

#WDT is for properties, WD is for entities (subjects and objects)
from bushHouse import WDT, WD
from bushHouse import g as bush_g

g = Graph()
EX = Namespace("http://example.org/")

g.bind("ex", EX)  

bob = EX['bob']  # This creates a URIRef for http://example.org/bob
kcl = WD['Q245247'] 
bush = WD['Q852282']


g.add((bob, EX.name, Literal("Bob")))
g.add((bob, EX.age, Literal(30)))

g.add((bob, WDT['P69'], kcl))
g.add((bob, WDT['P1444'], bush))

print("\nBob's connections:")
print("Graph has %s statements." % len(g))

merged_g = g + bush_g

merged_g.serialize(destination="bushAndMe.ttl", format="turtle")

print("Merged graph has %s statements." % len(merged_g))

merged_g.parse("bushAndMe.ttl", format="turtle")

