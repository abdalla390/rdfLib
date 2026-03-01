# RDF Graph Experiment with Python

## Overview
This project explores creating and manipulating RDF graphs using RDFLib.

## Learning Objectives

- Create RDF graphs using RDFLib
- Define URIRefs, Literals, and Blank Nodes
- Use namespaces
- Add and merge triples
- Serialize graphs (Turtle, N-Triples, JSON-LD)
- Save and load RDF files

## Getting Started

### Prerequisites
```bash
pip install rdflib
```

### Project Structure
```
.
├── README.md
├── src/
│   └── main.py
└── output/
    └── graphs/
```

## Key Concepts

### URIRefs
Represent resources with unique identifiers.

### Literals
Represent data values with optional language tags or datatypes.

### Blank Nodes
Represent anonymous resources without explicit URIs.

### Namespaces
Define prefixed identifiers for common vocabularies.

### Serialization Formats
- **Turtle**: Human-readable RDF format
- **N-Triples**: Line-based RDF format
- **JSON-LD**: JSON-based linked data format

## Usage

Run the main script:
```bash
python src/main.py
```
