from Node import DecisionTree

class PriorityQueueManager:

    """
    Gerencia as filas de pacientes organizadas por cor de prioridade.
    As cores seguem a ordem de prioridade de atendimento (Red > Orange > Yellow > Green).
    """
    def __init__(self):
        # O dicionário armazena a fila (lista) de pacientes para cada cor
        self.queues = {
            "Red": [],
            "Orange": [],
            "Yellow": [],
            "Green": []
        }

        self.priority_order = ["Red", "Orange", "Yellow", "Green"]
        self.root_tree = DecisionTree.make_tree() # A raiz da árvore de decisão

    def queue_patient(self, patient_name):
        """
        Realiza a triagem do paciente e o coloca na fila da cor resultante.
        """
        print(f"\n[PATIENT: {patient_name}]")
        
        # 1. Realiza o screening e obtém a cor de prioridade
        priority_color = DecisionTree.screening(self.root_tree)
        
        # 2. Enfileira o paciente na fila correspondente
        if priority_color in self.queues:
            self.queues[priority_color].append(patient_name)
            print(f"{patient_name} was added to the list {priority_color}.")

    def dequeue_next_patient(self):
        """
        Desenfileira (atende) o próximo paciente de MAIOR prioridade.
        """
        for color in self.priority_order:
            if self.queues[color]:
                patient = self.queues[color].pop(0)
                print(f"\n Attending: {patient} (Priority: {color}).")
                return patient
        
        print("\n Not has patient in any priority list.")
        return None

    def display_queues(self):
        """
        Exibe a quantidade de pacientes de todas as filas.
        """
        print("\n=== CURRENT PRIORITY QUEUE  ===")
        for color in self.priority_order:
            count = len(self.queues[color])
            patients = ", ".join(self.queues[color]) if count > 0 else "(Null)"
            print(f"| {color:6s} ({count:2d}): {patients}")
        print("==================================")
