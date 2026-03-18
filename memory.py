import os
from neo4j import GraphDatabase
from dotenv import load_dotenv

load_dotenv()

class IlluminusMemory:
    class IlluminusMemory:
        import os
from neo4j import GraphDatabase
from dotenv import load_dotenv

load_dotenv()

class IlluminusMemory:
    def __init__(self):
        # 1. FETCH CREDENTIALS
        uri = os.getenv("NEO4J_URI")
        user = os.getenv("NEO4J_USER")
        password = os.getenv("NEO4J_PASSWORD")

        # 2. INITIALIZE DRIVER (The Critical Fix)
        try:
            self.driver = GraphDatabase.driver(uri, auth=(user, password))
            # Verify the connection works right now
            self.driver.verify_connectivity()
            print(" [+] NEO4J CONNECTION SUCCESSFUL")
        except Exception as e:
            print(f" [!] NEO4J CONNECTION FAILED: {e}")
            # We set it to None so the error is clearer later
            self.driver = None 
            raise ConnectionError("Could not connect to Neo4j. Check your .env file.")

    def close(self):
        if self.driver:
            self.driver.close()

    def add_relation(self, subject, relation, obj):
        # NORMALIZATION
        subject = subject.strip().title()
        obj = obj.strip().title()
        relation = relation.strip().upper()

        if not self.driver:
            print(" [!] ERROR: No active driver found.")
            return

        with self.driver.session() as session:
            query = """
            MERGE (a:Entity {name: $subject})
            MERGE (b:Entity {name: $obj})
            MERGE (a)-[r:RELATION {type: $relation}]->(b)
            SET r.last_updated = timestamp()
            """
            session.run(query, subject=subject, relation=relation, obj=obj)
            print(f" [GRAPH] Linked: {subject} --({relation})--> {obj}")
        # THIS IS WHERE IT CRASHED BEFORE
        with self.driver.session() as session:
            query = """
            MERGE (a:Entity {name: $subject})
            MERGE (b:Entity {name: $obj})
            MERGE (a)-[r:RELATION {type: $relation}]->(b)
            SET r.last_updated = timestamp()
            """
            session.run(query, subject=subject, relation=relation, obj=obj)
            print(f" [GRAPH] Linked: {subject} --({relation})--> {obj}")
    def close(self):
        self.driver.close()

    def add_relation(self, subject, relation, obj):
        # NORMALIZATION: Force Title Case to merge "Nvidia" and "NVIDIA"
        subject = subject.strip().title()
        obj = obj.strip().title()
        relation = relation.strip().upper()

        with self.driver.session() as session:
            query = """
            MERGE (a:Entity {name: $subject})
            MERGE (b:Entity {name: $obj})
            MERGE (a)-[r:RELATION {type: $relation}]->(b)
            SET r.last_updated = timestamp()
            """
            session.run(query, subject=subject, relation=relation, obj=obj)
            print(f" [GRAPH] Linked: {subject} --({relation})--> {obj}")