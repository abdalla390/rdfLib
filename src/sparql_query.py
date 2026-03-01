import requests


def query_wikidata(sparql_query):
    url = 'https://query.wikidata.org/sparql'
    headers = {
        'User-Agent' : 'MyProjectName/1.0 (email@example.com)'
    }

    response = requests.get(url, params={'query': sparql_query, 'format': 'json'}, headers=headers)
    response.raise_for_status()
    return response.json()

query = """
SELECT ?university ?universityLabel (COUNT(DISTINCT ?person) AS ?alumniCount)
WHERE {
  ?university wdt:P361 wd:Q170027 .   # part of University of London
  ?person wdt:P69 ?university .       # educated at that university

  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?university ?universityLabel
ORDER BY DESC(?alumniCount)
"""


results = query_wikidata(query)

for item in results["results"]["bindings"]:
    print(
        item["universityLabel"]["value"],
        "-",
        item["alumniCount"]["value"]
    )



query = """
SELECT ?university ?universityLabel (COUNT(DISTINCT ?occupation) AS ?occupationCount)
WHERE {
  ?university wdt:P361 wd:Q170027 .      # part of University of London
  ?person wdt:P69 ?university .          # educated at that university
  ?person wdt:P106 ?occupation .         # occupation

  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?university ?universityLabel
ORDER BY DESC(?occupationCount)
"""



result = query_wikidata(query)

for item in result["results"]["bindings"]:
    print(
        item["universityLabel"]["value"],
        "-",
        item["occupationCount"]["value"]
    )
    
print("\nNow let's see how the number of distinct occupations among University of London alumni has changed over time.\n")

query = """
SELECT ?year (COUNT(DISTINCT ?occupation) AS ?occupationCount)
WHERE {
  ?university wdt:P361 wd:Q170027 .
  ?person wdt:P69 ?university .
  ?person wdt:P106 ?occupation .
  ?person wdt:P569 ?birthDate .

  BIND(YEAR(?birthDate) AS ?year)

  FILTER(?year >= 1850)
}
GROUP BY ?year
ORDER BY ?year
"""

result = query_wikidata(query)

for item in result["results"]["bindings"]:
    print(
        item["year"]["value"],
        "-",
        item["occupationCount"]["value"]
    )