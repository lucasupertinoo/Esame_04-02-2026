import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def load_interface(self):
        # Se ho dei dropdown posso definire chi li popola nella view e lanciarli nel controller
        self._view.load_interface()
        ruoli = self._model.get_ruoli()
        self._view.popola_dropdown_ruolo(ruoli)

    def handle_crea_grafo(self, e):
        ruolo = self._view.dd_ruolo.value

        if ruolo is None:
            self._view.show_alert("Inserisci un ruolo")
            return

        if not self._model.build_graph(ruolo):
            self._view.show_alert("Errore di accesso al database")
            return
        self._view.list_risultato.controls.clear()

        self._view.list_risultato.controls.append(
            ft.Text(f" Numero di nodi: {self._model.G.number_of_nodes()}"))
        self._view.list_risultato.controls.append(
            ft.Text(f" Numero di collegamenti: {self._model.G.number_of_edges()}"))

        # Prima faccio i controlli, poi scrivo, poi tocco tutto quello che serve nella view (togli disabled, view update...)

        self._view.dd_ruolo.value = None
        self._view.btn_classifica.disabled = False
        self._view.popola_dropdown_iniziale(self._model.G.nodes())
        self._view.dd_iniziale.value = None
        self._view.dd_iniziale.disabled = False
        self._view.btn_cerca_percorso.disabled = False
        self._view.update()

    def handle_classifica(self, e):
        classifica = self._model.classifica()
        if not classifica:
            self._view.show_alert("Nessun artista presente!")
            return

        self._view.list_risultato.controls.clear()

        for artista in classifica:
            nome = artista[0]
            delta = artista[1]
            self._view.list_risultato.controls.append(ft.Text(f"{nome} -> {delta}"))

        self._view.update()

    def genera_percorso(self, e):

        # METTI I RETURN SOTTO GLI ALERT!!!! SEMPRE!!!

        if not self._view.input_L.value:
            self._view.show_alert("Immettere un valore!")
            return
        valore = self._view.input_L.value

        try:
            L = int(valore)
        except ValueError:
            self._view.show_alert("La lunghezza deve essere un numero intero")
            return
        n = self._model.G.number_of_nodes()
        if L < 3 or L > n:
            self._view.show_alert(f"La lunghezza deve essere compresa tra 3 e {n}")
            return

        if self._view.dd_iniziale.value is None:
            self._view.show_alert("Selezionare un artista!")
            return
        artista = self._model.artists[int(self._view.dd_iniziale.value)]    # Me lo vado a prendere nella lista creata

        percorso, costo = self._model.cerca_cammino_massimo(valore, artista)
        if not percorso:
            self._view.show_alert("Nessun percorso trovato!")
            return

        self._view.list_risultato.controls.clear()
        self._view.list_risultato.controls.append(
            ft.Text(f"Percorso ottimo:"))
        for i, elemento in enumerate(percorso, 1):
            self._view.list_risultato.controls.append(ft.Text(f"{i}. {elemento}"))
        self._view.list_risultato.controls.append(ft.Text(f"peso totale = {costo}"))

        self._view.update()
