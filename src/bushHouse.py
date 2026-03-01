from rdflib import Graph, Namespace
from rdflib.namespace import RDFS

g = Graph()
g.parse("https://www.wikidata.org/wiki/Special:EntityData/Q852282.ttl", format="turtle")

WD = Namespace("http://www.wikidata.org/entity/")
WDT = Namespace("http://www.wikidata.org/prop/direct/")
SCHEMA = Namespace("http://schema.org/")

subject = WD["Q852282"]

def print_info(subject):
    print("Triples:", len(g))

    # 1) labels (human name)
    print("\nLabels:")
    for o in g.objects(subject, RDFS.label):
        print("-", o)

    # 2) descriptions (often present)
    print("\nDescriptions:")
    for o in g.objects(subject, SCHEMA.description):
        print("-", o)

    # 3) a few direct properties (truthy statements)
    props = [
        ("instance of (P31)", WDT["P31"]),
        ("country (P17)", WDT["P17"]),
        ("located in admin entity (P131)", WDT["P131"]),
        ("coordinate location (P625)", WDT["P625"]),
        ("inception (P571)", WDT["P571"]),
    ]

    print("\nSelected direct properties:")
    for label, p in props:
        values = list(g.objects(subject, p))
        if values:
            print(label + ":")
            for v in values[:5]:
                print("  -", v)