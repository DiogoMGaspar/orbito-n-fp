'''
TAD Posição

Construtor:
cria posicao: str x int → posicao

Seletores:
obtem pos col : posicao → str
obtem pos lin: posicao → int

Reconhecedor:
eh posicao: universal → booleano

Teste:
posicoes iguais : universal x universal → booleano

Trnasformadores:
posicao para str : posicao → str
str para posicao: str → posicao
'''

def cria_posicao(col, lin):
    '''
    Cria uma posição.

    Argumentos:
        col (Any): coluna
        lin (Any): linha
    
    Return:
        posicao: posição criada
    '''
    if not (isinstance(col, str) and len(col) == 1 and ord('a') <= ord(col) <= ord('j'))\
        or not (type(lin) == int and 1 <= lin <= 10):
        raise ValueError('cria_posicao: argumentos invalidos')
    return (col, lin)

def obtem_pos_col(pos):
    '''
    Obtém a coluna de uma posição.

    Argumentos:
        pos: posição
    
    Return:
        col (str): coluna da posição pedida
    '''
    return pos[0]

def obtem_pos_lin(pos):
    '''
    Obtém a linha de uma posição.

    Argumentos:
        pos: posição
    
    Return:
        lin (int): linha da posição pedida
    '''
    return pos[1]

def eh_posicao(arg):
    '''
    Verifica se o argumento é uma posição.

    Argumentos:
        arg (Any): argumento a ser verificado
    
    Return:
        Bool: True or False
    '''
    if not (isinstance(arg, tuple) and len(arg) == 2):
        return False
    
    col = obtem_pos_col(arg)
    lin = obtem_pos_lin(arg)

    return isinstance(col, str) and len(col) == 1 and ord('a') <= ord(col) <= ord('j')\
            and type(lin) == int and 1 <= lin <= 10

def posicoes_iguais(pos1, pos2):
    '''
    Verifica se duas posições são iguais.

    Argumentos:
        pos1 (Any): posição 1
        pos2 (Any): posição 2

    Return:
        Bool: True or False
    '''
    return eh_posicao(pos1) and eh_posicao(pos2) and pos1 == pos2

def posicao_para_str(pos):
    '''
    Converte uma posição em uma string.

    Argumentos:
        pos: posição pretendida
    
    Return:
        posStr (str): string correspondente à posição referida
    '''
    col = obtem_pos_col(pos)
    lin = str(obtem_pos_lin(pos))
    return col + lin

def str_para_posicao(posStr):
    '''
    Converte uma string em uma posição.

    Argumentos:
        posStr (string): string pretendida
    
    Return:
        pos: posição correspondente á string referida
    '''
    col = posStr[0]
    lin = int(posStr[1:])
    return (col, lin)

def eh_posicao_valida(pos, n: int):
    '''
    Verifica se uma posição é válida.

    Argumentos:
        pos: posição pretendida
        n (int): número de órbitas do tabuleiro

    Return:
        Bool: True or False
    '''
    col = obtem_pos_col(pos)
    lin = obtem_pos_lin(pos)
    length = 2 * n
    return isinstance(col, str) and len(col) == 1 and ord('a') <= ord(col) < (ord('a') + length)\
        and type(lin) == int and 1 <= lin <= length

def aplica_vetores(pos, n: int, listVectors: list):
    '''
    Função auxiliar: Aplica vetores a uma posição e retorna as posições que são válidas.

    Argumentos:
        pos: posição pretendida
        n (int): número de órbitas do tabuleiro
        listVectors (list): lista com os vetores a aplicar

    Return:
        res (tuple): tuplo com todas as posições válidas resultantes dos vetores
    '''
    col = obtem_pos_col(pos)
    lin = obtem_pos_lin(pos)
    res = ()

    for vetorCol, vetorLin in listVectors:
        if ord('a') <= ord(col) + vetorCol <= ord('j') and 1 <= lin + vetorLin <= 10:
            posNew = cria_posicao(chr(ord(col) + vetorCol), lin + vetorLin)
            if eh_posicao_valida(posNew, n):
                res += (posNew,)
    return res

def obtem_posicoes_adjacentes(pos, n: int, boolean: bool):
    '''
    Obtém todas as posições adjacentes à 'pos'.

    Argumentos:
        pos: posição pretendida
        n (int): número de órbitas do tabuleiro
        boolean (bool): True or False
    
    Return:
        adj (tuple): tuplo com todas as posições adjacentes à posição referida
    '''
    vetores = [(0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1)]
    vetores_ortogonais = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    adj = ()

    if boolean:
        adj += aplica_vetores(pos, n, vetores)
    else:
        adj += aplica_vetores(pos, n, vetores_ortogonais)
    return adj

def obtem_orbita(pos, n: int):
    '''
    Função auxiliar: Obtém a orbita de uma posição.

    Argumentos:
        pos: posição pretendida
        n (int): número de órbitas do tabuleiro

    Return:
        orbita (int): órbita da posição
    '''
    lin = obtem_pos_lin(pos)
    col = ord(obtem_pos_col(pos)) - ord('a') + 1
    centro = n + 0.5
    dist = max(abs(lin - centro), abs(col - centro))
    orbita = int(dist + 0.5)
    return orbita

def ordena_posicoes(tup: tuple, n: int):
    '''
    Ordena as posições de um tuplo de acordo com a ordem de leitura do tabuleiro.\n
    Notas:
        A ordem de leitura das posições de um tabuleiro é de menor  ́orbita (mais interior)
        a maior ́orbita (mais exterior).
        Em caso de empate, de cima para baixo seguido de esquerda para a direita.

    Argumentos:
        tup (tuple): tuplo com as posições a ordenar
        n (int): número de órbitas do tabuleiro
    
    Return:
        posOrd (tuple): tuplo com as posições ordenadas
    '''
    def keyOrdenacao(pos): #determina a ordem da ordenação
        orbita = obtem_orbita(pos, n)
        lin = obtem_pos_lin(pos)
        col = obtem_pos_col(pos)
        return (orbita, lin, col)
    
    posOrd = sorted(tup, key=keyOrdenacao)
    return posOrd

'''
TAD Pedra

Construtores:
cria pedra branca: {} → pedra
cria pedra preta: {} → pedra
cria pedra neutra: {} → pedra

Reconhecedores:
eh pedra: universal → booleano
eh pedra branca: pedra → booleano
eh pedra preta: pedra → booleano

Teste:
pedras iguais : universal x universal → booleano

Transformador:
pedra para str : pedra → str
'''

def cria_pedra_branca():
    '''
    Cria uma pedra branca.

    Argumentos:
        -
    
    Return:
        pedraBranca: pedra branca 'O'
    '''
    return ('O',)

def cria_pedra_preta():
    '''
    Cria uma pedra preta.

    Argumentos:
        -
    
    Return:
        pedraPreta: pedra preta 'X'
    '''
    return ('X',)

def cria_pedra_neutra():
    '''
    Cria uma pedra neutra.

    Argumentos:
        -
    
    Return:
        pedraNeutra: pedra neutra '-'
    '''
    return (' ',)

def eh_pedra(arg):
    '''
    Verifica se o argumento é uma pedra.

    Argumentos:
        arg (Any): argumento a ser verificado
    
    Return:
        Bool: True or False
    '''
    pedras = [cria_pedra_branca(), cria_pedra_preta(), cria_pedra_neutra()]
    return arg in pedras

def eh_pedra_branca(pedra):
    '''
    Verifica se o argumento é uma pedra branca.

    Argumentos:
        pedra: pedra a ser verificada
    
    Return:
        Bool: True or False
    '''
    return pedra == cria_pedra_branca()

def eh_pedra_preta(pedra):
    '''
    Verifica se o argumento é uma pedra preta.

    Argumentos:
        pedra: pedra a ser verificada
    
    Return:
        Bool: True or False
    '''
    return pedra == cria_pedra_preta()

def cor_pedra(pedra):
    '''
    Função auxiliar: Obtém a cor de uma pedra.

    Argumentos:
        pedra: pedra a verificar

    Return:
        cor (str): cor da pedra
    '''
    cor = {cria_pedra_branca(): 'branca',
           cria_pedra_preta(): 'preta',
           cria_pedra_neutra(): 'neutra'}
    return cor[pedra]

def pedras_iguais(pedra1, pedra2):
    '''
    Verifica se duas pedras são iguais.

    Argumentos:
        pedra1 (Any): pedra 1
        pedra2 (Any): pedra 2

    Return:
        Bool: True or False
    '''
    return eh_pedra(pedra1) and eh_pedra(pedra2) and cor_pedra(pedra1) == cor_pedra(pedra2)

def pedra_para_str(pedra):
    '''
    Converte uma pedra em uma string.

    Argumentos:
        pedra: pedra pretendida
    
    Return:
        pedraStr (str): string correspondente à pedra referida
    '''
    return pedra[0]

def eh_pedra_jogador(pedra):
    '''
    Verifica se a pedra pertence a um jogador.

    Argumentos:
        pedra: pedra pretendida
    
    Return:
        Bool: True or False
    '''
    pedrasJog = [cria_pedra_branca(), cria_pedra_preta()]
    return pedra in pedrasJog

def pedra_para_int(pedra):
    '''
    Converte uma pedra em um int.\n
    Notas:
        Pedra preta = 1, pedra branca = -1, pedra neutra = 0

    Argumentos:
        pedra: pedra pretendida
    
    Return:
        pedraInt (int): int correspondente à pedra referida
    '''
    convert = {cria_pedra_preta(): 1, cria_pedra_branca(): -1, cria_pedra_neutra(): 0}
    return convert[pedra]

'''
TAD Tabuleiro

Construtores:
cria tabuleiro vazio: int → tabuleiro
cria tabuleiro: int x tuplo x tuplo → tabuleiro
cria copia tabuleiro: tabuleiro → tabuleiro

Seletores:
obtem numero orbitas : tabuleiro → int
obtem pedra: tabuleiro x posicao → pedra
obtem linha horizontal : tabuleiro x posicao → tuplo
obtem linha vertical : tabuleiro x posicao → tuplo
obtem linhas diagonais : tabuleiro x posicao → tuplo x tuplo
obtem posicoes pedra: tabuleiro x pedra → tuplo

Modificadores:
coloca pedra: tabuleiro x posicao pedra → tabuleiro
remove pedra: tabuleiro x posicao → tabuleiro

Reconhecedor:
eh tabuleiro: universal → booleano

Teste:
tabuleiros iguais : universal x universal → booleano

Transformador:
tabuleiro para str : tabuleiro → str
'''

def cria_tabuleiro_vazio(n):
    '''
    Cria um tabuleiro vazio.

    Argumentos:
        n (Any): número de órbitas do tabuleiro
    
    Return:
        tab: lista de listas que representa um tabuleiro vazio
    '''
    if not (type(n) == int and 2 <= n <= 5):
        raise ValueError('cria_tabuleiro_vazio: argumento invalido')
    
    length = 2 * n
    pedraNeutra = cria_pedra_neutra()

    linha = [pedraNeutra for pedra in range(length)]
    tab = [linha[:] for i in range(length)]
    return tab

def coloca_pedra(tab, pos, pedra):
    '''
    Coloca uma pedra numa posição do tabuleiro.

    Argumentos:
        tab: tabuleiro
        pos: posição pretendida
        pedra: pedra pretendida

    Return:
        tab: tabuleiro com a pedra colocada
    '''
    col = obtem_pos_col(pos)
    lin = obtem_pos_lin(pos) -1
    tab[lin][ord(col) - ord('a')] = pedra
    return tab

def cria_tabuleiro(n, tp, tb):
    '''
    Devolve um tabuleiro com n órbitas, cujas posições do tuplo 'tp' estão ocupadas
    por pedras pretas e as posições do tuplo 'tb' estão ocupadas por pedras brancas.

    Argumentos:
        n (Any): número de órbitas do tabuleiro
        tp (Any): tuplo com as posições das pedras pretas
        tb (Any): tuplo com as posições das pedras brancas
    
    Return:
        tab: lista de listas que representa um tabuleiro com as pedras referidas
    '''
    if not (type(n) == int and 2 <= n <= 5 and isinstance(tp, tuple) and isinstance(tb, tuple)):
        raise ValueError('cria_tabuleiro: argumentos invalidos')
    seen = []
    for pos in tp + tb:
        if not eh_posicao(pos) or not eh_posicao_valida(pos, n) or pos in seen:
            raise ValueError('cria_tabuleiro: argumentos invalidos')
        seen.append(pos)

    tab = cria_tabuleiro_vazio(n)

    for pos in tp:
        tab = coloca_pedra(tab, pos, cria_pedra_preta())
    
    for pos in tb:
        tab = coloca_pedra(tab, pos, cria_pedra_branca())
    
    return tab

def cria_copia_tabuleiro(tab):
    '''
    Copia um tabuleiro.

    Argumentos:
        tab: tabuleiro
    
    Return:
        tabCopy: cópia do tabuleiro
    '''
    return [line[:] for line in tab]

def obtem_numero_orbitas(tab):
    '''
    Encontra o número de órbitas de um tabuleiro.

    Argumentos:
        tab: tabuleiro
    
    Return:
        n (int): número de órbitas do tabuleiro
    '''
    return int(len(tab)/2)

def obtem_pedra(tab, pos):
    '''
    Devolve a pedra de uma posição de um tabuleiro.

    Argumentos:
        tab: tabuleiro
        pos: posição
    
    Return:
        pedra: pedra que está na posição referida do tabuleiro referido
    '''
    col = obtem_pos_col(pos)
    lin = obtem_pos_lin(pos)
    pedra = tab[lin - 1][ord(col) - ord('a')]
    return pedra

def obtem_linha_horizontal(tab, pos):
    '''
    Devolve um tuplo com subtuplos que representa a linha horizontal
    que passa pela posição 'pos'.\n
    Notas:
        Os subtuplos têm a seguinte estrutura: (posição, pedra)
        O tuplo está ordenado da esquerda para a direita

    Argumentos:
        tab: tabuleiro
        pos: posição
    
    Return:
        linHorizontal (tuple): tuplo da linha horizontal pedida
    '''
    lin = obtem_pos_lin(pos)
    linHorizontal = ()
    length = 2 * obtem_numero_orbitas(tab)

    for i in range(length):
        col = chr(ord('a') + i)
        pos = cria_posicao(col, lin)
        linHorizontal += ((pos, obtem_pedra(tab, pos)),)
    return linHorizontal
    
def obtem_linha_vertical(tab, pos):
    '''
    Devolve um tuplo com subtuplos que representa a linha vertical
    que passa pela posição 'pos'.\n
    Notas:
        Os subtuplos têm a seguinte estrutura: (posição, pedra)
        O tuplo está ordenado da esquerda para a direita

    Argumentos:
        tab: tabuleiro
        pos: posição
    
    Return:
        colVertical (tuple): tuplo da linha vertical pedida
    '''
    col = obtem_pos_col(pos)
    colVertical = ()
    length = 2 * obtem_numero_orbitas(tab)

    for i in range(length):
        lin = i + 1
        pos = cria_posicao(col, lin)
        colVertical += ((pos, obtem_pedra(tab, pos)),)
    return colVertical

def obtem_linha_vetor(tab, pos, vetor):
    '''
    Função auxiliar: Devolve um tuplo com subtuplos que representa uma linha que
    passa pela posição 'pos' segundo um vetor.\n
    Notas:
        Os subtuplos têm a seguinte estrutura: (posição, pedra)
        O tuplo está ordenado segundo o vetor

    Argumentos:
        tab: tabuleiro
        pos: posição
    
    Return:
        res (tuple): tuplo da linha pedida
    '''
    n = obtem_numero_orbitas(tab)
    res = ()
    vetorInvertido = [[-vetor[0][0], -vetor[0][1]]]

    while len(aplica_vetores(pos, n, vetorInvertido)) > 0:
        pos = aplica_vetores(pos, n, vetorInvertido)[0]
    
    while len(aplica_vetores(pos, n, vetor)) > 0:
            res += ((pos, obtem_pedra(tab, pos)),)
            pos = aplica_vetores(pos, n, vetor)[0]
    res += ((pos, obtem_pedra(tab, pos)),)
        
    return res

def obtem_linhas_diagonais(tab, pos):
    '''
    Devolve dois tuplo com subtuplos que representam as linhas diagonal e
    antidiagonal que passam pela posição 'pos'.\n
    Notas:
        Os subtuplos têm a seguinte estrutura: (posição, pedra)
        A diagonal está ordenada da esquerda para a direita de forma ascendente,
        enquanto a antidiagonal é descendente

    Argumentos:
        tab: tabuleiro
        pos: posição
    
    Return:
        res (tuple): tuplos das linhas diagonal e antidiagonal pedidas
    '''
    return obtem_linha_vetor(tab, pos, [[1, 1]]), obtem_linha_vetor(tab, pos, [[1, -1]])

def obtem_posicoes_pedra(tab, pedra):
    '''
    Devolve o tuplo formado por todas as posições do tabuleiro ocupadas pela pedra pedida,
    ordenado segundo a leitura do tabuleiro.

    Argumentos:
        tab: tabuleiro
        pedra: pedra a procurar
    
    Return:
        posPedraOrd (tuple): tuplo ordenado com as posições da pedra pedida
    '''
    n = obtem_numero_orbitas(tab)
    length = 2 * n
    posPedra = ()
    for lin in range(length):
        for i in range(length):
            col = chr(ord('a') + i)
            pos = cria_posicao(col, lin + 1)
            if obtem_pedra(tab, pos) == pedra:
                posPedra += (pos,)

    posPedraOrd = ordena_posicoes(posPedra, n)
    return posPedraOrd

def remove_pedra(tab, pos):
    '''
    Remove uma pedra numa posição do tabuleiro.

    Argumentos:
        tab: tabuleiro
        pos: posição pretendida
        pedra: pedra pretendida

    Return:
        tab: tabuleiro com a pedra colocada
    '''
    tab = coloca_pedra(tab, pos, cria_pedra_neutra())
    return tab

def eh_tabuleiro(arg):
    '''
    Verifica se o argumento é um tabuleiro.

    Argumentos:
        arg (Any): argumento a ser verificado
    
    Return:
        Bool: True or False
    '''
    if not isinstance(arg, list):
        return False
    
    n = obtem_numero_orbitas(arg)
    length = n * 2

    if not (isinstance(n, int) and 2 <= n <= 5):
        return False

    for lin in arg:
        if not isinstance(lin, list) or len(lin) != length:
            return False
        for pedra in lin:
            if not eh_pedra(pedra):
                return False        
    return True

def tabuleiros_iguais(tab1, tab2):
    '''
    Verifica se dois tabuleiros são iguais.

    Argumentos:
        tab1 (Any): tabuleiro 1
        tab2 (Any): tabuleiro 2

    Return:
        Bool: True or False
    '''
    return eh_tabuleiro(tab1) and eh_tabuleiro(tab2) and tab1 == tab2

def int_para_str(num: int):
    '''
    Função auxilar: Converte um número inteiro em uma string (sempre com 2 dígitos).

    Argumentos:
        num: número pretendido
    
    Return:
        numStr (str): string correspondente ao número referido
    '''
    if 1 <= num <= 9:
        return f'0{num}'
    return '10'

def tabuleiro_para_str(tab):
    '''
    Converte um tabuleiro em uma string.

    Argumentos:
        tab: tabuleiro pretendido
    
    Return:
        tabStr (str): string correspondente ao tabuleiro referida
    '''
    tabStr = ''
    length = 2 * obtem_numero_orbitas(tab)
    letras = ' '

    for i in range(length):
        letra = chr(ord('a') + i)
        letras += '   ' + letra
    
    tabStr += letras + '\n'

    for row in range(length):
        rowStr = ''
        for coluna in range(length):
            pedra = pedra_para_str(obtem_pedra(tab, cria_posicao(chr(ord('a') + coluna), row + 1)))
            if coluna == 0:
                rowStr += int_para_str(row + 1) + f' [{pedra}]'
            else:
                rowStr += f'-[{pedra}]'
        if row == 0:
            tabStr += rowStr
        else:
            tabStr += '\n ' + length * '   |' + '\n' + rowStr
    return tabStr

def move_pedra(tab, posI, posF):
    '''
    Move uma pedra de um tabuleiro de uma posição para outra.

    Argumentos:
        tab: tabuleiro pretendido
        posI: posição inicial
        posF: posição final
    
    Return:
        tab: tabuleiro com a pedra movida
    '''
    pedra = obtem_pedra(tab, posI)
    remove_pedra(tab, posI)
    coloca_pedra(tab, posF, pedra)
    return tab

def canto_orbita(tab, n):
    '''
    Função auxilar: Encontra a posição no canto superior esquerdo de uma órbita n.\n

    Argumentos:
        tab: tabuleiro
        n: órbita pretendida
    
    Return:
        canto: posição no canto superior esquerdo da órbita n
    '''
    length = 2 * obtem_numero_orbitas(tab)
    for row in range(length):
        for elemento in range(length):
            canto = cria_posicao(chr(ord('a') + elemento), row + 1)
            if obtem_orbita(canto, obtem_numero_orbitas(tab)) == n:
                return canto
    
def obtem_pos_orbita(tab, n):
    '''
    Função auxilar: Obtém todas as posições que estão numa órbita n.\n
    A lista resultante está ordenada em sentido horário começando pelo canto superior esquerdo.

    Argumentos:
        tab: tabuleiro
        n: órbita pretendida
    
    Return:
        posOrb (list): lista com todas as posições de uma órbita
    '''
    posOrb = []
    posI = canto_orbita(tab, n)
    posOrb.append(posI)

    #adiciona as posições do topo da órbita
    lin = obtem_pos_lin(posI)
    col = obtem_pos_col(posI)
    for i in range(1, 2 * n):
        pos = cria_posicao(chr(ord(col) + i), lin)
        posOrb.append(pos)
        if i == 2 * n - 1:
            lin, col = obtem_pos_lin(pos), obtem_pos_col(pos)
    
    #adiciona as posições da direita da órbita
    for i in range(1, 2 * n):
        pos = cria_posicao(col, lin + i)
        posOrb.append(pos)
        if i == 2 * n - 1:
            lin, col = obtem_pos_lin(pos), obtem_pos_col(pos)
    
    #adiciona as posições de baixo da órbita
    for i in range(1, 2 * n):
        pos = cria_posicao(chr(ord(col) - i), lin)
        posOrb.append(pos)
        if i == 2 * n - 1:
            lin, col = obtem_pos_lin(pos), obtem_pos_col(pos)
    
    #adiciona as posições da esquerda da órbita
    for i in range(1, 2 * n - 1):
        pos = cria_posicao(col, lin - i)
        posOrb.append(pos)

    return posOrb

def obtem_posicao_seguinte(tab, pos, boolean):
    '''
    Devolve a posição da mesma órbita de 'pos' que se encontra a seguir no tabuleiro 'tab'.\n
    Em sentido horário se 'boolean' for True ou anti-horário se for False.

    Argumentos:
        tab: tabuleiro pretendido
        pos: posição pretendida
        boolean (bool): decide o sentido da posição seguinte
    
    Return:
        posSeg: posição seguinte
    '''
    n = obtem_numero_orbitas(tab)
    orbita = obtem_orbita(pos, n)
    posOrb = obtem_pos_orbita(tab, orbita)
    indice = posOrb.index(pos)

    if boolean:
        indiceSeg = (indice + 1) % len(posOrb)
    else:
        indiceSeg = (indice - 1) % len(posOrb)
    return posOrb[indiceSeg]

def roda_tabuleiro(tab):
    '''
    Roda o tabuleiro em sentido horário.

    Argumentos:
        tab: tabuleiro pretendido
    
    Return:
        tab: tabuleiro rodado
    '''
    n = obtem_numero_orbitas(tab)
    
    for orbita in range(n, 0, -1):
        posOrb = obtem_pos_orbita(tab, orbita)
        pedras = [obtem_pedra(tab, pos) for pos in posOrb]
        pedrasRodadas = pedras[1:] + [pedras[0]]
        for pos, pedra in zip(posOrb, pedrasRodadas):
            coloca_pedra(tab, pos, pedra)
    
    return tab

def obtem_pedras_tuplo(tup: tuple):
    '''
    Função auxiliar: Devolve todas as pedras de um tuplo em uma lista.

    Argumentos:
        tup: tuplo de tuplos com a estrutura (posição, pedra)
    
    Return:
        pedras: lista com as pedras do tuplo
    '''
    return [elemento[1] for elemento in tup]

def verifica_linha_pedras(tab, pos, pedra, k: int):
    '''
    Verifica se existe uma sequência de k pedras de um jogador que passe
    por uma dada posição de um tabuleiro.

    Argumentos:
        tab: tabuleiro
        pos: posição a verificar
        pedra: pedra que queremos
        k (int): tamanho da sequência

    Return:
        Bool: True or False
    '''
    # Obtém todas as linhas que passam pela posição
    linhas = [obtem_linha_vertical(tab, pos), obtem_linha_horizontal(tab, pos)]
    linhas.extend(obtem_linhas_diagonais(tab, pos))

    # Percorre todas as linhas anteriormente guardadas.
    for linha in linhas:
        if len(linha) < k:
            continue
        
        cont = 0
        encontrou_posicao = False
        
        for pos_linha, pedra_linha in linha:
            if posicoes_iguais(pos, pos_linha):
                encontrou_posicao = True
            
            # Se a pedra na linha for a pedra que procuramos, incrementa o contador
            if pedras_iguais(pedra_linha, pedra):
                cont += 1
                # Verifica se temos uma sequência que inclui a posição alvo
                if cont >= k and encontrou_posicao:
                    return True
            else:
                cont = 0
                encontrou_posicao = False
                
    return False

#Fim dos TADs

def eh_vencedor(tab, pedra):
    '''
    Verifica se existe uma linha completa de pedras 'pedra' no tabuleiro.

    Argumentos:
        tab: tabuleiro
        pedra: pedra que queremos

    Return:
        Bool: True or False
    '''
    length = 2 * obtem_numero_orbitas(tab)
    target = length * [pedra]

    for i in range(length):
        linha = obtem_pedras_tuplo(obtem_linha_horizontal(tab, cria_posicao('a', i + 1)))
        col = obtem_pedras_tuplo(obtem_linha_vertical(tab, cria_posicao(chr(ord('a') + i), 1)))
        if linha == target or col == target:
            return True
    
    diagonal = obtem_pedras_tuplo(obtem_linha_vetor(tab, cria_posicao('a', 1), [[1, 1]]))
    antidiagonal = obtem_pedras_tuplo(obtem_linha_vetor(tab, cria_posicao('a', length), [[1, -1]]))
    return diagonal == target or antidiagonal == target

def eh_fim_jogo(tab):
    '''
    Verifica se o jogo já acabou.

    Argumentos:
        tab: tabuleiro

    Return:
        Bool: True or False
    '''
    preta = cria_pedra_preta()
    branca = cria_pedra_branca()
    neutra = cria_pedra_neutra()
    return eh_vencedor(tab, preta) or eh_vencedor(tab, branca) or \
        len(obtem_posicoes_pedra(tab, neutra)) == 0

def escolhe_movimento_manual(tab):
    '''
    Permite escolher uma posição livre do tabuleiro para ser jogada.\n
    Não joga diretamente.

    Argumentos:
        tab: tabuleiro

    Return:
        pos: posição escolhida e válida para ser jogada
    '''
    length = 2 * obtem_numero_orbitas(tab)
    posLivres = obtem_posicoes_pedra(tab, cria_pedra_neutra())
    while True:
        pos = input('Escolha uma posicao livre:')
        col = pos[0]
        lin = pos[1:]
        if ord('a') <= ord(col) <= ord('a') + length - 1 and lin.isdigit() \
            and 1 <= int(lin) <= length and cria_posicao(col, int(lin)) in posLivres:
                pos = cria_posicao(col, int(lin))
                break
    return pos

def estrategia_facil(tab, pedra):
    '''
    Se existir no tabuleiro pelo menos uma posição livre que, no fim do turno,
    após a rotação, fique adjacente a uma pedra própria, joga lá.
    Em caso de empate, joga segundo a ordem de leitura do tabuleiro.

    Argumentos:
        tab: tabuleiro
        pedra: pedra a jogar

    Return:
        pos: posição que resultou da estratégia fácil
    '''
    n = obtem_numero_orbitas(tab)
    tabCopy = cria_copia_tabuleiro(tab)
    posLivresOrd = ordena_posicoes(obtem_posicoes_pedra(tabCopy, cria_pedra_neutra()), n)
    roda_tabuleiro(tabCopy)
    
    for pos in posLivresOrd:
        posSeguinte = obtem_posicao_seguinte(tab, pos, False)
        posAdj = obtem_posicoes_adjacentes(posSeguinte, n, True)
        for elemento in posAdj:
            if obtem_pedra(tabCopy, elemento) == pedra:
                return pos

    return posLivresOrd[0]

def estrategia_normal(tab, pedra):
    '''
    Determina o maior valor de L <= k tal que se o próprio jogador conseguir
    colocar L peças consecutivas, que contenham essa jogada, no fim do turno atual,
    ou seja, após uma rotação, ou que o conseguir o adversário no fim do seu seguinte turno,
    ou seja, após duas rotações.

    Argumentos:
        tab: tabuleiro
        pedra: pedra a jogar

    Return:
        pos: posição que resultou da estratégia normal
    '''
    if pedra == cria_pedra_branca():
        pedraOp = cria_pedra_preta()
    else:
        pedraOp = cria_pedra_branca()

    n = obtem_numero_orbitas(tab)
    length = 2 * n
    posLivresOrd = obtem_posicoes_pedra(tab, cria_pedra_neutra())
    posAtaque = []
    posDefesa = []

    tabCopy = cria_copia_tabuleiro(tab)
    tabRotatedOnce = cria_copia_tabuleiro(roda_tabuleiro(tabCopy))
    tabRotatedTwice = cria_copia_tabuleiro(roda_tabuleiro(tabCopy))

    for L in range(length, 0, -1):
        for pos in posLivresOrd:
            #ataque
            posSeguinteA = obtem_posicao_seguinte(tab, pos, False)
            coloca_pedra(tabRotatedOnce, posSeguinteA, pedra)
            if verifica_linha_pedras(tabRotatedOnce, posSeguinteA, pedra, L):
                posAtaque.append(pos)
            remove_pedra(tabRotatedOnce, posSeguinteA)
            
            #defesa
            posSeguinteD = obtem_posicao_seguinte(tab, posSeguinteA, False)
            coloca_pedra(tabRotatedTwice, posSeguinteD, pedraOp)
            if verifica_linha_pedras(tabRotatedTwice, posSeguinteD, pedraOp, L):
                posDefesa.append(pos)
            remove_pedra(tabRotatedTwice, posSeguinteD)
        
        if posAtaque:
            return ordena_posicoes(posAtaque, n)[0]
        elif posDefesa:
            return ordena_posicoes(posDefesa, n)[0]

def escolhe_movimento_auto(tab, pedra, lvl:str):
    '''
    Devolve uma posição para jogar segundo a estratégia indicada.\n
    Não joga diretamente.

    Argumentos:
        tab: tabuleiro
        pedra: pedra a jogar
        lvl (str): estratégia a seguir

    Return:
        pos: posição que resultou da estratégia referida
    '''
    dificuldade = {'facil': estrategia_facil(tab, pedra),
                   'normal': estrategia_normal(tab, pedra)}
    return dificuldade[lvl]

def jogvscomp(tab, modo, pedraStr):
    '''
    Função auxiliar: Permite que um jogador jogue contra um computador.

    Argumentos:
        n: número de órbitas do tabuleiro
        modo: modo de jogo
        pedraStr: representação externa da pedra do jogador

    Return:
        res (int): int referente ao jogador vencedor
    '''
    pedras = {'X': [1, cria_pedra_preta()], 'O': [-1, cria_pedra_branca()]}
    jogAtual = 1
    jog = pedras[pedraStr][0]
    computer = cria_pedra_branca() if jog == 1 else cria_pedra_preta()
    print('O jogador joga com \'' + pedraStr + '\'.')

    while not eh_fim_jogo(tab):
        print(tabuleiro_para_str(tab))

        if jogAtual == jog:
            print('Turno do jogador.')
            coloca_pedra(tab, escolhe_movimento_manual(tab), pedras[pedraStr][1])
        else:
            print('Turno do computador (' + modo + '):')
            coloca_pedra(tab, escolhe_movimento_auto(tab, computer, modo), computer)

        roda_tabuleiro(tab)
        jogAtual = -jogAtual

    print(tabuleiro_para_str(tab))

    if eh_vencedor(tab, cria_pedra_preta()) and eh_vencedor(tab, cria_pedra_branca()):
        resultado = 0
    elif eh_vencedor(tab, cria_pedra_preta()):
        resultado = 1
    elif eh_vencedor(tab, cria_pedra_branca()):
        resultado = -1
    else:
        resultado = 0
    
    if resultado == jog:
        print('VITORIA')
    elif resultado == -jog:
        print('DERROTA')
    else:
        print('EMPATE')
    return resultado

def jogvsjog(tab):
    '''
    Função auxiliar: Permite que dois jogadores joguem entre si.

    Argumentos:
        n: número de órbitas do tabuleiro
        modo: modo de jogo

    Return:
        res (int): int referente ao jogador vencedor
    '''
    jogAtual = 1
    pedras = {'X': [1, cria_pedra_preta()], 'O': [-1, cria_pedra_branca()]}

    while not eh_fim_jogo(tab):
        print(tabuleiro_para_str(tab))

        if jogAtual == 1:
            print('Turno do jogador \'X\'.')
            coloca_pedra(tab, escolhe_movimento_manual(tab), pedras['X'][1])
        else:
            print('Turno do jogador \'O\'.')
            coloca_pedra(tab, escolhe_movimento_manual(tab), pedras['O'][1])

        roda_tabuleiro(tab)
        jogAtual = -jogAtual

    print(tabuleiro_para_str(tab))

    if eh_vencedor(tab, cria_pedra_preta()) and eh_vencedor(tab, cria_pedra_branca()):
        print('EMPATE')
        return 0
    elif eh_vencedor(tab, cria_pedra_preta()):
        print('VITORIA DO JOGADOR \'X\'')
        return 1
    elif eh_vencedor(tab, cria_pedra_branca()):
        print('VITORIA DO JOGADOR \'O\'')
        return -1
    else:
        print('EMPATE')
        return 0
    
def orbito(n, modo, pedraStr):
    '''
    Permite jogar o jogo 'órbito' contra um bot que utiliza a estratégia referida
        ou com 2 jogadores.

    Argumentos:
        n: número de órbitas do tabuleiro
        modo: modo de jogo
        pedraStr: representação externa da pedra do jogador

    Return:
        res (int): int referente ao jogador vencedor
    '''
    modos = {'facil': 'Jogo contra o computador (facil).',
             'normal': 'Jogo contra o computador (normal).',
             '2jogadores': 'Jogo para dois jogadores.'}
    pedras = {'X': [1, cria_pedra_preta()], 'O': [-1, cria_pedra_branca()]}

    if not (type(n) == int and 2 <= n <= 5 and modo in modos 
            and isinstance(pedraStr, str) and pedraStr in pedras):
        raise ValueError('orbito: argumentos invalidos')
    
    tab = cria_tabuleiro_vazio(n)
    print(f'Bem-vindo ao ORBITO-{n}.')
    print(modos[modo])

    if modo != '2jogadores':
        return jogvscomp(tab, modo, pedraStr)
    else:
        return jogvsjog(tab)

if __name__ == "__main__":
    size = 3

    easy = "facil"
    normal = "normal"
    playervsplayer = "2jogadores"
    mode = normal

    white = 'O'
    black = 'X'
    
    orbito(size, mode, black)

    # To play: Enter a position in the format "collumn row"
    # Eg: a5