import networkx as nx
from database.dao import DAO
from operator import itemgetter
from itertools import combinations

class Model:
    def __init__(self):
        self.G = nx.DiGraph()
        self.artists = {}

    def get_ruoli(self):
        lista_ruoli = []
        ruoli = DAO.get_role()
        for ruolo in ruoli or []:
            lista_ruoli.append(ruolo)
        return lista_ruoli

    def build_graph(self, ruolo):
        self.G.clear()
        artisti = DAO.get_artist(ruolo)

        if artisti is None:
            return
        for oggetto in artisti:
            self.artists[oggetto.artist_id] = oggetto

        for artista in artisti:
            if artista not in self.G.nodes():
                self.G.add_node(artista)

        for a1, a2 in combinations(artisti,2):   # Importa combinations o permutations quando vuoi tutte le coppie
            peso = self.calcolapeso(a1,a2)
            if peso < 0:
                self.G.add_edge(a1, a2, weight=abs(peso))
            elif peso > 0:
                self.G.add_edge(a2, a1, weight=abs(peso))

        return True   # Non mettessi questo punto avrei una restituzione di None che rischierebbe di triggerare controlli che non dovrebbe

    def calcolapeso(self, a1, a2):
        return a1.num_objects - a2.num_objects

    def classifica(self):
        classifica = []
        for artista in self.G.nodes():
            delta = self.calcoladelta(artista)
            classifica.append((artista,delta))
        classifica.sort(reverse=True, key=itemgetter(1))
        return classifica


    def calcoladelta(self, artista):
        if artista not in self.G.nodes():
            return
        peso_entranti = self.G.in_degree(artista, weight="weight")
        peso_uscenti = self.G.out_degree(artista, weight="weight")
        delta = peso_uscenti - peso_entranti
        return delta

    def cerca_cammino_massimo(self, L, partenza):

        try:
            L = int(L)
        except ValueError:
            return [], 0    # Anche in queste return è meglio restituire lo stesso numero di dati della return finale

        if self.G.number_of_edges() == 0:
            return [], 0
        if L not in range(3, self.G.number_of_nodes()+1):
            return [], 0

        self.best_path = []
        visti = set()   # Utile quando non vogliamo ripetizioni
        self.best_peso = float("-inf")  # -inf con il massimo, inf con il minimo

        def ricorsione(parziale, peso_corrente):

        # Se ho delle condizioni terminali le metto subito; se avessi la ricerca del cammino minimo metterei un return e basta
            if len(parziale) == L:
                if peso_corrente > self.best_peso:  # Cambio i saves quando supero la condizione da massimizzare o minimizzare
                    self.best_peso = peso_corrente
                    self.best_path = parziale.copy()
                return

            ultimo = parziale[-1]   # Fondamentale sempre

            for vicino in self.G.neighbors(ultimo):
                if vicino in parziale or (vicino, len(parziale)) in visti:
                    continue
                visti.add((vicino, len(parziale)))
                parziale.append(vicino)
                ricorsione(parziale, peso_corrente + self.G[ultimo][vicino]["weight"])
                parziale.pop()

        ricorsione([partenza], 0)
        return self.best_path, self.best_peso

    # Al posto di neighbors si può usare predecessors per invertire lo sguardo sugli archi e guardare chi viene prima
    # Allo stesso tempo però devo andare ad invertire ultimo e vicino in parentesi a riga 92
