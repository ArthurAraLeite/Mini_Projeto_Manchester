# 🏥 Patient Screening System (Sistema de Triagem de Pacientes)

Este projeto implementa um sistema simples de triagem e gerenciamento de filas de pacientes, utilizando uma Árvore de Decisão para determinar o nível de prioridade (cor) e organizando os pacientes em filas de prioridade.

## 🚀 Como Executar

1.  Certifique-se de ter os três arquivos (`main.py`, `Line.py`, e `Node.py`) no mesmo diretório.
2.  Execute o arquivo principal usando o interpretador Python:

    ```bash
    python main.py
    ```

3.  Siga as opções do menu para interagir com o sistema.

## ⚙️ Funcionalidades

O sistema de triagem oferece as seguintes opções no menu principal:

1.  **Add patient to queue (Adicionar paciente à fila):**
    * Solicita o nome do paciente.
    * Inicia o processo de triagem (screening) baseado na árvore de decisão.
    * Enfileira o paciente na lista de prioridade correspondente (Red, Orange, Yellow, ou Green).
2.  **Attend next patient (Atender o próximo paciente):**
    * Desenfileira e "atende" o paciente de **maior prioridade** na ordem: Red > Orange > Yellow > Green.
    * Se não houver pacientes em nenhuma fila, informa que não há pacientes para atender.
3.  **Display queues (Exibir filas):**
    * Mostra a quantidade de pacientes e os nomes de cada paciente em todas as filas de prioridade.
4.  **Exit (Sair):**
    * Encerra o programa.

## 🧠 Estrutura do Código

O projeto é dividido em três módulos principais:

### `main.py`

É o ponto de entrada do programa.
* Contém a função `show_menu()` para exibir as opções.
* Contém a função `main()` que gerencia o *loop* principal do programa, recebendo a entrada do usuário e chamando os métodos do `PriorityQueueManager`.

### `Line.py`

Define a classe `PriorityQueueManager`, responsável por gerenciar as filas e a lógica de atendimento.
* **`__init__`**: Inicializa as filas (listas) para cada cor (`Red`, `Orange`, `Yellow`, `Green`) e define a ordem de prioridade. Também cria a raiz da Árvore de Decisão chamando `DecisionTree.make_tree()`.
* **`queue_patient(patient_name)`**: Executa o `screening` para obter a cor de prioridade e adiciona o paciente à lista correspondente.
* **`dequeue_next_patient()`**: Percorre a `priority_order` (`Red` -> `Orange` -> ...) e remove o primeiro paciente encontrado na fila de maior prioridade.
* **`display_queues()`**: Imprime o estado atual de todas as filas.

### `Node.py`

Define as estruturas para criar e navegar na Árvore de Decisão (Decision Tree).
* **`Nodetree`**: Representa um nó na árvore.
    * **`asking`**: A pergunta a ser feita no nó interno. É `None` em nós folha (folhas).
    * **`no` / `yes`**: Referências aos nós filhos para as respostas 'n' (não) ou 'y' (sim).
    * **`is_leaf()`**: Retorna `True` se for um nó folha (folha), ou seja, se `asking` for `None`.
* **`DecisionTree`**: Contém a lógica estática para a árvore.
    * **`make_tree()`**: Constrói a árvore de decisão de triagem, definindo a sequência de perguntas e os nós folha que determinam a cor (prioridade). A triagem segue a ordem:
        1.  *Is the patient breathing?*
        2.  *Is the patient awake?*
        3.  *Is the patient in intense pain?*
    * **`screening(tree)`**: Atravessa a árvore de decisão, solicitando respostas do usuário ('y' ou 'n') até chegar a um nó folha e retorna a `color` de prioridade associada.

## 🎨 Cores de Prioridade

A ordem de atendimento de prioridade (do mais urgente para o menos urgente) é:

1.  **Red (Vermelho)**
2.  **Orange (Laranja)**
3.  **Yellow (Amarelo)**
4.  **Green (Verde)**