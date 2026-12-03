from database.DAO import DAO
import networkx as nx



# il model all'esame sarà sempre vuoto
class Model:
    def __init__(self):
        self._lista_autori = []
        self._dizionario_autori = {}
        self._grafo = None
    def createGraph(self):
        if len(self._lista_autori) != 0:
            pass

        else: # non ancora letti
            self._lista_autori = DAO.read_all_authors()
            for a in self._lista_autori:
                self._dizionario_autori[a.author_id] = a

        # Posso iniziare a costruire il grafo
        if self._grafo is not None:
            return self._grafo
        self._grafo = nx.Graph()


        # Costruisco i NODI del grafo usando la lista di autori (devono essere oggetti hashable)
        self._grafo.add_nodes_from(self._lista_autori)


        # Costruisco gli ARCHI
        collaborations = DAO.read_all_collaborations(self._dizionario_autori)
        for c in collaborations:
            self._grafo.add_edge(c.autore1, c.autore2, p=c.p)


        return self._grafo

    def getTopCollaborations(self):
        collaborations = DAO.read_all_collaborations(self._dizionario_autori)
        sorted_collaborations = sorted(collaborations, key = lambda collab: collab.p, reverse=True) # Mi ordina dall'alto le collaborazioni più frequenti

        top_collaborations = []
        for i in range(0, 20):
            top_collaborations.append(sorted_collaborations[i])

        return top_collaborations


    def get_Authorships(self):
        rows = DAO.read_all_authorship()
        for row in rows:
            publication_id = row["publication_id"]
            author_id = row["author_id"]

    def createGraph_with_simple_SQL(self):
        if len(self._lista_autori) != 0:
            pass

        else:  # non ancora letti
            self._lista_autori = DAO.read_all_authors()
            for a in self._lista_autori:
                self._dizionario_autori[a.author_id] = a

        # Posso iniziare a costruire il grafo
        if self._grafo is not None:
            return self._grafo
        self._grafo = nx.Graph()

        # Costruisco i NODI del grafo usando la lista di autori (devono essere oggetti hashable)
        self._grafo.add_nodes_from(self._lista_autori)

        # Costruisco gli ARCHI
        authorships = DAO.read_all_authorship()

        # creo un dizionario dve ogni chiave è l'id pubblicazione e per ogni pubblicazione
        # memorizzo una lista di oggetti di tipo Autore
        authors_by_publication = {}
        for row in authorships:
            publication_id = row["publication_id"]
            author_id = row["author_id"]
            if publication_id not in authors_by_publication: # Se la lista non c'è ancora la creo
                authors_by_publication[publication_id] = []
            else: # Atrimenti le aggiungo alla lista con chiave publication_id gli oggetti autori
                authors_by_publication[publication_id].append(self._dizionario_autori[author_id])


        # Itero ogni autore fra di loro per ogni pubblicatizione e poi aggiungo gli archi
        for coauthors in authors_by_publication.values():
            for i in range(0, len(coauthors)):
                for j in range(i+1, len(coauthors)):
                    a1 = coauthors[i]
                    a2 = coauthors[j]
                    if self._grafo.has_edge(a1, a2):
                        self._grafo[a1][a2]['p'] += 1
                    else:
                        self._grafo.add_edge(a1, a2, p=1)


        return self._grafo



    def calcola_componente_connessa(self, nodo_sorgente):
        albero = nx.dfs_tree(self._grafo, nodo_sorgente)
        return albero



    def visita_in_profondita_ricorsiva(self, nodo_sorgente):
        visitati = set() # insieme per tenere traccia dei nodi già visitati
        elenco_di_nodi = [] # lista per tenere in ordine i nodi dell'albero di visita

        # faccio partire la ricorsione
        def ricorsione(nodo):
            visitati.add(nodo)
            elenco_di_nodi.append(nodo)
            for vicino in self._grafo.neighbors(nodo):
                if vicino not in visitati:
                    ricorsione(vicino)

        ricorsione(nodo_sorgente)
        return elenco_di_nodi





