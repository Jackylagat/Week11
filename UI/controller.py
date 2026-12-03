import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handleCreateGraph(self, e):
        grafo = self._model.createGraph()

        # Qua metto nella listview il grafo completo
        self._view._lst_result.controls.clear()
        self._view._lst_result.controls.append(ft.Text(f'{grafo}'))

        # Qua gestisco le collaborazioni più frequenti
        top_collabs = self._model.getTopCollaborators()
        for c in top_collabs:
            self._view._lst_result.append(ft.Text(f'{c}'))

        self._view.update_page()




    def handleConnectedComponent(self, e):
        autore = self._view._txtAuthorId.value
        try:
            id_autore = int(autore)
        except:
            self._view.alert('Devi inserire un numero intero!')
            return

        if id_autore not in self._model._dizionario_autori:
            self._view.alert('Devi inserire un id valido!')
            return
        nodo_sorgente = self._model._dizionario_autori[id_autore]
        albero = self._model.calcola_componente_connessa(nodo_sorgente)
        lista = self._model.visita_in_profondita_ricorsiva(nodo_sorgente)
        print(lista)



