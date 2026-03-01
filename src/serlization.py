# This module provides a function to print the serialization of an RDF graph in various formats.


from me import merged_g

def print_serialization(graph, format_name=None, limit=20):
    if format_name == "turtle":
        ttl = graph.serialize(format="turtle")
        lines = ttl.splitlines()
        print("\nFirst 20 lines of the merged graph in Turtle format:")
        for line in lines[:20]:
            print(line)
    elif format_name == "nt":
        nt = graph.serialize(format="nt")
        lines = nt.splitlines()
        print("\nFirst 20 lines of the merged graph in N-Triples format:")
        for line in lines[:20]:
            print(line)
    elif format_name == "json-ld":
        jsonld = merged_g.serialize(format="json-ld", indent=4)
        print("\nFirst 40 lines of the merged graph in JSON-LD format:")
        lines = jsonld.splitlines()
        for line in lines[:40]:
            print(line)
    else:  
        print("\nUnsupported format. Please choose 'turtle', 'nt', or 'json-ld'.")


