def scraping(tag): #<p>Усім привіт!</p>
    first_tag_indx = tag.find(">")
    without_first_tag = tag[first_tag_indx + 1::]
    second_tag_indx = without_first_tag.find("</")
    content = without_first_tag[:second_tag_indx:]
    return content

scraping("<p>Усім привіт!</p>")
    

a = "1234123"
print(scraping("<p>Усім привіт!</p>"))

def sho_za_bizness(text):
    index_Of_zakaz = text.find('#')
    index_Of_uah = text.find('грн') - 1
    zakaz = ""
    uah = ""
    list_zakazov = []
    while True:
        index_Of_zakaz += 1
        if text[index_Of_zakaz].isalnum():
            zakaz + text[index_Of_zakaz]
        break 
    while True:
        index_Of_zakaz -= 1
        if text[index_Of_uah].isalnum():
            uah = text[index_Of_uah] + uah
        break
    list_zakazov.append({zakaz: uah})

    #...
    return list_zakazov

print(sho_za_bizness('Доброго дня, моє замовлення #48152 на суму 1450 грн затримується!'))



class DirectedGraph:
    def __init__(self):
        self.graph = {}

    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, u, v):
        if v not in self.graph[u]:
            if u not in self.graph[v]:
                self.graph[u].append(v)
                self.graph[v].append(u)

    def view_graph(self):
        return self.graph

    def to_directed_matrix(self, graph):
        nachalo = self.graph.keys()
        index = 0
        while True:
            stroka = nachalo[index] + " | "
            # for i in self.graph[v]
            





